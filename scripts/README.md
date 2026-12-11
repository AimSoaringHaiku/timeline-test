# scripts/ — 取得・照合用スクリプト

公開されている一次資料（厚労省・PMDA）を取得し、計算で突き合わせるためのものです。
作業フォルダ（リポジトリ直下など）に `f9/` と `pmda/` を作って実行します。必要なもの: Python 3、`pdftotext`（poppler）、`openpyxl`。
**APIキーなどの秘密情報は、このリポジトリに置きません。**

## 新薬の収載一覧（中医協総会資料）
1. `python3 scripts/shinyaku_links.py` — 各回の総会ページから「新規薬価収載」「14日ルール」のPDFリンクを `f9/links.json` に保存
2. `python3 scripts/fetch_pdfs.py` — PDFを `f9/` に保存
3. `python3 scripts/parse_shinyaku.py` — 新医薬品一覧表を `f9/shin2.json` に抽出（回、収載予定日、No、銘柄名、会社（列が崩れるため不確か）、承認区分）

総会ページのID（`shinyaku_links.py` 内の `pages`）は、回が増えたら追記します。

## 承認日の照合（PMDA）
- PMDA「新医薬品の承認品目一覧」のExcel（年度別）を `pmda/` に置き、`python3 scripts/match_approval.py` で薬剤名から承認日の候補を探す
- ファイル名（`pmda/000277966.xlsx` など）はPMDAの更新で変わるので、スクリプト内を書き換える
- 名称の一致による「候補」です。収載まで30〜120日の範囲外は要確認として扱います

## その他
- `html_to_text.py` — HTMLを、リンク付きのテキストにする
- `legacy_build_xlsx.py` — 最初にxlsxを作ったときのもの（今のシートはGoogle Sheetsのコネクタで更新）。参考用

## 守ること
- 確認していない日付や数値は、確定として書かない（①検証状態は未照合のまま）
- 取得したページは、取得日を記録する
- サイトが自動アクセスを拒否している場合は、迂回しない
