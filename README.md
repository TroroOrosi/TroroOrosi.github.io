# FORMEIA 公開ツール・事業ページ（TroroOrosi.github.io）

公開URL：https://troroorosi.github.io/

創造機構 FORMEIA の公開ツール群・検証記録・問い合わせ窓口の案内ページです。

## 含まれる実物
- `/index.html`：FORMEIA 事業ページ（目的別の入口・公開実物8件・制作工程と訂正ログ・実務メニュー・反応とフィードバック窓口）
- `/script-check/index.html`：動画台本・記事の「公開前の数字照合」ツール（完全オフライン動作・外部送信ゼロ）
- `/ogp.png`・`/favicon.svg`・`/robots.txt`・`/sitemap.xml`：共有カード・検索クローラ向け定義

## 関連リポジトリ
- [ja-doi-check](https://github.com/TroroOrosi/ja-doi-check) — 日本語原稿の DOI（Crossref・JaLC・DataCite）・arXiv ID 照合
- [yoko](https://github.com/TroroOrosi/yoko) — 原稿の文と論文要旨の原文を並べて確認印を CSV 保存
- [open-reaudit-lab](https://github.com/TroroOrosi/open-reaudit-lab) — 公開論文（Pantheon+SH0ES）の独立再計算と前提感度ラボ
- [ai-work-handoff](https://github.com/TroroOrosi/ai-work-handoff) — 追加導入なしで AI に仕事を任せる手順と失敗検証 9 場面
- [test-weakening-audit](https://github.com/TroroOrosi/test-weakening-audit) — AI PR のテスト弱体化の実測と監査 CLI
- [tool-pick-observatory](https://github.com/TroroOrosi/tool-pick-observatory) — MCP ツール説明文の変更前後の比較
- [audit-replay](https://github.com/TroroOrosi/audit-replay) — 緑の CI が付いた PR を判定する練習

## 感想・誤判定の報告
- [GitHub Issue（定型下書き）](https://github.com/TroroOrosi/TroroOrosi.github.io/issues/new)
- Zenn：https://zenn.dev/formeia ／ note：https://note.com/formeiaproject ／ X：https://x.com/FORMEIA

## ライセンス
本リポジトリの自作コードおよび自作文書は [MIT License](LICENSE) です。

ただし、`nagashikomi/` 配下の HTML 本文および画像（`nagashikomi/img/`）は、厚生労働省「モデル就業規則（令和７年12月版）」（https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/zigyonushi/model/index.html）を加工して作成した見本であり、MIT License の対象外です。当該部分の出典表記および利用条件は厚生労働省の配布ページ・利用規約に従います。
