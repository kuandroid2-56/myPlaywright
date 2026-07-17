import random
import pandas as pd
from faker import Faker

fake = Faker("zh_TW")
Faker.seed(42)
random.seed(42)

# 台灣身分證字號權重與對照表
LETTER_MAP = {
    "A": 10, "B": 11, "C": 12, "D": 13, "E": 14, "F": 15, "G": 16,
    "H": 17, "I": 34, "J": 18, "K": 19, "L": 20, "M": 21, "N": 22,
    "O": 35, "P": 23, "Q": 24, "R": 25, "S": 26, "T": 27, "U": 28,
    "V": 29, "W": 32, "X": 30, "Y": 31, "Z": 33,
}


def generate_tw_id():
    """產生符合台灣身分證字號規則的亂數編號"""
    letter = random.choice(list(LETTER_MAP.keys()))
    value = LETTER_MAP[letter]
    a, b = value // 10, value % 10

    digits = [random.randint(0, 9) for _ in range(8)]

    total = a * 1 + b * 9
    for i, d in enumerate(digits):
        total += d * (8 - i)

    check = (10 - total % 10) % 10
    digits.append(check)

    return letter + "".join(str(d) for d in digits)


def generate_tw_phone():
    """產生台灣手機號碼 09XXXXXXXX"""
    return "09" + "".join([str(random.randint(0, 9)) for _ in range(8)])


# 產生 100 筆資料
data = []
for i in range(1, 101):
    data.append({
        "編號": i,
        "身分證字號": generate_tw_id(),
        "姓名": fake.name(),
        "性別": random.choice(["男", "女"]),
        "出生日期": fake.date_of_birth(minimum_age=18, maximum_age=65),
        "手機號碼": generate_tw_phone(),
        "電子郵件": fake.email(),
        "地址": fake.address().replace("\n", " "),
        "公司名稱": fake.company(),
        "職稱": fake.job(),
        "信用卡號碼": fake.credit_card_number(),
        "註冊日期": fake.date_time_between(start_date="-2y", end_date="now"),
    })

df = pd.DataFrame(data)
output_path = "fake_data_tw_100.xlsx"
df.to_excel(output_path, index=False, engine="openpyxl")

print(f"✅ 已成功產生 {len(df)} 筆台灣格式假資料，儲存至 {output_path}\n")
print(df.head(10).to_string(index=False))
