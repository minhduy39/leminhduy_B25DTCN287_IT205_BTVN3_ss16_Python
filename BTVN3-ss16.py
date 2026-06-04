"""
PHẦN 1: PHÂN TÍCH VÀ THIẾT KẾ GIẢI PHÁP 

1. Phân tích Input/Output của các hàm:
   - display_patients(patient_list):
     * Input: patient_list (List of Lists) - Danh sách tổng chứa thông tin các bệnh nhân.
     * Output: None. Hàm chỉ hiển thị thông tin trực tiếp ra màn hình Terminal.
   - add_patient(patient_list):
     * Input: patient_list (List of Lists) - Danh sách gốc để cập nhật dữ liệu.
     * Output: None. Hàm tương tác qua Terminal, chuẩn hóa dữ liệu và dùng .append() để thêm phần tử.
   - update_diagnosis(patient_list):
     * Input: patient_list (List of Lists).
     * Output: None. Sửa đổi trực tiếp giá trị chẩn đoán của bệnh nhân tại index 3.
   - search_by_disease(patient_list):
     * Input: patient_list (List of Lists).
     * Output: None. Lọc dữ liệu không phân biệt hoa thường và in thống kê số lượng.
   - validate_gender(gender_input): [Helper Function]
     * Input: gender_input (String) - Chuỗi giới tính do người dùng nhập.
     * Output: Boolean (True nếu chuỗi sau làm sạch là "nam" hoặc "nu", ngược lại trả về False).
   - find_patient_index(patient_list, patient_id): [Helper Function]
     * Input: patient_list (List) và patient_id (String) - Mã bệnh nhân cần tìm.
     * Output: Integer (Trả về vị trí index từ 0 nếu tìm thấy, ngược lại trả về -1).

2. Cơ chế tương tác dữ liệu và Truyền tham số:
   - Tương tác dữ liệu: Hệ thống tổ chức theo cấu trúc Matrix/List 2 chiều (List of Lists). 
     Mảng lớn đóng vai trò là Cơ sở dữ liệu động. Các phần tử bên trong (Mã, Tên, Giới tính, Bệnh) 
     được lưu trữ dưới dạng String để tối ưu việc áp dụng các hàm xử lý chuỗi: .strip(), .upper(), 
     .title(), .capitalize().
   - Bản chất truyền tham số: Trong Python, List là một đối tượng Mutable (có thể thay đổi). 
     Khi truyền 'patient_list' vào các hàm nghiệp vụ, Python sử dụng cơ chế TRUYỀN THAM CHIẾU 
     (Pass by reference / Pass by assignment). Hàm sẽ thao tác trực tiếp trên cùng một ô nhớ 
     của danh sách gốc ở chương trình chính. Do đó, mọi thay đổi như .append() hoặc ghi đè phần tử 
     đều tác động trực tiếp đến dữ liệu gốc mà không cần sử dụng lệnh return để gán lại.
"""

def validate_gender(gender_input):
    clean_gender = gender_input.strip().lower()
    return clean_gender in ["nam", "nu"]

def find_patient_index(patient_list, patient_id):
    clean_id = patient_id.strip().upper()
    for index, patient in enumerate(patient_list):
        if patient[0] == clean_id:
            return index
    return -1

def display_patients(patient_list):
    print("\n----- DANH SÁCH BỆNH NHÂN ĐANG ĐIỀU TRỊ -----")
    if not patient_list:
        print("Hiện không có bệnh nhân nào đang điều trị.")
        return
        
    for idx, patient in enumerate(patient_list, start=1):
        print(f"{idx}. Mã: {patient[0]} | Tên: {patient[1]:<15} | Giới tính: {patient[2]:<4} | Bệnh: {patient[3]}")

def add_patient(patient_list):
    print("\n----- TIẾP NHẬN BỆNH NHÂN MỚI -----")
    
    patient_id = input("Nhập mã bệnh nhân: ").strip().upper()
    if not patient_id:
        print("Mã bệnh nhân không được để trống!")
        return
        
    if find_patient_index(patient_list, patient_id) != -1:
        print("Mã bệnh nhân đã tồn tại trong hệ thống, vui lòng kiểm tra lại!")
        return

    patient_name = input("Nhập tên bệnh nhân: ").strip()
    if not patient_name:
        print("Tên bệnh nhân không được để trống!")
        return
    patient_name = " ".join(patient_name.split()).title()

    gender_input = input("Nhập giới tính Nam/Nu: ")
    while not validate_gender(gender_input):
        print("\nGiới tính không hợp lệ, vui lòng nhập lại!")
        gender_input = input("Nhập giới tính Nam/Nu: ")
    gender = gender_input.strip().capitalize()

    diagnosis = input("Nhập chẩn đoán bệnh: ").strip()
    if not diagnosis:
        print("Chẩn đoán bệnh không được để trống!")
        return
    diagnosis = diagnosis.capitalize()

    new_patient = [patient_id, patient_name, gender, diagnosis]
    patient_list.append(new_patient)
    print("\nTiếp nhận bệnh nhân thành công!")

def update_diagnosis(patient_list):
    print("\n----- CẬP NHẬT CHẨN ĐOÁN BỆNH -----")
    patient_id = input("Nhập mã bệnh nhân cần cập nhật: ").strip()
    
    if not patient_id:
        print("Mã bệnh nhân không được để trống!")
        return
        
    index = find_patient_index(patient_list, patient_id)
    if index == -1:
        print(f"Không tìm thấy hồ sơ mang mã {patient_id.upper()}!")
        return
        
    target_patient = patient_list[index]
    print(f"Tìm thấy bệnh nhân: {target_patient[1]}")
    print(f"Chẩn đoán hiện tại: {target_patient[3]}")
    
    new_diagnosis = input("Nhập chẩn đoán mới: ").strip()
    if not new_diagnosis:
        print("Chẩn đoán bệnh không được để trống!")
        return
        
    target_patient[3] = new_diagnosis.capitalize()
    print("Cập nhật chẩn đoán bệnh thành công!")

def search_by_disease(patient_list):
    print("\n----- TÌM KIẾM BỆNH NHÂN THEO TÊN BỆNH -----")
    keyword = input("Nhập từ khóa tên bệnh: ").strip()
    
    if not keyword:
        print("Từ khóa tìm kiếm không được để trống!")
        return
    keyword_lower = keyword.lower()
    found_count = 0
    print("Kết quả tìm kiếm:")
    for patient in patient_list:
        if keyword_lower in patient[3].lower():
            found_count += 1
            print(f"{found_count}. Mã: {patient[0]} | Tên: {patient[1]:<15} | Giới tính: {patient[2]:<4} | Bệnh: {patient[3]}")
    if found_count == 0:
        print("Không tìm thấy bệnh nhân nào phù hợp.")
    print(f"\nCó tổng cộng {found_count} bệnh nhân mắc bệnh liên quan đến '{keyword}'.")

def main():
    patients = [
        ["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
        ["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
    ]
    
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
            print("\nCảm ơn bác sĩ đã sử dụng hệ thống!")
            break
        else:
            print("\nLựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")

main()