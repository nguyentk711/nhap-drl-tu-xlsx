import pandas as pd
import unicodedata
import re

COT_CAN_THIET = ["mssv", "ho ten"]

def lam_sach_chu_tieng_viet(text: str) -> str:
    if not isinstance(text, str):
        return text
    # Handle 'đ' and 'Đ' explicitly first
    text = text.replace("đ", "d").replace("Đ", "D")
    # Decompose accented characters into base char + combining marks, then strip marks
    nfkd = unicodedata.normalize("NFKD", text)
    return "".join(c for c in nfkd if not unicodedata.combining(c))

def chuan_hoa_chu(text) -> str:
    if pd.isna(text):
        return ""
    text = lam_sach_chu_tieng_viet(str(text))
    s = text.lower().strip().split()
    return " ".join(s)

def chuan_hoa_ten(ten) -> str:
    if pd.isna(ten):
        return ""
    ten_chuan = str(ten).strip().split()
    return " ".join(ten_chuan).title()

def them_cot_chuong_trinh(df: pd.DataFrame) -> pd.DataFrame:
    new_df = df.copy()
    new_df["chuong_trinh"] = ["dai_tra" if re.match(r'.{4}0.{3}', str(id)) else "de_an" for id in df["mssv"]]
    return new_df

def lam_sach_raw_drl_data(df: pd.DataFrame) -> pd.DataFrame:
    cleaned_df = df.copy()
    cleaned_df.columns = pd.Series(df.columns).apply(chuan_hoa_chu)
    cot_thieu = [
        cot for cot in COT_CAN_THIET if cot not in cleaned_df.columns
    ]

    if cot_thieu:
        return 0
    cleaned_df = cleaned_df.dropna(subset=COT_CAN_THIET)
    cleaned_df["mssv"] = (
        cleaned_df["mssv"]
        .astype(str)
        .str.strip()
        .str.replace(r"\.0$", "", regex=True)
    )
    cleaned_df["ho ten"] = cleaned_df["ho ten"].apply(chuan_hoa_ten)
    cleaned_df = cleaned_df[
        (cleaned_df["mssv"] != "") & (cleaned_df["ho ten"] != "")
    ]
    cleaned_df = cleaned_df.drop_duplicates(subset="mssv")
    cleaned_df = them_cot_chuong_trinh(cleaned_df)
    return cleaned_df
