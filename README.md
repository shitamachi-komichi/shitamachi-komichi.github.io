# 下町AI映像レーダー / 香りの小径

`ai-video-radar-jp/` と `kaori-no-komichi/` が公開されるページです。自動で書き出すので、直接は編集しません。

- `index.html` … 2サイトへの入口ページ（手で書いたもの。build.mjs は触らない）
- `_src/content/サイト名/` … 追加した記事（1記事1ファイル）
- `_src/sites/サイト名/` … デザイン、初期記事、広告設定（元サイトのコード）
- `_src/rules/` … 記事作成のルール
- `_src/config.json` … 公開先のURLと、Google確認コード

## 記事を足す
```
node _src/tools/articles.mjs list ai-video-radar-jp
node _src/tools/articles.mjs add ai-video-radar-jp 記事.json
node _src/tools/build.mjs
```
Node.js 20.11以上とPython 3が必要です。
