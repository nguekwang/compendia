# Lang Log: 音素目録のリポジトリ

## 10. 音素目録のリポジトリ

- 調べた日: 2026-12-23
- 「未確認」は、ページを直接開いて確かめていない所
- URL は、この環境から開けないため、開いて確かめていない(未確認)

| # | サービス | 中身 | PHOIBLE との関係 | ライセンス | API・ダウンロード | Lang Log での扱い | URL |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | PHOIBLE | 音素目録と弁別素性。2.0(2019)で 3,020 目録、2,186 言語 | 本体(下の多くを集めたもの) | データは CC BY 4.0、コードは MIT(GitHub の README で確認) | GitHub に CSV と RData、CLDF | すでに使用(音素の表) | https://phoible.org/ |
| 2 | UPSID(UCLA) | 451 言語の音素目録(Maddieson) | PHOIBLE に収録 | 未確認 | PHOIBLE の中に写し | PHOIBLE 経由ですでに使用。音素の表で最初に出す出典 | https://phoible.org/contributors/UPSID |
| 3 | SAPhon | 南アメリカの言語の音素目録、359 言語(2019 年の比較記事の数) | PHOIBLE に収録(独立のサイトもある) | 未確認(CLDF 版にも記載なし) | Web、CLDF 版(cldf-datasets/saphon) | PHOIBLE 経由ですでに使用 | https://linguistics.berkeley.edu/saphon/ |
| 4 | EURPhon(ユーラシアの音素目録、Nikolaev) | ユーラシアの言語の音素目録、416 言語(同じ比較記事の数) | PHOIBLE に収録(独立のサイトもある) | 未確認(CLDF 版の記載は MIT) | Web、JSON、CLDF 版 | PHOIBLE 経由ですでに使用(ea) | https://eurphon.info/ |
| 5 | LAPSyD(リヨン・アルバカーキ) | 約700 言語の音素目録、音節構造、強勢、声調。検索と地図。UPSID の後継 | 独立(競合) | 未確認 | Web、CLDF 版(cldf-datasets/lapsyd) | まだ使っていない。音節構造と声調は PHOIBLE にない | https://lapsyd.huma-num.fr/ |
| 6 | BDPROTO | 祖語と古代語の音素目録、137 言語(同じ比較記事の数) | 独立(競合) | 未確認(CLDF 版にも記載なし) | CSV、SQL、CLDF 版 | まだ使っていない。祖語の記録の Data の行の候補 | https://github.com/cldf-datasets/bdproto |
| 7 | SegBo | 借用でできた音素のデータベース | 独立(補う) | 未確認(CLDF 版にも記載なし) | CLDF 版 | まだ使っていない | https://github.com/cldf-datasets/segbo |
| 8 | JIPA の音素目録(Baird ほか 2021) | Journal of the IPA の Illustrations から集めた音素目録 | 独立(競合) | CC0(CLDF 版の記載) | CLDF 版 | まだ使っていない | https://github.com/cldf-datasets/jipa |
| 9 | WALS の音韻の章(1〜19 章) | 子音の数、母音の数などの特性 | 独立(補う) | CC BY 4.0(CLDF 版の記載) | CLDF 版 | すでに使用(特性) | https://wals.info/ |
| 10 | CLTS | 表記ゆれをそろえる音の一覧(各データベースの記号の対応) | 独立(補う) | 未確認 | CLDF 版 | まだ使っていない。IPA の表記の統一の話(別スレッド)と関係 | https://clts.clld.org/ |
| 11 | PHOIBLE のほかの元資料(SPA、AA、ER、RA、GM、UZ、PH) | スタンフォード音韻アーカイブ、アフリカ、オーストラリア、インドなどの音素目録 | PHOIBLE に収録 | PHOIBLE のデータとして CC BY 4.0 | PHOIBLE の中 | PHOIBLE 経由ですでに使用 | https://phoible.org/contributors |

