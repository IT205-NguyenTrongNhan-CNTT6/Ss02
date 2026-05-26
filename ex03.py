# BAI 3: KHOI TAO & PHAN LUONG BENH AN SO
#
# Input: ten benh nhan va tuoi.
# Output: phieu kham neu du lieu hop le, nguoc lai in loi.
# Thuat toan: kiem tra ten/tuoi -> phan luong theo tuoi -> in phieu.

print("=== HỆ THỐNG KHỞI TẠO & PHÂN LUỒNG BỆNH ÁN SỐ ===")

patient_name = input("Nhập họ và tên bệnh nhân: ").strip()
age_text = input("Nhập tuổi bệnh nhân: ").strip()

if patient_name == "":
    print("LỖI: Tên không hợp lệ!")
else:
    age_is_integer = age_text.isdigit() or (
        age_text.startswith("-") and age_text[1:].isdigit()
    )

    if not age_is_integer:
        print("LỖI: Tuổi phải là số nguyên!")
    else:
        patient_age = int(age_text)

        if patient_age < 0 or patient_age > 150:
            print("LỖI: Tuổi nằm ngoài phạm vi con người (0-150)!")
        else:
            if patient_age < 6:
                routing_result = "ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi."
            elif patient_age >= 80:
                routing_result = (
                    "ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, "
                    "chuyển phòng khám Lão khoa."
                )
            else:
                routing_result = (
                    "KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh."
                )

            print("\n=== PHIẾU KHÁM BỆNH ĐIỆN TỬ ===")
            print("Tên bệnh nhân:", patient_name)
            print("Tuổi:", patient_age)
            print("Kết quả phân luồng:", routing_result)
