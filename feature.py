import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Đọc file đã clean
df = pd.read_csv("rentals_clean.csv")

# 1. Làm sạch district (chuẩn hóa thành "Quận X - Hà Nội")
df["district_clean"] = df["district"].apply(lambda x: f"Quận {x.strip()} - Hà Nội" if pd.notna(x) else x)

# 2. Thêm feature: giá thuê / số phòng ngủ
df["price_per_room"] = df["rent_vnd"] / df["bedrooms"]

# 3. Scatter plot: diện tích vs giá thuê
plt.figure(figsize=(7,5))
plt.scatter(df["area_m2"], df["rent_vnd"], alpha=0.6)
plt.xlabel("Diện tích (m²)")
plt.ylabel("Giá thuê (VND)")
plt.title("Diện tích vs Giá thuê")
plt.show()

# 4. Boxplot: giá thuê theo quận
plt.figure(figsize=(8,5))
sns.boxplot(x="district_clean", y="rent_vnd", data=df)
plt.xticks(rotation=45)
plt.title("Phân bố giá thuê theo quận")
plt.show()

# 5. Lưu lại file mới
df.to_csv("rentals_final.csv", index=False, encoding="utf-8-sig")

print(" Hoàn thành! Dataset cuối có", len(df), "dòng")
print(df.head())
