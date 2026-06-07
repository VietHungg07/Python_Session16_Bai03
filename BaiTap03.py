patients = [
    ["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
    ["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
]

def validate_gender(gender_input):
    gender = gender_input.strip().lower()
    if gender in ["nam", "nu"]:
        return True
    return False

def find_patient_index(patient_list, patient_id):

    patient_id = patient_id.strip().upper()
    for index, patient in enumerate(patient_list):
        if patient[0] == patient_id:
            return index
    return -1

def display_patients(patient_list):
    if len(patient_list) == 0:
        print("Hiện không có bệnh nhân nào đang điều trị.")
        return
    print("----- DANH SÁCH BỆNH NHÂN ĐANG ĐIỀU TRỊ -----")
    for i, patient in enumerate(patient_list, start=1):
        print(
            f"{i}. Mã: {patient[0]} | "
            f"Tên: {patient[1]} | "
            f"Giới tính: {patient[2]} | "
            f"Bệnh: {patient[3]}"
        )

def add_patient(patient_list):
    print("----- TIẾP NHẬN BỆNH NHÂN MỚI -----")
    patient_id = input("Nhập mã bệnh nhân: ").strip().upper()
    if patient_id == "":
        print("Mã bệnh nhân không được để trống!")
        return
    if find_patient_index(patient_list, patient_id) != -1:
        print("Mã bệnh nhân đã tồn tại trong hệ thống, vui lòng kiểm tra lại!")
        return
    patient_name = input("Nhập tên bệnh nhân: ").strip().title()
    if patient_name == "":
        print("Tên bệnh nhân không được để trống!")
        return
    while True:
        gender = input("Nhập giới tính Nam/Nu: ")
        if validate_gender(gender):
            gender = gender.strip().lower().capitalize()
            break
        print("Giới tính không hợp lệ, vui lòng nhập lại!")
    diagnosis = input("Nhập chẩn đoán bệnh: ").strip().capitalize()
    new_patient = [
        patient_id,
        patient_name,
        gender,
        diagnosis
    ]
    patient_list.append(new_patient)
    print("Tiếp nhận bệnh nhân thành công!")
def update_diagnosis(patient_list):
    print("----- CẬP NHẬT CHẨN ĐOÁN BỆNH -----")
    patient_id = input("Nhập mã bệnh nhân cần cập nhật: ").strip().upper()
    if patient_id == "":
        print("Mã bệnh nhân không được để trống!")
        return
    index = find_patient_index(patient_list, patient_id)
    if index == -1:
        print(f"Không tìm thấy hồ sơ mang mã {patient_id}!")
        return
    print(
        f"Tìm thấy bệnh nhân: "
        f"{patient_list[index][1]}"
    )
    print(
        f"Chẩn đoán hiện tại: "
        f"{patient_list[index][3]}"
    )
    diagnosis = input("Nhập chẩn đoán mới: ").strip().capitalize()
    if diagnosis == "":
        print("Chẩn đoán bệnh không được để trống!")
        return
    patient_list[index][3] = diagnosis
    print("Cập nhật chẩn đoán bệnh thành công!")

def search_by_disease(patient_list):
    print("----- TÌM KIẾM BỆNH NHÂN THEO TÊN BỆNH -----")
    keyword = input("Nhập từ khóa tên bệnh: ").strip()
    if keyword == "":
        print("Từ khóa tìm kiếm không được để trống!")
        return
    count = 0
    print("Kết quả tìm kiếm:")
    for patient in patient_list:
        if keyword.lower() in patient[3].lower():
            count += 1
            print(
                f"{count}. Mã: {patient[0]} | "
                f"Tên: {patient[1]} | "
                f"Giới tính: {patient[2]} | "
                f"Bệnh: {patient[3]}"
            )
    if count == 0:
        print("Không tìm thấy bệnh nhân nào phù hợp.")
    print(
        f"Có tổng cộng {count} bệnh nhân "
        f"mắc bệnh liên quan đến '{keyword}'."
    )
while True:
    print("===== HỆ THỐNG QUẢN LÝ BỆNH NHÂN RIKKEI =====")
    print("1. Hiển thị danh sách bệnh nhân")
    print("2. Tiếp nhận bệnh nhân mới")
    print("3. Cập nhật chẩn đoán bệnh theo mã BN")
    print("4. Tìm kiếm và thống kê theo tên bệnh")
    print("5. Thoát chương trình")
    print("===========================================")

    choice = input("Nhập lựa chọn của bạn: ").strip()
    if choice != "1" and choice != "2" and choice != "3" and choice != "4" and choice != "5":
        print("Lựa chọn không hợp lệ ! Vui lòng chọn lại.")

    elif choice == "1":
        display_patients(patients)

    elif choice == "2":
        add_patient(patients)

    elif choice == "3":
        update_diagnosis(patients)

    elif choice == "4":
        search_by_disease(patients)

    elif choice == "5":
        print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
        break