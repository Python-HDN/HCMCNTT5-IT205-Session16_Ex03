patients = [
    ["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
    ["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
]

def validate_gender(gender_input):
    cleaned_gender = gender_input.strip().lower()
    return cleaned_gender in ["nam", "nu"]

def find_patient_index(patient_list, patient_id):
    target_id = patient_id.strip().upper()
    for index, patient in enumerate(patient_list):
        if patient[0].strip().upper() == target_id:
            return index
    return -1

def clean_title_case(name_input):
    words = name_input.strip().split()
    cleaned_name = " ".join(words).title()
    return cleaned_name

def display_patients(patient_list):
    print("\n----- DANH SÁCH BỆNH NHÂN ĐANG ĐIỀU TRỊ -----")
    if not patient_list:
        print("Hiện không có bệnh nhân nào đang điều trị.")
        return

    for index, patient in enumerate(patient_list, start=1):
        print(f"{index}. Mã: {patient[0]:<5} | Tên: {patient[1]:<15} | Giới tính: {patient[2]:<4} | Bệnh: {patient[3]}")

def add_patient(patient_list):
    print("\n----- TIẾP NHẬN BỆNH NHÂN MỚI -----")
    
    raw_id = input("Nhập mã bệnh nhân: ")
    if not raw_id.strip():
        print("Mã bệnh nhân không được để trống!")
        return
    
    if find_patient_index(patient_list, raw_id) != -1:
        print("Mã bệnh nhân đã tồn tại trong hệ thống, vui lòng kiểm tra lại!")
        return

    raw_name = input("Nhập tên bệnh nhân: ")
    if not raw_name.strip():
        print("Tên bệnh nhân không được để trống!")
        return

    raw_gender = input("Nhập giới tính Nam/Nu: ")
    while not validate_gender(raw_gender):
        print("\nGiới tính không hợp lệ, vui lòng nhập lại!")
        raw_gender = input("Nhập giới tính Nam/Nu: ")

    raw_diagnosis = input("Nhập chẩn đoán bệnh: ")
    if not raw_diagnosis.strip():
        print("Chẩn đoán bệnh không được để trống!")
        return

    final_id = raw_id.strip().upper()
    final_name = clean_title_case(raw_name)
    final_gender = raw_gender.strip().lower().capitalize()
    final_diagnosis = raw_diagnosis.strip().capitalize()

    new_patient = [final_id, final_name, final_gender, final_diagnosis]
    patient_list.append(new_patient)
    print("\nTiếp nhận bệnh nhân thành công!")

def update_diagnosis(patient_list):
    print("\n----- CẬP NHẬT CHẨN ĐOÁN BỆNH -----")
    raw_id = input("Nhập mã bệnh nhân cần cập nhật: ")
    
    if not raw_id.strip():
        print("Mã bệnh nhân không được để trống!")
        return

    index = find_patient_index(patient_list, raw_id)
    if index == -1:
        print(f"Không tìm thấy hồ sơ mang mã {raw_id.strip().upper()}!")
        return

    patient = patient_list[index]
    print(f"Tìm thấy bệnh nhân: {patient[1]}")
    print(f"Chẩn đoán hiện tại: {patient[3]}")
    
    raw_diagnosis = input("Nhập chẩn đoán mới: ")
    if not raw_diagnosis.strip():
        print("Chẩn đoán bệnh không được để trống!")
        return

    patient_list[index][3] = raw_diagnosis.strip().capitalize()
    print("Cập nhật chẩn đoán bệnh thành công!")

def search_by_disease(patient_list):
    print("\n----- TÌM KIẾM BỆNH NHÂN THEO TÊN BỆNH -----")
    keyword = input("Nhập từ khóa tên bệnh: ")
    
    if not keyword.strip():
        print("Từ khóa tìm kiếm không được để trống!")
        return

    keyword_lower = keyword.strip().lower()
    count = 0
    results = []

    for patient in patient_list:
        if keyword_lower in patient[3].lower():
            results.append(patient)

    if results:
        print("Kết quả tìm kiếm:")
        for idx, patient in enumerate(results, start=1):
            print(f"{idx}. Mã: {patient[0]:<5} | Tên: {patient[1]:<15} | Giới tính: {patient[2]:<4} | Bệnh: {patient[3]}")
            count += 1
    else:
        print("Không tìm thấy bệnh nhân nào phù hợp.")

    print(f"\nCó tổng cộng {count} bệnh nhân mắc bệnh liên quan đến '{keyword}'.")

def main():
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ BỆNH NHÂN RIKKEI =====")
        print("1. Hiển thị danh sách bệnh nhân")
        print("2. Tiếp nhận bệnh nhân mới")
        print("3. Cập nhật chẩn đoán bệnh theo mã BN")
        print("4. Tìm kiếm và thống kê theo tên bệnh")
        print("5. Thoát chương trình")
        print("===========================================")
        
        choice = input("Nhập lựa chọn của bạn: ").strip()

        if choice == "1":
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
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")

if __name__ == "__main__":
    main()