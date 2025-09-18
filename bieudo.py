import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dữ liệu cuối
df = pd.read_csv("rentals_final.csv")

# Scatter plot: diện tích vs giá thuê
plt.figure(figsize=(7,5))
plt.scatter(df["area_m2"], df["rent_vnd"], alpha=0.6, c="blue")
plt.xlabel("Diện tích (m²)")
plt.ylabel("Giá thuê (VND)")
plt.title("Diện tích vs Giá thuê")
plt.show()

# Boxplot: giá thuê theo quận
plt.figure(figsize=(8,5))
sns.boxplot(x="district_clean", y="rent_vnd", data=df)
plt.xticks(rotation=30)
plt.title("Phân bố giá thuê theo quận")
plt.show()
