import pandas as pd
from faker import Faker

fake = Faker()
Faker.seed(42)

data = []
for i in range(1, 101):
    data.append({
        "編號": i,
        "姓名": fake.name(),
        "性別": fake.passport_gender(),
        "出生日期": fake.date_of_birth(minimum_age=18, maximum_age=65),
        "手機號碼": fake.phone_number(),
        "電子郵件": fake.email(),
        "地址": fake.address().replace("\n", " "),
        "公司名稱": fake.company(),
        "職稱": fake.job(),
        "信用卡號碼": fake.credit_card_number(),
        "註冊日期": fake.date_time_between(start_date="-2y", end_date="now"),
    })

df = pd.DataFrame(data)
output_path = "fake_data_100.xlsx"
df.to_excel(output_path, index=False, engine="openpyxl")

print(f"已成功產生 {len(df)} 筆資料，儲存至 {output_path}")
print(df.head(10).to_string(index=False))
