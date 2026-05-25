raw_input = "   nGuyen vaN aN  ;  2004   "  

while True:
    print(f'\n===== HỆ THỐNG XỬ LÝ THÀNH VIÊN ====='
    f'\n1. Hiển thị chuỗi dữ liệu gốc'
    f'\n2. Chuẩn hóa Họ tên và tính Tuổi'
    f'\n3. Tạo Mã ID và Email tự động'
    f'\n4. Thoát chương trình'
    f'\n=====================================')
    choose = (input('Nhập lựa chọn của bạn (1-4):'))
    if choose.isdigit():
        choose = int(choose)
        if choose == 1:
            print("Chuỗi dữ liệu gốc:",raw_input)

        elif choose == 2:
            info = raw_input.strip().split(";")
            full_name = info[0].strip().title()
            birth_year = info[1].strip()
            age = 2026 - int(birth_year)

            print('Thong tin so luoc:',full_name)
            print("\n===== THÔNG TIN CHUẨN HÓA =====")
            print("Họ và tên :", full_name)
            print("Năm sinh  :", birth_year)
            print("Tuổi      :", age)

        elif choose == 3:
            info = raw_input.strip().split(";")
            full_name = info[0].strip().title()

            name_parts = full_name.split()
            last_name = name_parts[0]
            middle_name = name_parts[1]
            first_name = name_parts[2]
            email = (last_name[0].lower()+ middle_name[0].lower()+ first_name.lower()+ "@company.com")

            birth_year = info[1].strip()
            print(f'====================================='
                f'\n          THẺ THÀNH VIÊN MỚI         '
                f'\n====================================='
                f'\nHọ và tên  :{full_name}'
                f'\nMã ID      :{first_name.upper() + birth_year[-2:]}'
                f'\nEmail      :{email}'
                f'\n=====================================')
        
        elif choose == 4:
            print("Chương trình đã dừng!")
            break
        
        else:
            print("\nLựa chọn không hợp lệ, vui lòng nhập lại!")
            continue
    else:
        print("Chỉ được nhập số!")