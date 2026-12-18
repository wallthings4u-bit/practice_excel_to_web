# practice_excel_to_web

Automation 360（Community Edition / 日本語 UI）を用いた、Excel 読み込みから Web フォーム入力・ファイル退避・例外ログ出力までの最小構成検証リポジトリです。実データ・社内固有情報は含めず、ダミーデータのみで動作確認しています。

## 処理概要

1. **到着待機**: `in\input.xlsx` の存在を確認する。
2. **Excel 読み込み**: `Excel の高度な操作` で `Sheet1` をデータ テーブル `tInput` に読み込み、即クローズする。
3. **ループ・揺れ対策**: `tInput` を 1 行ずつ `rCurrent` に格納して処理する。
   - `If` で空行をスキップする。
   - `文字列: 削除`（最初からカット / 末尾からカット）で前後空白を除去する。
   - `文字列: 置換` で全角 `５` を半角 `5` に変換する（最小構成として 1 文字のみ検証）。
4. **Web 入力**: `form.html`（RPA Practice Form）へ `id` ベースの DOMXPath（`//input[@id='...']` / `//button[@id='submit_btn']`）で `REQ-001`〜`REQ-003` を登録する。
5. **ファイル退避**: `日時: 文字列に変換`（`yyyyMMdd_HHmmss`）と `文字列: 代入` で `done\input_YYYYMMDD_HHmmss.xlsx` へコピーし、元の `in\input.xlsx` を削除する。
6. **例外処理・ログ出力**: `エラー ハンドラー` の `試行` / `キャッチ`（`AllErrors`）で囲み、`sErrMsg` と `nErrLine` を取得して `log\run.log` に追記する。

## ディレクトリ構成（Windows 実行側）

ルート: `C:\Users\user\Documents\rpa_practice`

- `in\`: 入力ファイル配置先（`input.xlsx`）
- `done\`: 正常処理済みファイルの退避先（`input_YYYYMMDD_HHmmss.xlsx`）
- `err\`: 異常時退避用ディレクトリ（拡張予定）
- `log\`: 実行ログ出力先（`run.log`）

## 主な変数

| 変数名 | 用途 |
| :--- | :--- |
| `sWorkDir` | 作業ルートディレクトリ |
| `sInputPath` | 入力 Excel ファイルのパス |
| `sDonePath` | 退避先 Excel ファイルのパス |
| `sLogPath` | ログファイル（`log\run.log`）のパス |
| `tInput` | Excel から読み込んだデータ テーブル |
| `rCurrent` | ループ中の現在行レコード |
| `sCompany` / `sQuantity` | クレンジング後の入力文字列 |
| `sErrMsg` / `nErrLine` | キャッチ時に取得するエラー内容・行番号 |

## Automation 360 日本語 UI の実機メモ

- **Trim の訳語**: 英語の `Trim` は `文字列: 削除`（最初からカット / 末尾からカット）に訳されている。
- **ログ追記の方法**: 本環境では `ファイルに記録` パッケージが無く、`テキスト ファイル` は読み取り専用（`テキストを取得` / `変数を読む`）、`ファイル: 作成` は空ファイル作成のみ。ログ追記は `アプリケーション: プログラム/ファイルを開く` で `C:\Windows\System32\cmd.exe` を指定し、`/c echo ... >> "$sLogPath$"` を実行する。
- **キャプチャとローカル HTML**: `レコーダー: キャプチャ` でボタン描画が欠ける場合は一時的に英語 UI へ切り替えて要素を取得する。ローカルの `file:///` を扱う場合は、Chrome 拡張機能の「ファイルの URL へのアクセスを許可する」を有効にする。
- **デフォルト値での変数展開**: 変数のデフォルト値欄に別変数（`$sWorkDir$`）を書いても展開されないため、フルパス指定かアクション内の `文字列: 代入` を使う。
- **数値変数の文字列埋め込み**: `$nErrLine.Number:toString$` を使用する。
- **Catch 内のレコード参照**: 未初期化のレコード変数（`$rCurrent{request_id}$`）を直接参照すると `Key 'request_id' not found in record.` の二次エラーになる。
- **アクション名の確認方針**: ガイドや AI 提案の名称は UI 言語や環境差でずれるため、実画面のパッケージ一覧と右パネル項目を正とする。

