# Nhap diem ren luyen vao template mau cua LCH voi sheet diem danh

## Cach chay
### 1. Tải/Clone dự án về, download sheet điểm danh và đưa vào trong thư mục dự án

Mở PowerShell/Terminal tại thư mục gốc của dự án và chạy lần lượt các lệnh sau:

### 2. Tạo và kích hoạt môi trường ảo

**Windows (PowerShell):**
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Cài đặt và chạy dự án
*(Chạy các lệnh dưới đây sau khi đã kích hoạt `.venv` — dùng chung cho mọi hệ điều hành)*

```bash
# 2.1. Cai dat cac thu vien phu thuoc
python -m pip install -r requirements.txt

# 2.2. Chay toan bo chuong trinh
python chay.py --ten_hd 'nhap_ten_hd' --input 'ten_file_sheet_diem_danh' --hk 1 #hk doi thanh 2 neu la hoc ky 2
```

Ví dụ: 
```bash 
python3 chay.py --ten_hd 'Ôn tập cuối kì I "Giải mã kỳ thi" Buổi 1' --input test_data.xlsx --hk 1
```

## Tuong lai
- Update interface trên web (sử dụng app.py và index.html)
- Cấu trúc lại code cho gọn gàng
