import openpyxl
from typing import Literal
from copy import copy
from openpyxl.utils.dataframe import dataframe_to_rows


def dien_thong_tin_co_ban(ws: openpyxl.worksheet, ten_hoat_dong: str, dang_tgia: Literal["btc", "tg"], 
                         chuong_trinh: Literal["dt", "da"], hoc_ki: int,
                         muc_tgia="2.5", muc_btc="5.8", diem_ren_luyen=5):
    ws.cell(row=3,column=7).value = f"LCH TTH - {ten_hoat_dong} - {dang_tgia.upper()} - {chuong_trinh.replace("d", "đ").upper()}"
    ws.cell(row=3,column=10).value = diem_ren_luyen
    ws.cell(row=3, column=3).value = hoc_ki
    muc_cell = ws.cell(row=3, column=4)
    muc_val = muc_tgia if dang_tgia == "tg" else muc_btc
    muc_cell.value = str(muc_val).strip().replace(",", ".")
    muc_cell.number_format = "@"

def dump_copy(ws, num_rows=20, start_row=3):
    max_col = ws.max_column

    for r_idx in range(1,num_rows):
        target_row = start_row + r_idx
    
        # 1. Copy row height and cell value from start_row (row 3)
        ws.row_dimensions[target_row].height = ws.row_dimensions[start_row].height
        for col in range(1, max_col + 1):
            src_cell = ws.cell(row=start_row, column=col)
            dst_cell = ws.cell(row=target_row, column=col)
            if src_cell.has_style:
                dst_cell.font = copy(src_cell.font)
                dst_cell.fill = copy(src_cell.fill)
                dst_cell.border = copy(src_cell.border)
                dst_cell.alignment = copy(src_cell.alignment)
                dst_cell.number_format = src_cell.number_format
            if col != 1:
                dst_cell.value = src_cell.value
        # 2. Set Column A (ID) to 1, 2, 3, ...
        ws.cell(row=target_row, column=1).value = r_idx + 1

def paste_df(ws, df, start_row=3, start_col=5):
    dump_copy(ws, len(df))
    for r_idx, row in enumerate(dataframe_to_rows(df, index=False, header=False)):
        for c_idx, value in enumerate(row):
            ws.cell(row=start_row + r_idx, column=start_col + c_idx, value=value)



def paste_df_with_format(ws, df, start_row=3, start_col=5):
    max_col = ws.max_column  # Or set a fixed number if you have empty trailing columns

    for r_idx, row in enumerate(dataframe_to_rows(df, index=False, header=False)):
        target_row = start_row + r_idx

        # 1. Copy row height and cell formatting from start_row (row 3)
        if target_row != start_row:
            ws.row_dimensions[target_row].height = ws.row_dimensions[start_row].height
            for col in range(1, max_col + 1):
                src_cell = ws.cell(row=start_row, column=col)
                dst_cell = ws.cell(row=target_row, column=col)
                if src_cell.has_style:
                    dst_cell.font = copy(src_cell.font)
                    dst_cell.fill = copy(src_cell.fill)
                    dst_cell.border = copy(src_cell.border)
                    dst_cell.alignment = copy(src_cell.alignment)
                    dst_cell.number_format = src_cell.number_format
        # 2. Set Column A (ID) to 1, 2, 3, ...
        ws.cell(row=target_row, column=1).value = r_idx + 1
        list_col_to_copy = [2,3,4,7,10]
        for col in list_col_to_copy:
            ws.cell(row=target_row, column=col).value = ws.cell(row=start_row, column=col).value
        # 3. Paste DataFrame values starting at start_col
        for c_idx, value in enumerate(row):
            ws.cell(row=target_row, column=start_col + c_idx).value = value
