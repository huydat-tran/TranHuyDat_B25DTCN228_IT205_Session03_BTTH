while True:
    employee_count = int(input('Nhập số lượng nhân viên: '))

    for i in range (employee_count):
        print(f'\nNhân viên {i+1}')

        employee_name = input('Nhập tên nhân viên: ')
        working_days = int(input('Nhập số ngày công: '))

        print('\n----- THÔNG TIN NHÂN VIÊN -----')
        print('Tên nhân viên:', employee_name)
        print('Số ngày đi làm:', working_days)

        if working_days < 20:
            print('Cần cải thiện chuyên cần')
        else:
            print('Nhân viên chuyên cần tốt')

        
    while True:
        choice = input('Tiếp tục chương trình (y/n): ')

        if choice == 'n':
            print('Đang thoát chương trình')
            exit()
        elif choice == 'y':
            break
        else:
            print('Nhập sai. Chỉ được nhập (y/n)')