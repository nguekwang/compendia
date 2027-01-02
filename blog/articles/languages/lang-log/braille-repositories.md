# Lang Log: 点字のリポジトリ

## 9. 点字のリポジトリ

- 調べた日: 2026-12-23
- 「未確認」は、ページを直接開いて確かめていない所
- URL は、この環境から開けないため、開いて確かめていない(未確認)

| # | サービス | 中身 | ライセンス | API・ダウンロード | 資源表につなぐ案 | URL |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Unicode の点字ブロック(U+2800〜U+28FF) | 8点の点字の256通りの形すべて。形だけで、どの字に当たるかは決めていない。元は ISO 11548-1 | Unicode License v3(自由に使える) | UCD に含まれる | Lang Log の元データ(Scripts.txt、UnicodeData.txt)にすでにある | https://www.unicode.org/charts/PDF/U2800.pdf |
| 2 | ISO 15924 の Brai | 点字の文字コード(Brai、570) | 自由に使える | テキストでダウンロード可 | Lang Log の元データ(iso15924.txt)にすでにある。文字の記録に出ているかは未確認 | https://www.unicode.org/iso15924/ |
| 3 | liblouis | 点字の変換(墨字と点字の相互変換)のライブラリと約200の点字表(言語ごと、略字の有無ごと) | ライブラリは LGPL(リポジトリの COPYING.LESSER は 2.1、資料によって 3 以降の記載もある)、コマンドは GPL 3 以降 | GitHub、各 OS のパッケージ | Software の行の候補。点字表の名前に言語コードがあるので、言語ごとに組める見込み(未確認) | https://github.com/liblouis/liblouis |
| 4 | liblouis braille-specs | 各国の点字の規則文書の集め場所(アラビア語、オランダ語、ハンガリー語、インドの諸言語、クメール語など) | 文書ごと(未確認) | GitHub | Data の行の候補(言語ごとのフォルダがあるものだけ) | https://github.com/liblouis/braille-specs |
| 5 | World Braille Usage(第3版、2013) | 世界の点字の一覧(言語ごとの点字の割り当て)。Perkins、ICEB、米国議会図書館 NLS、UNESCO | 未確認 | PDF(braille-specs に写し) | 言語ごとの点字があるかの出典の候補 | https://github.com/liblouis/braille-specs |
| 6 | ICEB(国際英語点字協議会) | 統一英語点字(UEB)の規則 | 未確認 | PDF | 英語(eng)の点字の規則として | https://iceb.org/ |
| 7 | BANA(北米点字協議会) | 北米の英語点字の規則と資料 | 未確認 | PDF | 英語(eng)の点字の規則として | https://www.brailleauthority.org/ |
| 8 | 日本点字委員会 | 日本点字表記法(2018年版)。現代日本語の点字の書き方の規則 | 未確認(冊子で販売) | 冊子のみ(未確認) | 日本語(jpn)の点字の規則として。リンク先にするかは要検討 | http://www.braille.jp/ |

