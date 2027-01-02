# Lang Log: 文字のリポジトリ

## 7. 文字のリポジトリ

- 調べた日: 2026-12-22
- 「未確認」は、ページを直接開いて確かめていない所
- URL は、この環境から開けないため、開いて確かめていない(未確認)

| # | サービス | 中身 | ライセンス | API・ダウンロード | 資源表につなぐ案 | URL |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Unicode Character Database(UCD) | 文字の一覧と性質、Unihan(漢字) | Unicode License v3(自由に使える) | 全部ダウンロード可 | すでに source-data で使用。リンク先としては文字ごとのページがないので不向き | https://www.unicode.org/ucd/ |
| 2 | CLDR | 言語ごとの使用文字(exemplar)など、言語と地域のデータ | Unicode License v3(自由に使える) | 全部ダウンロード可 | すでに source-data で使用。リンク先としては文字ごとのページがないので不向き | https://cldr.unicode.org/ |
| 3 | ISO 15924 登録簿(unicode.org/iso15924) | 文字コードの公式一覧 | 自由に使える | テキストでダウンロード可 | すでに使用(iso15924.txt) | https://www.unicode.org/iso15924/ |
| 4 | ScriptSource(SIL) | 文字ごと、言語と文字の組ごとの解説、利用者が投稿し管理者が確認 | 未確認(SIL の運営、検索で見つからず) | 一括ダウンロードは見つからず | ISO 15924 コードや ISO 639-3 コードで URL を組める見込み(未確認)。Data の行の候補 | https://scriptsource.org/ |
| 5 | World's Writing Systems | 292 文字、各文字の代表字形、時代・地域・Unicode の収録状況 | 未確認 | なし | 文字ページ向き。Unicode 未収録の文字を知るのに役立つ | https://www.worldswritingsystems.org/ |
| 6 | Script Encoding Initiative(UC Berkeley) | Unicode 未収録の文字の一覧と提案の進み具合 | 未確認 | HTML のみ | 文字ページ向き(未収録の文字のとき) | https://linguistics.berkeley.edu/sei/ |
| 7 | Atlas of Endangered Alphabets | 消えかけている文字の解説と写真 | 未確認 | なし | 文字ページ向き | https://www.endangeredalphabets.net/ |
| 8 | Omniglot | 約300の文字と1,000以上の人工文字の解説 | 独自(再利用不可と見るべき) | なし | 中身の正確さに疑問の声がある。つなぐなら慎重に | https://www.omniglot.com/ |
| 9 | Wikidata | 言語の書記体系(P282)、文字の ISO 15924(P506) | CC0 | SPARQL、ダンプ | すでに言語で使用。文字と言語の対応の出典として強い候補 | https://www.wikidata.org/ |
| 10 | Wikimedia Commons | 文字の見本画像 | 画像ごとに CC など | API あり | すでにフォントで描けない見本に使用 | https://commons.wikimedia.org/ |
| 11 | Noto フォント | ほぼ全文字のフォント | SIL OFL 1.1 | GitHub | すでに見本の描画に使用 | https://github.com/notofonts |
| 12 | WikiPron | Wiktionary 由来の語と発音(IPA)の組、言語と文字ごとのファイル | コードは Apache 2.0、データは Wiktionary の条件(CC BY-SA の見込み、未確認) | GitHub で一括 | ISO 639-3 で Data の行に足せる。IPA の表記ルールの話(別スレッド)とも関係 | https://github.com/CUNY-CL/wikipron |
| 13 | Epitran | 文字から IPA への変換(言語と文字の組ごと、例 ara-Arab) | MIT | PyPI、GitHub | Software の行の候補 | https://github.com/dmort27/epitran |
| 14 | CDLI(楔形文字) | 楔形文字の粘土板の目録と翻字 | 未確認 | GitHub に日次の一括データ、API、SPARQL | アッカド語(akk)、シュメール語(sux)などの記録の Data の行 | https://cdli.mpiwg-berlin.mpg.de/ |
| 15 | ORACC(楔形文字) | 注釈付きの楔形文字コーパス | 既定は CC BY-SA 3.0、プロジェクトごとに違う | 一括ダウンロード可 | アッカド語(akk)、シュメール語(sux)などの記録の Data の行 | https://oracc.museum.upenn.edu/ |
| 16 | Mnamon(ピサ高等師範学校) | 古代地中海の文字ごとの電子資料の目録 | 未確認 | なし | 古代の文字のページ向き | https://lila.sns.it/mnamon/ |

