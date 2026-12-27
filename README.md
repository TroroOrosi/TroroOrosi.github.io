# FORMEIA の公開検証記録

https://troroorosi.github.io/ （日本語）　https://troroorosi.github.io/en/ （English）

原稿の数字、移したデータの件数、AIが書いたコードが合っているかを確かめる活動のページです。直しにつながった例を2件、ページの上で動かして確かめられます。

- `index.html`、`en/index.html`：直しにつながった例、書き直した集計を外の人が試した記録、道具、報告の頼み方、こちらの間違い
- `assets/errata.js`：動かして確かめる部分。外へは何も送りません。「いまの様子をGitHubで調べる」を押した時だけ `api.github.com` を読みます。
- `src/`：2つのページを作る元。文は `text_ja.py` と `text_en.py`、作るのは `python src/build.py`
- `csv-check/`、`kintai-rpa/`、`nagashikomi/`、`epub-sample/`、`claude-gate/`、`script-check/`：見本と道具

## 改訂記録

- 2026-12-27：前の版にあった「人の工程で確かめ直す」等の事実と異なる記述、および GitHub Pages 上の価格表・受託先直リンクを撤去し、検証記録・無料ツール・過程リンク中心の構成へ改訂しました。

## 間違いを見つけたら

[Issue](https://github.com/TroroOrosi/TroroOrosi.github.io/issues/new) に書いてください。誰でも読める場所なので、名前や資料は書かないでください。

## ライセンス

自作のコードと文書は [MIT License](LICENSE) です。次の物は対象外です。

- `assets/fonts/`：[BIZ UDP明朝](https://github.com/googlefonts/morisawa-biz-ud-mincho) と [BIZ UDPゴシック](https://github.com/googlefonts/morisawa-biz-ud-gothic) から、ページで使う字だけを取り出した物。SIL Open Font License 1.1（`assets/fonts/OFL-*.txt`）
- `nagashikomi/` の本文と画像：厚生労働省「モデル就業規則（令和７年12月版）」（https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/zigyonushi/model/index.html）を加工して作成した見本です。出典と利用条件は厚生労働省の配布ページに従います。
