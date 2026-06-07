from datetime import datetime

patient_records = [
    "BN001-Nguyen Van A-1985-Viem Phoi",
    "BN002-Tran Thi B-1990-Sot Xuat Huyet",
    "BN003-Le Van C-2015-Viem Phe Quan"
]


def find_patient_index(records, patient_id):
    patient_id = patient_id.strip().upper()

    for i in range(len(records)):
        if records[i].startswith(patient_id + "-"):
            return i

    return -1


def display_records(records):
    if len(records) == 0:
        print("Hệ thống hiện chưa có hồ sơ nào.")
        return

    print("\n--- DANH SÁCH BỆNH NHÂN ---")

    for i, record in enumerate(records, 1):
        ma, ten, ns, benh = record.split("-")
        print(f"{i}. [{ma}] {ten} | Năm sinh: {ns} | Chẩn đoán: {benh}")


def add_patient(records):
    print("\n--- THÊM HỒ SƠ BỆNH NHÂN MỚI ---")

    ma = input("Nhập mã bệnh nhân: ").strip().upper()

    if find_patient_index(records, ma) != -1:
        print("Mã bệnh nhân đã tồn tại!")
        return

    ten = input("Nhập tên bệnh nhân: ")
    ten = ten.replace("-", " ").strip().title()

    while True:
        ns = input("Nhập năm sinh: ")

        if ns.isdigit():
            ns = int(ns)

            if 1900 <= ns <= datetime.now().year:
                break

        print("Năm sinh không hợp lệ, vui lòng nhập lại!")

    benh = input("Nhập chẩn đoán: ")
    benh = benh.replace("-", " ").strip().capitalize()

    record = "-".join([ma, ten, str(ns), benh])

    records.append(record)

    print("Thêm hồ sơ bệnh nhân thành công!")
    print(record)


def update_diagnosis(records):
    print("\n--- CẬP NHẬT CHẨN ĐOÁN ---")

    ma = input("Nhập mã bệnh nhân: ").strip().upper()

    index = find_patient_index(records, ma)

    if index == -1:
        print(f"Không tìm thấy bệnh nhân mang mã {ma}!")
        return

    data = records[index].split("-")

    print("Tìm thấy bệnh nhân:", data[1])
    print("Chẩn đoán hiện tại:", data[3])

    benh_moi = input("Nhập chẩn đoán mới: ")
    benh_moi = benh_moi.replace("-", " ").strip().capitalize()

    data[3] = benh_moi

    records[index] = "-".join(data)

    print("Cập nhật chẩn đoán thành công!")


def generate_age_report(records):
    year = datetime.now().year

    tre_em = 0
    truong_thanh = 0
    cao_tuoi = 0

    for record in records:
        age = year - int(record.split("-")[2])

        if age < 16:
            tre_em += 1
        elif age <= 60:
            truong_thanh += 1
        else:
            cao_tuoi += 1

    print("\n--- BÁO CÁO PHÂN LOẠI THEO ĐỘ TUỔI ---")
    print("Trẻ em:", tre_em, "bệnh nhân")
    print("Trưởng thành:", truong_thanh, "bệnh nhân")
    print("Người cao tuổi:", cao_tuoi, "bệnh nhân")


while True:
    print("""
                ===== HỆ THỐNG QUẢN LÝ BỆNH ÁN =====
                1. Xem danh sách hồ sơ
                2. Thêm hồ sơ mới
                3. Cập nhật chẩn đoán
                4. Báo cáo độ tuổi
                5. Thoát
""")

    choice = input("Chọn chức năng (1-5): ")

    if choice == "1":
        display_records(patient_records)

    elif choice == "2":
        add_patient(patient_records)

    elif choice == "3":
        update_diagnosis(patient_records)

    elif choice == "4":
        generate_age_report(patient_records)

    elif choice == "5":
        print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
        break

    else:
        print("Lựa chọn không hợp lệ!")