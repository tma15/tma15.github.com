# サイトの原稿とビルド

このフォルダに原稿、画像、Hugo設定、テーマをまとめています。GitHub Actionsでビルドした結果をGitHub Pagesで公開しています。

- `content/`: 記事、固定ページ、プロフィール用トップページのMarkdown。
- `static/`: 従来サイトの画像など。
- `hugo.toml`: 新構成の設定。以前の設定はDropbox側に残っています。
- `themes/adritian/`: Adritianテーマの必要なファイル。MITライセンスは同フォルダの `LICENSE` を参照。取得元: https://github.com/zetxek/adritian-free-hugo-theme 、コミット `92993e3ff325f52f036d198a649d29b91c5d8c44`。
- `layouts/`: 従来の記事にある画像ショートコードと数式表示の互換設定。

## ビルド

Hugo（バージョンは `.hugo-version` を参照）とNode.js 22が必要です。Hugoを更新するときは `.hugo-version` を変更してください。`site/` で `npm ci` を実行後、Dart Sassの実行ファイルをPATHに追加してから `hugo` を実行します。たとえばApple Silicon Macでは次のとおりです。

```sh
cd site
npm ci
export PATH="$PWD/node_modules/sass-embedded-darwin-arm64/dart-sass:$PATH"
hugo
python3 scripts/check_migration.py
hugo server
```

Linux x64では、PATHに追加するディレクトリを `node_modules/sass-embedded-linux-x64/dart-sass` に置き換えます。ビルド結果はGit管理しない `public/` に出力します。

PRではGitHub Actionsがビルドと旧サイトのサイトマップURL・記事内のローカル画像を確認し、結果をアーティファクトに保存します。

## 公開

`main` へのpush（PRのマージを含む）をきっかけに、`site-deploy.yml` がビルドと移行チェックを実行し、成功した場合にGitHub Pagesへ公開します。PRの検証だけでは公開しません。GitHub Actionsの画面から手動実行することもできます。公開対象は `main` のみです。
