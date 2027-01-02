# Lang Log: データソースの一覧

## 1. データソースの一覧

スプレッドシートに出てくるデータソースを全部並べた。「使用中」は、スプレッドシートの中で Lang Log がすでに使っていると書かれているもの。「候補」は、リポジトリの調べ(7〜10)で挙がっただけのもの。

### 1.1 Lang Log が使っているデータソース

| # | データソース | 何に使っているか(スプレッドシートの記載) | 出てくる節 |
| --- | --- | --- | --- |
| 1 | Glottolog | 記録の名前と系統の木、記録の属性(level, category, classification, subclassification, med, medovertime, aes, bib) | 5, 6, 14, 15 |
| 2 | Wikidata | URL の綴りに使う英語名、表示言語ごとの名前(CLDR の次)、言語の書記体系(P282)と文字の ISO 15924(P506) | 5, 7 |
| 3 | WALS | 特性 192 件(分野、章、選択肢、言語ごとの値)、名前の比べ先 | 5, 6, 10, 13, 14 |
| 4 | CLDR | 表示言語ごとの名前(各国語の標準名)、言語ごとの使用文字 | 5, 7 |
| 5 | PHOIBLE | 音素の表 | 10 |
| 6 | UPSID(UCLA) | PHOIBLE 経由。音素の表で最初に出す出典 | 10 |
| 7 | SAPhon | PHOIBLE 経由 | 10 |
| 8 | EURPhon | PHOIBLE 経由(ea) | 10 |
| 9 | PHOIBLE のほかの元資料(SPA、AA、ER、RA、GM、UZ、PH) | PHOIBLE 経由 | 10 |
| 10 | Unicode Character Database(UCD)、点字ブロック | source-data で使用(Scripts.txt、UnicodeData.txt) | 7, 9 |
| 11 | ISO 15924 登録簿 | 文字コードの一覧(iso15924.txt)、点字の Brai | 7, 9 |
| 12 | Noto フォント | 文字の見本の描画 | 7 |
| 13 | Wikimedia Commons | フォントで描けない文字の見本の画像 | 7 |
| 14 | Hugging Face | 記録の Data の行のリンク | 8 |
| 15 | CLARIN VLO | ISO 639-3 でのリンク | 8 |
| 16 | Grambank | 取り込む予定(特性の一覧に足す) | 6 |

### 1.2 調べた候補のデータソース

| # | データソース | 種類 | 節 |
| --- | --- | --- | --- |
| 1 | ScriptSource(SIL) | 文字 | 7 |
| 2 | World's Writing Systems | 文字 | 7 |
| 3 | Script Encoding Initiative(UC Berkeley) | 文字 | 7 |
| 4 | Atlas of Endangered Alphabets | 文字 | 7 |
| 5 | Omniglot | 文字 | 7 |
| 6 | WikiPron | 文字(発音) | 7 |
| 7 | Epitran | 文字(発音への変換) | 7 |
| 8 | CDLI | 文字(楔形文字) | 7 |
| 9 | ORACC | 文字(楔形文字) | 7 |
| 10 | Mnamon(ピサ高等師範学校) | 文字(古代) | 7 |
| 11 | Sign Language Dataset Compendium(ハンブルク大学) | 手話 | 8 |
| 12 | sign-lang@LREC Anthology(ハンブルク大学) | 手話 | 8 |
| 13 | Global Signbank(ラドバウド大学ほか) | 手話 | 8 |
| 14 | Auslan Signbank、BSL SignBank など | 手話 | 8 |
| 15 | NZSL Online Dictionary | 手話 | 8 |
| 16 | ASL-LEX 2.0 | 手話 | 8 |
| 17 | Spread the Sign | 手話 | 8 |
| 18 | SignPuddle / SignBank.org(SignWriting) | 手話 | 8 |
| 19 | DGS-Korpus(ハンブルク大学) | 手話 | 8 |
| 20 | Corpus NGT(The Language Archive) | 手話 | 8 |
| 21 | BSL Corpus | 手話 | 8 |
| 22 | Auslan Corpus(ELAR、LDaCA) | 手話 | 8 |
| 23 | The Language Archive、ELAR、PARADISEC、OLAC | 言語一般のアーカイブ | 8 |
| 24 | How2Sign | 手話 | 8 |
| 25 | WLASL | 手話 | 8 |
| 26 | YouTube-ASL(Google) | 手話 | 8 |
| 27 | sign-language-processing(GitHub) | 手話(ツール) | 8 |
| 28 | liblouis | 点字 | 9 |
| 29 | liblouis braille-specs | 点字 | 9 |
| 30 | World Braille Usage(第3版、2013) | 点字 | 9 |
| 31 | ICEB(国際英語点字協議会) | 点字 | 9 |
| 32 | BANA(北米点字協議会) | 点字 | 9 |
| 33 | 日本点字委員会 | 点字 | 9 |
| 34 | LAPSyD(リヨン・アルバカーキ) | 音素目録 | 10 |
| 35 | BDPROTO | 音素目録 | 10 |
| 36 | SegBo | 音素目録 | 10 |
| 37 | JIPA の音素目録(Baird ほか 2021) | 音素目録 | 10 |
| 38 | CLTS | 音素目録(記号の対応) | 10 |

