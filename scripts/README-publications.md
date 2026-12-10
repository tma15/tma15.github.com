# 論文候補の検出

月初と手動実行で OpenAlex の著者 A5109580043 を照会し、既存の論文・発表の DOI または正規化したタイトルに一致しない候補を `publication-candidates.md` として確認用 PR にまとめます。URL未掲載の太字タイトルも照合し、DOIが見つかれば同じPRにURL追加候補として掲載します。著者・掲載先・年や出版版を確認し、適切であれば手動でリンクを追加してください。DOIがOpenAlexに登録されるまで検出されません。公開ページは変更しません。著者 ID は既存論文と所属により照合しましたが、OpenAlex の著者名寄せや収録は不完全です。特に国内発表、別著者 ID に分かれた論文、同姓同名、プレプリントと出版版は本人が確認してください。同じタイトルの別発表は一致とみなされるため、自動検出されない場合があります。

候補を掲載するときは `site/content/home/home.md` に手動で追記してください。対象外の候補を再通知しない場合は `publication-ignore.json` に OpenAlex ID（例 `A...` ではなく作品の `W...`）、DOI、またはタイトルを登録します。PR の候補ファイルは確認用で、掲載後や除外後は削除できます。候補がなくなれば自動更新で削除されます。

OpenAlex は標準ページングで取得します。無料 API キーは任意で、GitHub Actions の secret `OPENALEX_API_KEY` に設定できます。Crossref の DOI が存在しない場合は未登録として扱い、その他の API エラーはジョブを失敗させ、空の結果で候補を消しません。API の制限や情報量は変わる可能性があります。[OpenAlex 認証・制限](https://help.openalex.org/api/authentication/) / [Crossref REST API](https://www.crossref.org/documentation/retrieve-metadata/rest-api/)。

GitHub の Actions 設定で workflow に PR 作成を許可する必要があります。既定の `GITHUB_TOKEN` で作成された PR は他の workflow を通常起動しません。必要な確認は手動で実行してください。

ローカル実行: `python3 scripts/publication_candidates.py`。 API キーを使う場合は `OPENALEX_API_KEY` 環境変数を設定します。

既存の除外 `W3095000042` は、掲載済みの「ニューラル要約モデルのための原文書と要約対の差分に基づく語彙構築方法」の英語タイトルです。
