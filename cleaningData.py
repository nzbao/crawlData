import pandas as pd
import re

# Đọc file thô vừa crawl
df = pd.read_csv("rentals_raw.csv")

# 1. Chuẩn hóa giá
def clean_price(x):
    if pd.isna(x): 
        return None
    x = x.lower().replace(".", "").strip()
    if "triệu" in x:
        num = float(re.findall(r"[\d\.]+", x)[0])
        return num * 1_000_000
    if "tỷ" in x:
        num = float(re.findall(r"[\d\.]+", x)[0])
        return num * 1_000_000_000
    return None

df["rent_vnd"] = df["price"].apply(clean_price)

# 2. Chuẩn hóa diện tích
df["area_m2"] = df["area"].str.extract(r"(\d+\.?\d*)").astype(float)

# 3. Chuẩn hóa số phòng ngủ / phòng tắm
df["bedrooms"] = df["bedrooms"].str.extract(r"(\d+)").astype(float)
df["bathrooms"] = df["bathrooms"].str.extract(r"(\d+)").astype(float)

# 4. Chuẩn hóa tên quận
df["district"] = df["district"].str.extract(r"Quận\s*(.+?)\s*-")

# 5. Loại bỏ dòng thiếu dữ liệu quan trọng
df = df.dropna(subset=["rent_vnd", "area_m2", "bedrooms"])

# 6. Feature engineering
df["rent_per_m2"] = df["rent_vnd"] / df["area_m2"]
df["price_per_room"] = df["rent_vnd"] / df["bedrooms"]

# Lưu lại file clean
df.to_csv("rentals_clean.csv", index=False, encoding="utf-8-sig")

print("- Cleaning xong, số mẫu còn:", len(df))
print(df.head())
