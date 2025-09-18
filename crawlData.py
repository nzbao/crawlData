import requests
from bs4 import BeautifulSoup
import pandas as pd

BASE_URL = "https://batdongsan.com.vn/nha-dat-cho-thue/p{}"

listings = []

# Crawl nhiều trang (ví dụ: 5 trang)
for page in range(1, 6):
    url = BASE_URL.format(page)
    print("- Crawling:", url)

    # response = requests.get(url)            # Dùng khi crawl thật
    # soup = BeautifulSoup(response.text, "html.parser")

    # DEMO: giả lập data (anh thay bằng loop lấy từ soup)
    demo_data = [
        {
            "title": "Căn hộ Cầu Giấy full nội thất",
            "price": "15 triệu/tháng",
            "area": "75 m²",
            "district": "Quận Cầu Giấy - Hà Nội",
            "address": "123 Trần Duy Hưng",
            "bedrooms": "2 phòng ngủ",
            "bathrooms": "2 WC",
            "link": url + "/1"
        },
        {
            "title": "Nhà phố Hai Bà Trưng rộng rãi",
            "price": "25 triệu/tháng",
            "area": "120 m²",
            "district": "Quận Hai Bà Trưng - Hà Nội",
            "address": "45 Bạch Mai",
            "bedrooms": "3 phòng ngủ",
            "bathrooms": "3 WC",
            "link": url + "/2"
        },
    ]
    listings.extend(demo_data)

# Lưu ra CSV
df = pd.DataFrame(listings)
df.to_csv("rentals_raw.csv", index=False, encoding="utf-8-sig")

print("Đã crawl xong, số mẫu:", len(df))
print(df.head())
