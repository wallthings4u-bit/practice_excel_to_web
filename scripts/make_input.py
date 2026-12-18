from pathlib import Path
from openpyxl import Workbook

# 出力先フォルダを作成する
base = Path(__file__).resolve().parent.parent
base.mkdir(parents=True, exist_ok=True)

# ダミー3行（2行目に前後空白と全角数字を混在）を作成する
wb = Workbook()
ws = wb.active
ws.title = "Sheet1"
ws.append(["request_id", "company_name", "item_name", "quantity"])
ws.append(["REQ-001", "架空商事株式会社", "ノートPC", "2"])
ws.append(["REQ-002", " テスト物産株式会社 ", "モニター", "５"])
ws.append(["REQ-003", "サンプル工業株式会社", "ドッキングステーション", "1"])

out_path = base / "input.xlsx"
wb.save(out_path)
print(f"created: {out_path}")
