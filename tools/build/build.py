#!/usr/bin/env python3
"""Static site generator for the blog. Paths below are in blog/.

  data/site.yaml               settings, names, language order
  data/i18n/<code>.yaml        labels of the blog pages in one language
  data/moved.yaml              old addresses of posts that moved, each with the post it is now
  articles/[<folder>/...]<slug>.md
                               English Markdown posts; the first `# ` heading is the title.
  articles/<code>/[<folder>/...]<slug>.md
                               posts in another language. A file with `translated_from: en` is the
                               machine translation of articles/[<folder>/...]<slug>.md.
A post's address follows its file: articles/<folder>/<slug>.md is /<lang>/blog/<folder>/<slug>/, so two
posts may have the same file name in different folders. In a post, a relative link to another post's .md
file or to a file in static/ is written from the post's own file, as on GitHub; the build turns it into
the link between the two pages (local_links()).
HTML structure lives in templates/. This script only joins the two.

Usage:
  python3 tools/build/build.py            check the data, then build the blog into blog/_site/
  python3 tools/build/build.py --check    check the data only
  python3 tools/build/build.py --preview --out=DIR
                                    build a pull request preview into DIR (relative to the current folder): every page gets
                                    <meta name="robots" content="noindex"> so search engines skip it

The check fails when a language file differs in structure from data/i18n/en.yaml.
The "last updated" footer and each post's date come from git, so the build needs the full history.
Links that leave the blog open in a new tab: write() adds the attributes, never a template.
"""

import datetime
import json
import os
import posixpath
import re
import shutil
import subprocess
import sys
import urllib.parse
from html import unescape

import yaml
from babel import Locale
from babel.dates import format_skeleton
from jinja2 import Environment, FileSystemLoader, StrictUndefined, select_autoescape
from markupsafe import Markup, escape

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "common"))

from locations import ROOT
from markdown_html import render as render_markdown
from security_policy import GOATCOUNTER_SCRIPT, security_policies

DATA = os.path.join(ROOT, "data")
OUT = os.path.join(ROOT, "_site")
REFERENCE = "en"
# Keys whose value may be an empty string (an empty value means "do not show").
MAY_BE_EMPTY = {"mt_notice"}
# Keys that may be only a space.
MAY_BE_SPACE = set()
# Opening tag of an <a> element; group 1 holds its attributes.
A_TAG = re.compile(r"<a\b([^>]*)>", re.IGNORECASE)
HREF = re.compile(r"""\bhref\s*=\s*["']([^"']*)["']""", re.IGNORECASE)
# Set by main() from site.url; links under it stay in the same tab.
SITE_URL = None
# Paths (relative to ROOT) whose changes count as an update for the "last updated" footer.
SITE_PATHS = ["data", "articles", "templates", "static", "../tools"]
# The list of posts is at /<lang>/<BLOG_SLUG>/, each post at /<lang>/<BLOG_SLUG>/<slug>/.
BLOG_SLUG = "blog"
BLOG = os.path.join(ROOT, "articles")
POST_SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
# Notes for people and AI assistants that may sit next to the posts; they are not posts.
NOT_POSTS = {"AGENTS.md", "CLAUDE.md", "README.md"}
STATIC = os.path.join(ROOT, "static")
# href and src attributes in the HTML of a post (markdown_html always writes them with double quotes).
LINK_ATTR = re.compile(r'\b(href|src)="([^"]*)"')
SCHEME = re.compile(r"[a-z][a-z0-9+.-]*:", re.IGNORECASE)
# The first level-1 heading of a post is its title (split_title()).
TITLE = re.compile(r" {0,3}#[ \t]+(.*?\S)(?:[ \t]+#+)?[ \t]*$")
FENCE = re.compile(r"\s*(`{3,}|~{3,})")
# Front matter is optional. An English post that every language shows has `translate: all`
# (translation_languages()); a machine translation has `translated_from: en`, which marks it as one.
TRANSLATE = "translate"
TRANSLATE_ALL = "all"
TRANSLATED_FROM = "translated_from"
# Front matter between two "---" lines at the top of a post.
FRONT_MATTER = re.compile(r"\A---\n(.*?)\n---\n(.*)\Z", re.DOTALL)


def load(*parts):
    with open(os.path.join(DATA, *parts), encoding="utf-8") as f:
        return yaml.safe_load(f)


def compare(ref, other, path, errors):
    """Record every place where `other` does not have the same shape as `ref`."""
    if isinstance(ref, dict):
        if not isinstance(other, dict):
            errors.append(f"{path}: expected a mapping")
            return
        for k in ref.keys() - other.keys():
            errors.append(f"{path}.{k}: missing")
        for k in other.keys() - ref.keys():
            errors.append(f"{path}.{k}: not in {REFERENCE}.yaml")
        for k in ref.keys() & other.keys():
            compare(ref[k], other[k], f"{path}.{k}", errors)
    elif isinstance(ref, list):
        if not isinstance(other, list):
            errors.append(f"{path}: expected a list")
        elif len(ref) != len(other):
            errors.append(f"{path}: {len(other)} items, {REFERENCE}.yaml has {len(ref)}")
        else:
            for i, (a, b) in enumerate(zip(ref, other, strict=False)):
                compare(a, b, f"{path}[{i}]", errors)
    elif not isinstance(other, str):
        errors.append(f"{path}: expected text")
    elif not other.strip() and path.rsplit(".", 1)[-1] not in MAY_BE_EMPTY:
        if not (other and path.rsplit(".", 1)[-1] in MAY_BE_SPACE):
            errors.append(f"{path}: empty")


def check(site, texts):
    """Every language of the site has a label file with the same keys as data/i18n/en.yaml."""
    errors = []
    for code in site["languages"]:
        if code not in texts:
            errors.append(f"data/i18n/{code}.yaml: missing")
        else:
            compare(texts[REFERENCE], texts[code], f"data/i18n/{code}.yaml", errors)
    return errors


def text_dir(code):
    """Writing direction of a language ("rtl" or "ltr"), from its CLDR data in Babel, so no language file writes it."""
    return "rtl" if Locale.parse(code, sep="-").character_order == "right-to-left" else "ltr"


def last_change():
    """Return (sha, date) of the latest commit that changed SITE_PATHS, or (None, today).

    Merge commits that only bring in an already-listed change are skipped by git's history
    simplification, so the link points at the commit that holds the actual diff.
    """
    try:
        shallow = subprocess.run(
            ["git", "rev-parse", "--is-shallow-repository"],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=True,
        ).stdout.strip()
        if shallow == "true":
            print(
                "warning: shallow clone, the last-updated commit may be wrong (use fetch-depth: 0)",
                file=sys.stderr,
            )
        out = subprocess.run(
            ["git", "log", "-1", "--format=%H %cs", "--", *SITE_PATHS],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=True,
        ).stdout.split()
        if len(out) == 2:
            return out[0], datetime.date.fromisoformat(out[1])
    except (OSError, subprocess.CalledProcessError):
        pass
    print(
        "warning: no git history, the last-updated date is today and has no link", file=sys.stderr
    )
    return None, datetime.date.today()


def local_digits(site, code, text):
    """Write 0-9 with the language's own digits when data/site.yaml `digits` lists them."""
    digits = site.get("digits", {}).get(code)
    if digits:
        text = text.translate(str.maketrans("0123456789", digits))
    return text


def updated_text(site, code, template, date):
    """Fill {date} with the month and year in the language's own format (e.g. 2026年11月)."""
    text = format_skeleton("yMMMM", date, locale=Locale.parse(code, sep="-"))
    return template.replace("{date}", local_digits(site, code, text))


def first_commit_date(path):
    """Date a file was first committed, or None without git history (never guessed)."""
    try:
        out = subprocess.run(
            ["git", "log", "--diff-filter=A", "--follow", "--format=%cs", "--", path],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=True,
        ).stdout.split()
    except (OSError, subprocess.CalledProcessError):
        return None
    return datetime.date.fromisoformat(out[-1]) if out else None


def split_title(text):
    """Return (title, rest): the first level-1 heading (`# ...`) outside code blocks, and the text
    without that line. The title is None when there is no such heading."""
    lines = text.splitlines(keepends=True)
    fence = None
    for i, line in enumerate(lines):
        mark = FENCE.match(line)
        if fence:
            # A code block ends with a fence of the same character, at least as long, and nothing after it.
            if mark and mark.group(1).startswith(fence) and not line.strip().strip(fence[0]):
                fence = None
        elif mark:
            fence = mark.group(1)
        elif heading := TITLE.match(line):
            return heading.group(1), "".join(lines[:i] + lines[i + 1 :])
    return None, text


def parse_post(text):
    """Return (front matter, title, Markdown body without the title). Front matter is optional."""
    m = FRONT_MATTER.match(text)
    meta, text = (yaml.safe_load(m.group(1)) or {}, m.group(2)) if m else ({}, text)
    return meta, *split_title(text)


def read_post(path):
    """parse_post() of a post file."""
    with open(path, encoding="utf-8") as f:
        return parse_post(f.read())


def posts_dir(code):
    """Folder of one language's posts: articles/ itself for English, articles/<code>/ for the others."""
    return BLOG if code == REFERENCE else os.path.join(BLOG, code)


def post_id(folder, slug):
    """A post's path under /<lang>/blog/: <folder>/<slug>, or <slug> for a post with no folder."""
    return slug if folder == "." else f"{folder}/{slug}"


def post_path(code, folder, slug):
    """<folder>/<slug>.md in posts_dir(); folder may be nested, or "." for none.

    slug may also be a post_id(): only its last part is the file name.
    """
    name = slug.rsplit("/", 1)[-1]
    return os.path.normpath(os.path.join(posts_dir(code), folder, name + ".md"))


def where_post(code, folder, slug):
    return os.path.relpath(post_path(code, folder, slug), ROOT)


def post_files(code, codes):
    """Return ([(folder, file name)], errors) of the posts of one language, subfolders included.

    The folders of the other languages (codes) sit next to the English ones and are left out.
    """
    files, errors = [], []
    top = posts_dir(code)
    other_languages = {posts_dir(c) for c in codes if c != code}
    for dirpath, dirs, names in os.walk(top):
        dirs[:] = sorted(
            d
            for d in dirs
            if not d.startswith(".") and os.path.join(dirpath, d) not in other_languages
        )
        folder = os.path.relpath(dirpath, top).replace(os.sep, "/")
        for d in dirs:
            if not POST_SLUG.fullmatch(d):
                errors.append(f"{os.path.relpath(os.path.join(dirpath, d), ROOT)}/: not kebab-case")
        for name in sorted(names):
            if name.startswith(".") or name in NOT_POSTS:
                continue
            slug, ext = os.path.splitext(name)
            where = os.path.relpath(os.path.join(dirpath, name), ROOT)
            if ext != ".md" or not POST_SLUG.fullmatch(slug):
                errors.append(f"{where}: a post is a kebab-case name ending in .md")
            else:
                files.append((folder, name))
    return files, errors


def read_blog(codes):
    """Return (sources, translations, errors) from every post file (post_path()).

    A file without `translated_from` is a post's source, written in the language of its posts_dir():
    sources is {id: (code, folder, title, body, front matter)}, id being post_id(). A file with it is
    the machine translation of the source with the same path: translations is
    {id: {code: (folder, title, body, front matter)}}.
    An id has one source, so a post's address never depends on the language.
    """
    sources, translations, errors = {}, {}, []
    for code in sorted(codes):
        files, file_errors = post_files(code, codes)
        errors += file_errors
        for folder, name in files:
            slug = post_id(folder, os.path.splitext(name)[0])
            meta, title, body = read_post(post_path(code, folder, slug))
            if TRANSLATED_FROM in meta:
                if code in translations.get(slug, {}):
                    errors.append(
                        f"{where_post(code, folder, slug)}:"
                        f" {where_post(code, translations[slug][code][0], slug)} has the same name"
                    )
                    continue
                translations.setdefault(slug, {})[code] = (folder, title, body, meta)
            elif slug in sources:
                have = sources[slug]
                errors.append(
                    f"{where_post(code, folder, slug)}: {where_post(have[0], have[1], slug)} has the"
                    f" same address, /{BLOG_SLUG}/{slug}/ (a translation has translated_from)"
                )
            else:
                sources[slug] = (code, folder, title, body, meta)
    return sources, translations, errors


def translation_languages(codes, code, meta):
    """Languages the source of a post, written in `code`, is machine-translated into.

    English is the source of every translation. An English post with `translate: all` goes into
    every other language; the other English posts (the owner's notes) into the languages of
    own_post_languages(); posts in other languages are not translated (the owner's choices).
    """
    if code != REFERENCE:
        return []
    if meta.get(TRANSLATE) == TRANSLATE_ALL:
        return [c for c in codes if c != REFERENCE]
    return own_post_languages()


def load_posts(codes):
    """Return (posts, errors) from every post file (post_path()), newest first.

    Each post is shown in the language of its source and in each language it is translated into
    (translation_languages()); every one of those translations must exist. A post's date is the
    date its source was first committed. Each translation sits in the same folder as its source.
    A source without a title or without text is a draft: it stays in articles/ and is not published.
    """
    sources, translations, errors = read_blog(codes)
    for code in own_post_languages():
        if code not in codes or code == REFERENCE:
            errors.append(
                f"data/translation.yaml own_post_languages: {code} is not a language to translate into"
            )
    posts = []
    # By file name, so posts of the same date keep one order whatever their folders.
    for slug, (code, folder, title, body, meta) in sorted(
        sources.items(), key=lambda s: s[0] + ".md"
    ):
        where = where_post(code, folder, slug)
        if not title or not body.strip():
            print(f"draft, not published: {where} has no title or no text")
            continue
        unknown = sorted(set(meta) - {TRANSLATE})
        if unknown:
            errors.append(f"{where}: front matter must not hold {', '.join(unknown)}")
        if TRANSLATE in meta and (code != REFERENCE or meta[TRANSLATE] != TRANSLATE_ALL):
            errors.append(
                f"{where}: translate is only for an English post, as `translate: {TRANSLATE_ALL}`"
            )
        post = {
            "slug": slug,
            "date": first_commit_date(where),
            "langs": {},
            "files": {code: post_path(code, folder, slug)},
        }
        lang, lang_errors = post_lang(where, title, body)
        errors += lang_errors
        post["langs"][code] = lang
        have = translations.get(slug, {})
        for target in translation_languages(codes, code, meta):
            if target not in codes or target == code:
                continue
            if target not in have:
                errors.append(
                    f"{where_post(target, folder, slug)}: missing (a translation of {where})"
                )
                continue
            t_folder, t_title, t_body, t_meta = have[target]
            t_where = where_post(target, t_folder, slug)
            if t_folder != folder:
                errors.append(
                    f"{t_where}: is in the folder of its source, articles/{target}/{folder}/"
                )
            if t_meta != {TRANSLATED_FROM: REFERENCE}:
                errors.append(f"{t_where}: front matter holds exactly translated_from: {REFERENCE}")
            lang, lang_errors = post_lang(t_where, t_title, t_body)
            errors += lang_errors
            post["langs"][target] = lang
            post["files"][target] = post_path(target, t_folder, slug)
        posts.append(post)
    shown = {p["slug"]: p["langs"] for p in posts}
    for slug, have in translations.items():
        for code, (folder, *_) in have.items():
            if code not in shown.get(slug, {}):
                errors.append(
                    f"{where_post(code, folder, slug)}: no source post translated"
                    " into this language"
                )
    # Newest first; posts not committed yet (no date) come first, as the newest.
    posts.sort(key=lambda p: p["date"] or datetime.date.max, reverse=True)
    return posts, errors


def post_lang(where, title, body):
    """Return ({title, body}, errors) of one post file in one language."""
    errors = []
    if not title:
        errors.append(f"{where}: no title (the first `# ` heading is the title)")
    elif not body.strip():
        errors.append(f"{where}: nothing after the title")
    return {"title": title, "body": Markup(render_markdown(body))}, errors


def own_post_languages():
    """Languages every English post without `translate: all` is machine-translated into."""
    return (load("translation.yaml") or {}).get("own_post_languages") or []


def post_date(site, code, date):
    """A post's date in the language's own format (e.g. 2026年12月7日), or "" without one."""
    if date is None:
        return ""
    return local_digits(
        site, code, format_skeleton("yMMMd", date, locale=Locale.parse(code, sep="-"))
    )


def main():
    global SITE_URL, OUT
    for arg in sys.argv[1:]:
        if arg.startswith("--out="):
            OUT = os.path.abspath(arg[len("--out=") :])
    site = load("site.yaml")
    SITE_URL = site["url"].rstrip("/")
    texts = {
        code: load("i18n", code + ".yaml")
        for code in site["languages"]
        if os.path.exists(os.path.join(DATA, "i18n", code + ".yaml"))
    }
    posts, post_errors = load_posts(site["languages"])
    moved, moved_errors = load_moved(posts)
    errors = check(site, texts) + post_errors + moved_errors
    if errors:
        print(f"{len(errors)} problem(s):", file=sys.stderr)
        for e in errors:
            print("  " + e, file=sys.stderr)
        sys.exit(1)
    print(f"data OK: {len(texts)} languages, {len(posts)} posts")
    if "--check" in sys.argv[1:]:
        return
    if not posts:
        raise SystemExit("nothing to build: articles/ has no posts")
    for code, t in texts.items():
        t["dir"] = text_dir(code)

    langs = [
        {"code": c, "native": texts[c]["native"], "og_locale": texts[c]["og_locale"]}
        for c in site["languages"]
    ]
    sha, date = last_change()
    updated_url = f"{site['repo']}/commit/{sha}" if sha else None
    env = Environment(
        loader=FileSystemLoader(os.path.join(ROOT, "templates")),
        autoescape=select_autoescape(["html.j2", "xml.j2"]),
        undefined=StrictUndefined,
        keep_trailing_newline=True,
    )
    # A pull request preview is the same site with noindex on every page (templates/robots.html.j2).
    env.globals["preview"] = "--preview" in sys.argv[1:]
    env.globals["security_policies"] = lambda policy: security_policies(site, policy)
    env.globals["goatcounter_script"] = GOATCOUNTER_SCRIPT

    shutil.rmtree(OUT, ignore_errors=True)
    shutil.copytree(os.path.join(ROOT, "static"), OUT)
    # The WebSite in the JSON-LD is one entity shared by every language, so it has one name.
    website_name = site_title(site, texts, REFERENCE)
    paths = build_blog(env, site, texts, langs, posts, website_name, date, updated_url)
    build_moved(env, site, moved, posts)
    write(
        "index.html",
        env.get_template("root.html.j2").render(
            site=site,
            langs=[o for o in langs if o["code"] in paths[BLOG_SLUG]],
            blog_slug=BLOG_SLUG,
            og_locale=texts[REFERENCE]["og_locale"],
            title=website_name,
            jsonld=jsonld(site, None, website_name, website_name),
        ),
    )
    write("sitemap.xml", env.get_template("sitemap.xml.j2").render(site=site, paths=paths))
    print(f"built {sum(map(len, paths.values()))} pages into {os.path.relpath(OUT, ROOT)}/")


def build_blog(env, site, texts, langs, posts, website_name, date, updated_url):
    """Write the blog page and every post for each language; return {path under /<lang>/: codes}.

    A language's blog lists the posts it has; a language without posts has no pages. A post's page (and its language menu) exists only in
    the languages that have the post.
    """
    blog_codes = [c for c in site["languages"] if any(c in p["langs"] for p in posts)]
    pages = [(BLOG_SLUG, "blog.html.j2", None, blog_codes)] + [
        (
            f"{BLOG_SLUG}/{p['slug']}",
            "post.html.j2",
            p,
            [c for c in site["languages"] if c in p["langs"]],
        )
        for p in posts
    ]
    files = {f: p for p in posts for f in p["files"].values()}
    for path, template, post, codes in pages:
        depth = path.count("/") + 1
        page_langs = [o for o in langs if o["code"] in codes]
        for code in codes:
            t = texts[code]
            shown = [
                dict(
                    p["langs"][code],
                    slug=p["slug"],
                    date_text=post_date(site, code, p["date"]),
                )
                for p in ([post] if post else posts)
                if code in p["langs"]
            ]
            if post:
                shown[0]["body"] = Markup(
                    local_links(
                        shown[0]["body"], post["files"][code], f"{code}/{path}/", code, files
                    )
                )
            name = shown[0]["title"] if post else t["blog_h"]
            site_name = site_title(site, texts, code)
            title = f"{name} – {site_name}" if post else site_name
            write(
                os.path.join(code, *path.split("/"), "index.html"),
                env.get_template(template).render(
                    site=site,
                    langs=page_langs,
                    code=code,
                    t=t,
                    posts=shown,
                    path=path,
                    up="../" * (depth + 1),
                    back="../" * path.count("/"),
                    home=f"{site['profile_url']}/{code}/",
                    description=name,
                    title=title,
                    site_name=site_name,
                    notice=t["mt_notice"],
                    jsonld=jsonld(site, code, title, website_name, {"path": path, "name": name}),
                    updated=updated_text(site, code, t["updated"], date),
                    updated_url=updated_url,
                    copyright_from=local_digits(site, code, str(site["copyright_from"])),
                    footer_name=site["name"]["ja"] if code == "ja" else site["name"]["latin_short"],
                ),
            )
    return {path: codes for path, _, _, codes in pages}


def page_url(post, code):
    """Path of a post's page under the site root, in `code` when the post has it, else in its first language."""
    lang = code if code in post["langs"] else next(iter(post["langs"]))
    return f"{lang}/{BLOG_SLUG}/{post['slug']}/"


def local_links(html, source, page, code, files):
    """Turn the relative links of a post into links between pages.

    source is the post's file, page its path under the site root (en/blog/<id>/), files
    {post file: post}. A link written from source to another post's .md file becomes the link to
    that post's page in `code`; a link to a file in static/ becomes the link to that file on the
    site. Any other link is left as written (check_links.py reports the ones that break).
    """

    def fix(m):
        attr, url = m.group(1), unescape(m.group(2))
        if not url or url.startswith(("#", "/", "?")) or SCHEME.match(url):
            return m.group(0)
        cut = min((i for i in (url.find("#"), url.find("?")) if i >= 0), default=len(url))
        rel, rest = urllib.parse.unquote(url[:cut]), url[cut:]
        target = os.path.normpath(os.path.join(os.path.dirname(source), rel))
        if target in files:
            new = page_url(files[target], code)
        elif os.path.commonpath([target, STATIC]) == STATIC and os.path.isfile(target):
            new = os.path.relpath(target, STATIC).replace(os.sep, "/")
        else:
            return m.group(0)
        link = posixpath.relpath(new, page)
        if new.endswith("/"):
            link += "/"
        return f'{attr}="{escape(urllib.parse.quote(link) + rest)}"'

    return LINK_ATTR.sub(fix, str(html))


def load_moved(posts):
    """Return ({old id: post}, errors) from data/moved.yaml ({old id: id}): the old addresses of posts
    that moved, each written as a page that sends the reader to the post (build_moved()).

    An entry whose post is no longer at `id` is skipped with a warning, so moving or renaming a post
    never stops the build; update its entry to keep the old address working."""
    ids = {p["slug"]: p for p in posts}
    moved, errors = {}, []
    for old, new in (load("moved.yaml") or {}).items():
        old, new = str(old), str(new)
        if new not in ids:
            # The post moved again, or is a draft now: the old address is left out, not an error.
            print(f"warning: data/moved.yaml {old}: {new} is not a published post, left out")
        elif old in ids:
            errors.append(f"data/moved.yaml {old}: a page of the blog has this address")
        else:
            moved[old] = ids[new]
    return moved, errors


def build_moved(env, site, moved, posts):
    """Write /<lang>/blog/<old id>/ for each moved post, in each language it has, sending the reader on."""
    for old, post in moved.items():
        for code in post["langs"]:
            page = f"{code}/{BLOG_SLUG}/{old}/"
            write(
                os.path.join(*page.split("/"), "index.html"),
                env.get_template("moved.html.j2").render(
                    site=site,
                    code=code,
                    title=post["langs"][code]["title"],
                    to=posixpath.relpath(page_url(post, code), page) + "/",
                    canonical=f"{site['url']}/{page_url(post, code)}",
                    up="../" * (page.count("/")),
                ),
            )


def site_title(site, texts, code):
    """The blog's name in one language: the owner's name, a dash and `blog_h`."""
    name = site["name"]["ja"] if code == "ja" else site["name"]["latin_title"]
    return f"{name} – {texts[code]['blog_h']}"


def jsonld(site, code, title, website_name, page=None):
    """Structured data (schema.org JSON-LD) for one page.

    The author's @id is the one on the profile site (`profile_url`), so search engines and AI
    assistants join the two sites into one person. `page` is {path, name}; None for the root page.
    """
    base, profile = site["url"], site["profile_url"]
    name = site["name"]
    person = {
        "@type": "Person",
        "@id": f"{profile}/#person",
        "name": name["latin_short"],
        "alternateName": [name["latin"], name["ja"]],
        "url": f"{profile}/",
    }
    website = {
        "@type": "WebSite",
        "@id": f"{base}/#website",
        "url": f"{base}/",
        "name": website_name,
        "author": {"@id": person["@id"]},
    }
    graph = [website, person]
    if page:
        url = f"{base}/{code}/{page['path']}/"
        graph.insert(
            0,
            {
                "@type": "WebPage",
                "@id": f"{url}#page",
                "url": url,
                "name": title,
                "description": page["name"],
                "inLanguage": code,
                "isPartOf": {"@id": website["@id"]},
                "author": {"@id": person["@id"]},
            },
        )
    data = {"@context": "https://schema.org", "@graph": graph}
    # Escape "</" so the JSON can never close the surrounding <script> element.
    return Markup(json.dumps(data, ensure_ascii=False, indent=1).replace("</", "<\\/"))


def is_external(href):
    """True for an http(s) URL that points outside this site."""
    if not href.lower().startswith(("http://", "https://")):
        return False
    return not (SITE_URL and (href == SITE_URL or href.startswith(SITE_URL + "/")))


def open_external_in_new_tab(html):
    """Add target="_blank" rel="noopener noreferrer" to every <a> that leaves the site."""

    def fix(m):
        attrs = m.group(1)
        href = HREF.search(attrs)
        if (
            not href
            or not is_external(href.group(1))
            or re.search(r"\btarget\s*=", attrs, re.IGNORECASE)
        ):
            return m.group(0)
        if re.search(r"\brel\s*=", attrs, re.IGNORECASE):
            raise SystemExit(
                f"external link already has rel=, set target/rel in one place: {m.group(0)}"
            )
        return f'<a{attrs} target="_blank" rel="noopener noreferrer">'

    return A_TAG.sub(fix, html)


def write(rel, text):
    if rel.endswith(".html"):
        text = open_external_in_new_tab(text)
    path = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
