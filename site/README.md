# サイトの原稿とビルド

このフォルダに原稿、画像、Hugo設定、テーマをまとめています。公開中のサイトはまだ従来のHTMLで、新構成は移行・確認中です。

- `content/`: 記事、固定ページ、プロフィール用トップページのMarkdown。
- `static/`: 従来サイトの画像など。
- `hugo.toml`: 新構成の設定。以前の設定はDropbox側に残っています。
- `themes/adritian/`: Adritianテーマの必要なファイル。MITライセンスは同フォルダの `LICENSE` を参照。取得元: https://github.com/zetxek/adritian-free-hugo-theme 、コミット `92993e3ff325f52f036d198a649d29b91c5d8c44`。
- `layouts/`: 従来の記事にある画像ショートコードと数式表示の互換設定。

## ビルド

Hugo 0.170.1とNode.js 22が必要です。`site/` で `npm ci` を実行後、Dart Sassの実行ファイルをPATHに追加してから `hugo` を実行します。たとえばApple Silicon Macでは次のとおりです。

```sh
cd site
npm ci
export PATH="$PWD/node_modules/sass-embedded-darwin-arm64/dart-sass:$PATH"
hugo
python3 scripts/check_migration.py
hugo server
```

Linux x64では、PATHに追加するディレクトリを `node_modules/sass-embedded-linux-x64/dart-sass` に置き換えます。ビルド結果はGit管理しない `public/` に出力します。

GitHub Actionsはビルドと旧サイトのサイトマップURL・記事内のローカル画像を確認し、結果をアーティファクトに保存します。公開はまだ行いません。テーマの見た目、記事本文、数式、埋め込みやリンクなどは公開前に確認が必要です。

## 公開の準備

`site-deploy.yml` はGitHub Pagesに公開するための手動実行専用ワークフローです。通常のpushでは公開しません。利用にはワークフローをGitHubに反映し、リポジトリのSettings → Pagesで公開元をGitHub Actionsに設定する必要があります。公開前にビルド・表示を確認し、実行するブランチと `github-pages` 環境の制限を確認してください。手動実行すると現在の公開サイトが置き換わります。
