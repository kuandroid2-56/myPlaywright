from faker import Faker

fake = Faker()

print("=" * 50)
print("  Faker 範例展示")
print("=" * 50)

# 基本資訊
print("\n【基本資訊】")
print(f"  姓名:     {fake.name()}")
print(f"  性別:     {fake.first_name_male()} / {fake.first_name_female()}")
print(f"  年齡:     {fake.pyint(min_value=18, max_value=80)}")
print(f"  手機號碼: {fake.phone_number()}")
print(f"  電子信箱: {fake.email()}")
print(f"  地址:     {fake.address()}")

# 公司資訊
print("\n【公司資訊】")
print(f"  公司名稱: {fake.company()}")
print(f"  職稱:     {fake.job()}")
print(f"  公司Email: {fake.company_email()}")

# 網路資訊
print("\n【網路資訊】")
print(f"  使用者名稱: {fake.user_name()}")
print(f"  密碼:       {fake.password(length=12)}")
print(f"  網址:       {fake.url()}")
print(f"  IPv4:       {fake.ipv4()}")
print(f"  IPv6:       {fake.ipv6()}")

# 地理資訊
print("\n【地理資訊】")
print(f"  城市:     {fake.city()}")
print(f"  縣市:     {fake.state()}")
print(f"  郵遞區號: {fake.zipcode()}")
print(f"  緯度:     {fake.latitude()}")
print(f"  經度:     {fake.longitude()}")

# 時間日期
print("\n【時間日期】")
print(f"  日期:     {fake.date(pattern='%Y-%m-%d')}")
print(f"  時間:     {fake.time(pattern='%H:%M:%S')}")
print(f"  日期時間: {fake.date_time()}")
print(f"  年份:     {fake.year()}")

# 文字
print("\n【文字產生】")
print(f"  句子:     {fake.sentence()}")
print(f"  段落:     {fake.paragraph(nb_sentences=3)}")

# 信用卡
print("\n【信用卡資訊】")
print(f"  卡號:     {fake.credit_card_number()}")
print(f"  有效期限: {fake.credit_card_expire()}")
print(f"  安全碼:   {fake.credit_card_security_code()}")

# 產生多筆假資料
print("\n【批次產生 5 筆假資料】")
print("-" * 50)
for i in range(5):
    print(f"  {i+1}. {fake.name()} | {fake.email()} | {fake.phone_number()}")
print("-" * 50)

# 多語言支援 (繁體中文)
print("\n【繁體中文】")
fake_zh = Faker("zh_TW")
print(f"  姓名: {fake_zh.name()}")
print(f"  地址: {fake_zh.address()}")
print(f"  電話: {fake_zh.phone_number()}")
print(f"  公司: {fake_zh.company()}")
