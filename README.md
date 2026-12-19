# hikaku-note

比較アフィリエイトサイトの静的HTMLリポジトリ（非公開・準備中）。

- 全ページ noindex、robots.txt は Disallow（公開判断は規約チェックリスト通過後）
- 記事本文・アフィリエイトリンクはまだ置かない
- 構成案: 比較アフィリ プロジェクトの「hikaku-note_最小骨組み案_v1.md」

## 使い方
```
python3 scripts/build.py
```
`data/articles.json` を読み、`index.html`・`sitemap.xml`・`robots.txt` を再生成します。
記事を足すときは `articles/<slug>.html` を作り、`data/articles.json` に1件追記します（`published: true` のものだけ一覧とsitemapに載ります）。

## 設定
`data/site.json` の `base_url`（未取得ドメイン: https://hikaku-note.jp 想定）と `indexable`（false の間は noindex / Disallow）。
