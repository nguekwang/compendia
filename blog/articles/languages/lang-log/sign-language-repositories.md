# Lang Log: 手話のリポジトリ

## 8. 手話のリポジトリ

- 調べた日: 2026-12-22
- 「未確認」は、ページを直接開いて確かめていない所
- URL は、この環境から開けないため、開いて確かめていない(未確認)

| # | サービス | 中身 | ライセンス | API・ダウンロード | 資源表につなぐ案 | URL |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Sign Language Dataset Compendium(ハンブルク大学) | 手話のコーパスと辞書の目録、各資料のライセンスつき | 目録自体は未確認 | HTML のみ | 手話の資料を探す入口として一番まとまっている。言語ごとに URL を組めるかは未確認 | https://www.sign-lang.uni-hamburg.de/lr/compendium/ |
| 2 | sign-lang@LREC Anthology(ハンブルク大学) | 手話の論文と資料の一覧 | 論文ごと(多くは CC BY-NC 4.0) | HTML | 論文の出典として | https://www.sign-lang.uni-hamburg.de/lrec/ |
| 3 | Global Signbank(ラドバウド大学ほか) | オランダ手話(NGT)、フラマン手話(VGT)などの語彙データベース | ソフトは BSD-3、データは資料ごと(NGT は CC BY 4.0 と CC BY-NC-SA 4.0 の記載が食い違う)、既定は非公開 | 公開分は書き出し可、API は見つからず | 収録言語だけ Data の行 | https://signbank.cls.ru.nl/ |
| 4 | Auslan Signbank、BSL SignBank など | 各国手話の辞書(Signbank のソフトを使用) | 各サイトの条件 | サイトによる | 収録言語だけ Data の行 | https://auslan.org.au/ |
| 5 | NZSL Online Dictionary | ニュージーランド手話の辞書 | 公式は個人・教育利用のみ、改変・商用は要許可、AI の学習への利用を禁止 | GitHub に古い写し(CC BY-NC-SA 3.0 と記載) | リンクだけなら可。データの取り込みは不可 | https://www.nzsl.nz/ |
| 6 | ASL-LEX 2.0 | アメリカ手話 2,723 語、頻度・類像性・音韻の符号 | CC BY-NC 4.0(OSF のページ自体は未確認) | OSF で表計算の形でダウンロード | ase だけ Data の行 | https://asl-lex.org/ |
| 7 | Spread the Sign | 多言語の手話辞書、動画60万本以上、約23手話(数は資料で違う) | 独自 | アプリと Web のみ | 収録言語だけリンク(URL の形は未確認) | https://www.spreadthesign.com/ |
| 8 | SignPuddle / SignBank.org(SignWriting) | 利用者が作る手話の辞書、SignWriting の Unicode(SWU)で保存 | ソフトは GPL3、データは不明。整えた派生の SignBank+ は CC BY 4.0 | 辞書ごとに JSON や TSV(古いリンクは切れている報告あり) | SignWriting の文字ページ、各手話の Data の行 | https://www.signbank.org/signpuddle/ |
| 9 | DGS-Korpus(ハンブルク大学) | ドイツ手話のコーパス、公開分は約50時間の動画と注釈、DOI あり | 研究目的のみ | 研究目的なら公開分をダウンロード可 | gsg の Data の行 | https://www.sign-lang.uni-hamburg.de/meinedgs/ |
| 10 | Corpus NGT(The Language Archive) | オランダ手話の対話の動画72時間以上 | CC BY-NC-SA 3.0 NL(注釈は 4.0 の記載も) | The Language Archive から | dse の Data の行 | https://www.ru.nl/corpusngt/ |
| 11 | BSL Corpus | イギリス手話のコーパス | 未確認(公開と制限の二段) | 未確認 | bfi の Data の行 | https://bslcorpusproject.org/ |
| 12 | Auslan Corpus(ELAR、LDaCA) | オーストラリア手話のコーパス | ELAR 版は私的研究のみ、新しい版は LDaCA で Full(研究者)と Lite(一般) | LDaCA から | asf の Data の行 | https://www.ldaca.edu.au/ |
| 13 | The Language Archive、ELAR、PARADISEC、CLARIN VLO、OLAC | 言語一般のアーカイブ、手話の資料も含む | 資料ごと | 目録は検索可(OLAC は ISO 639-3 で引ける) | CLARIN はすでに ISO 639-3 でリンク済み。OLAC と ELAR は候補 | https://archive.mpi.nl/ |
| 14 | How2Sign | アメリカ手話の動画と英語の対訳 | CC BY-NC 4.0 | Hugging Face などに写し | ase の Data の行 | https://how2sign.github.io/ |
| 15 | WLASL | アメリカ手話の単語の動画、約12,000 | 学術・計算目的のみ(C-UDA)、商用不可 | Hugging Face に写し | ase の Data の行 | https://dxli94.github.io/WLASL/ |
| 16 | YouTube-ASL(Google) | YouTube の手話動画約1,000時間と英語字幕 | 未確認 | GitHub | ase の Data の行 | https://github.com/google-research/google-research/tree/master/youtube_asl |
| 17 | Hugging Face の手話データセット | 「sign language」で検索して101件(2026-12-22) | データセットごと | API あり | 今の Hugging Face のリンク(Data の行)で、手話の記録にも同じように出る | https://huggingface.co/datasets?search=sign%20language |
| 18 | sign-language-processing(GitHub) | 手話のデータセットの読み込み、ポーズの形式などのツール | ツールごと | GitHub、PyPI | Software の行の候補 | https://github.com/sign-language-processing |

