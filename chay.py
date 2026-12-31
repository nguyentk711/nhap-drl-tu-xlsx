import pandas as pd
import openpyxl
import unicodedata
import argparse
from openpyxl.utils.dataframe import dataframe_to_rows
import re

from lam_sach import lam_sach_raw_drl_data
from dien_thong_tin_drl import dien_thong_tin_co_ban, dump_copy, paste_df

COT_CAN_THIET = ["mssv", "ho_ten"]
OUTPUT_MAPPING = {"Danh sách đại trà": ["tg", "dt"], "Danh sách đề án": ["tg", "da"], 
"Danh sách ban tổ chức - Đại trà": ["btc", "dt"], "Danh sách ban tổ chức - Đề án": ["btc", "da"]}

def load_data(input_dir, sample_dir):
    raw_drl_data = pd.read_excel(input_dir, sheet_name="ĐIỂM DANH")
    sample_output_wb = openpyxl.load_workbook(sample_dir)
    return raw_drl_data, sample_output_wb

def lam_sach_data(df):
    return lam_sach_raw_drl_data(df)

def loc_df_drl_theo_chuong_trinh(df):
    ds_dai_tra = df[df["chuong_trinh"] == "dai_tra"][["mssv", "ho ten"]]
    ds_de_an = df[df["chuong_trinh"] == "de_an"][["mssv", "ho ten"]]
    return ds_dai_tra, ds_de_an

def xuat_file_output(wb, df, ten_hoat_dong, hoc_ki, muc_tgia, muc_btc, diem_ren_luyen):
    wb["Sheet1"].cell(row=1,column=2).value = ten_hoat_dong
    sheet1_muc = wb["Sheet1"].cell(row=4,column=2)
    sheet1_muc.value = str(muc_tgia).strip().replace(",", ".")
    sheet1_muc.number_format = "@"
    for sheet, danh_muc in OUTPUT_MAPPING.items():
        dien_thong_tin_co_ban(wb[sheet], ten_hoat_dong, dang_tgia = danh_muc[0], chuong_trinh=danh_muc[1], hoc_ki=hoc_ki
                              ,muc_tgia=muc_tgia, muc_btc=muc_btc, diem_ren_luyen=diem_ren_luyen)
        dump_copy(wb[sheet])
    ds_dai_tra, ds_de_an = loc_df_drl_theo_chuong_trinh(df)
    paste_df(wb["Danh sách đại trà"], ds_dai_tra)
    paste_df(wb["Danh sách đề án"], ds_de_an)


def main():
    parser = argparse.ArgumentParser(description="Điền thông tin ĐRL từ file Excel.")

    # Required arguments
    parser.add_argument(
        "--ten_hd",
        type=str,
        required=True,
        help="Tên hoạt động (VD: 'Hội thao khoa')"
    )
    parser.add_argument(
        "--input",
        type=str,
        required=True,
        help="Đường dẫn file Excel đầu vào"
    )
    parser.add_argument(
        "--hk",
        type=str,
        required=True,
        help="Học kỳ của hoạt động"
    )

    # Optional argument with a default value
    parser.add_argument(
        "--output",
        type=str,
        default="output.xlsx",
        help="Đường dẫn file Excel đầu ra (mặc định: output.xlsx)"
    )

    parser.add_argument(
        "--template",
        type=str,
        default="mau_output.xlsx",
        help="Đường dẫn file Excel mẫu (mặc định: mau_output.xlsx)"
    )

    parser.add_argument(
        "--muc_tg",
        type=str,
        default="2.5",
        help="Mục ĐRL của người TG"
    )

    parser.add_argument(
        "--muc_btc",
        type=str,
        default="5.8",
        help="Mục ĐRL của BTC"
    )

    parser.add_argument(
        "--drl",
        type=int,
        default=5,
        help="Số điểm rèn luyện của hoạt động"
    )

    args = parser.parse_args()

    # Access the values via args.<argument_name>
    raw_drl_data, sample_output_wb = load_data(args.input, args.template)
    cleaned_data = lam_sach_data(raw_drl_data)
    xuat_file_output(sample_output_wb, cleaned_data, args.ten_hd, args.hk, args.muc_tg, args.muc_btc, args.drl)

    sample_output_wb.save(args.output)

if __name__ == "__main__":
    main()