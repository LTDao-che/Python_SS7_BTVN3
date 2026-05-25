# Chuỗi dữ liệu nhân sự thô ban đầu nhận được từ hệ thống CRM cũ
raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "

while True:
    # Hiển thị giao diện điều hướng menu CLI cho phòng HR
    print("\n===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. Thoát chương trình")
    print("====================================")
    
    # Nhận lựa chọn đầu vào ở dạng chuỗi để tránh bẫy dữ liệu (Bẫy 3)
    choice = input("Nhập lựa chọn của bạn (1-4): ").strip()
    print("-" * 55)
    
    match choice:
        case "1":
            # *** Chức năng 1: Hiển thị chuỗi dữ liệu gốc ***
            print("Chuỗi dữ liệu gốc hiện tại trên hệ thống:")
            print(raw_data)
            
        case "2":
            # *** Chức năng 2: Chuẩn hóa dữ liệu và in báo cáo ***
            # Bước 1: Tách chuỗi thô thành danh sách từng nhân viên dựa trên dấu '|'
            employee_list = raw_data.split("|")
            
            # In tiêu đề bảng báo cáo nhân sự định dạng căn lề
            print(f"{'MÃ NV':<10} | {'HỌ TÊN':<20} | {'SỐ ĐIỆN THOẠI':<15} | {'PHÒNG BAN'}")
            print("-" * 60)
            
            for emp_raw in employee_list:
                # Bước 2: Tách các trường thông tin của mỗi nhân viên dựa trên dấu ';'
                fields = emp_raw.split(";")
                
                # Tiến hành làm sạch khoảng trắng và chuẩn hóa chữ hoa/thường
                emp_id = fields[0].strip().upper()
                full_name = fields[1].strip().title()
                department = fields[3].strip().upper()
                
                # Xử lý Bẫy 1: Làm sạch và định dạng số điện thoại
                phone_raw = fields[2].strip().replace("-", "")
                
                if phone_raw.isdigit():
                    # Nếu hợp lệ, che 6 số đầu, chỉ hiển thị các số từ vị trí index thứ 6 về sau
                    phone_display = f"******{phone_raw[6:]}"
                else:
                    # Nếu chứa ký tự chữ hoặc ký tự đặc biệt khác
                    phone_display = "Invalid Format"
                
                # Bước 3: In dòng dữ liệu nhân viên đã chuẩn hóa lên bảng báo cáo
                print(f"{emp_id:<10} | {full_name:<20} | {phone_display:<15} | {department}")
                
            print("-" * 60)
            
        case "3":
            # *** Chức năng 3: Tìm kiếm nhân viên theo mã ID ***
            # Xử lý Bẫy 2: Làm sạch khoảng trắng thừa và đưa từ khóa tìm kiếm về chữ HOA
            search_id = input("Nhập mã nhân viên cần tìm (Ví dụ: emp-002): ").strip().upper()
            
            # Biến cờ hiệu theo dõi trạng thái tìm kiếm
            is_found = False
            employee_list = raw_data.split("|")
            
            for emp_raw in employee_list:
                fields = emp_raw.split(";")
                emp_id_clean = fields[0].strip().upper()
                
                # So sánh mã nhân viên trong hệ thống với mã người dùng đang tìm kiếm
                if emp_id_clean == search_id:
                    # Tiến hành chuẩn hóa nhanh các thông tin để hiển thị kết quả
                    full_name = fields[1].strip().title()
                    department = fields[3].strip().upper()
                    
                    # Áp dụng lại logic xử lý số điện thoại chuẩn hóa
                    phone_raw = fields[2].strip().replace("-", "")
                    phone_display = f"******{phone_raw[6:]}" if phone_raw.isdigit() else "Invalid Format"
                    
                    # In kết quả tìm kiếm chi tiết
                    print(f"\n[KẾT QUẢ TÌM THẤY NHÂN VIÊN {search_id}]:")
                    print(f"-> Họ và tên  : {full_name}")
                    print(f"-> Phòng ban  : {department}")
                    print(f"-> Số điện thoại: {phone_display}")
                    
                    is_found = True
                    break  # Tìm thấy nhân viên phù hợp, lập tức dừng vòng lặp
                    
            if not is_found:
                print("Không tìm thấy nhân viên")
                
        case "4":
            # *** Chức năng 4: Thoát chương trình ***
            print("Thoát chương trình. Xin chào và hẹn gặp lại!")
            break
            
        case _:
            # Xử lý Bẫy 3: Người dùng nhập sai lựa chọn (Nhập chữ, ký tự đặc biệt hoặc số ngoài 1-4)
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")