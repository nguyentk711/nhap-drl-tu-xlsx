import io
import re
from pathlib import Path

import openpyxl
import pandas as pd
from flask import Flask, render_template, request, send_file

from chay import lam_sach_data, xuat_file_output

BASE_DIR = Path(__file__).resolve().parent
DEFAULT_TEMPLATE = BASE_DIR / "mau_output.xlsx"

app = Flask(__name__)


def safe_filename(name: str) -> str:
    cleaned = re.sub(r'[\\/:*?"<>|]+', "_", name).strip()
    return cleaned or "output"


@app.route("/", methods=["GET", "POST"])
def index():
    error = None
    if request.method == "POST":
        try:
            uploaded_file = request.files.get("input_file")
            if not uploaded_file or not uploaded_file.filename:
                raise ValueError("Vui lòng chọn file Excel điểm danh.")

            sheet_name = request.form.get("sheet_name", "ĐIỂM DANH").strip()
            ten_hd = request.form["ten_hd"].strip()
            hk = int(request.form["hk"])
            muc_tg = request.form.get("muc_tg", "2.5").strip().replace(",", ".")
            muc_btc = request.form.get("muc_btc", "5.8").strip().replace(",", ".")
            drl = int(request.form.get("drl", 5))

            raw_df = pd.read_excel(uploaded_file, sheet_name=sheet_name)
            cleaned_df = lam_sach_data(raw_df)
            if isinstance(cleaned_df, int):
                raise ValueError("File đầu vào thiếu cột bắt buộc (MSSV, Họ tên).")

            template_file = request.files.get("template_file")
            if template_file and template_file.filename:
                wb = openpyxl.load_workbook(template_file)
            else:
                wb = openpyxl.load_workbook(DEFAULT_TEMPLATE)

            xuat_file_output(wb, cleaned_df, ten_hd, hk, muc_tg, muc_btc, drl)

            buf = io.BytesIO()
            wb.save(buf)
            buf.seek(0)

            return send_file(
                buf,
                as_attachment=True,
                download_name=f"DRL_{safe_filename(ten_hd)}.xlsx",
                mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            )
        except Exception as e:
            error = str(e)

    return render_template("index.html", error=error)


if __name__ == "__main__":
    app.run(debug=True)
