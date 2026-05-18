import random

name = input("Nhập tên bệnh nhân: ")
gender = input("Nhập giới tính: ")
birth_year_raw = input("Nhập năm sinh: ")
phone = input("Nhập số điện thoại: ")
email = input("Nhập email: ")
symptoms = input("Nhập triệu chứng ban đầu: ")
fee_raw = input("Nhập chi phí khám: ")

birth_year = int(birth_year_raw)
fee = float(fee_raw)

random_number = random.randint(100, 999)
patient_id = f"BN{birth_year}{random_number}"

print("\n--- THẺ BỆNH NHÂN ---")
print(f"Mã BN       : {patient_id}")
print()
print(f"Tên         : {name} ({type(name).__name__})")
print(f"Giới tính   : {gender} ({type(gender).__name__})")
print(f"Năm sinh    : {birth_year} ({type(birth_year).__name__})")
print(f"Điện thoại  : {phone} ({type(phone).__name__})")
print(f"Email       : {email} ({type(email).__name__})")
print(f"Triệu chứng : {symptoms} ({type(symptoms).__name__})")
print(f"Chi phí     : {fee} VND ({type(fee).__name__})")