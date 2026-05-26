is_run_while = True
while is_run_while:
    # NHẬP SỐ LƯỢNG NHÂN VIÊN 
    employee_count = int(input("Nhập số lượng nhân viên: "))

    # DUYỆT TỪNG NHÂN VIÊN 
    for index in range(1, employee_count + 1):

        print(f"\n===== NHÂN VIÊN {index} =====")

        # NHẬP THÔNG TIN 
        employee_name = input("Tên nhân viên: ")
        working_days = int(input("Số ngày đi làm: "))

        # HIỂN THỊ THÔNG TIN 
        print("\n----- THÔNG TIN NHÂN VIÊN -----")
        print(f"Tên: {employee_name}")
        print(f"Số ngày đi làm: {working_days}")

        #  ĐÁNH GIÁ CHUYÊN CẦN 
        print("\n----- ĐÁNH GIÁ CHUYÊN CẦN -----")

        if working_days < 20:
            print("Cần cải thiện chuyên cần")
        else:
            print("Nhân viên chuyên cần tốt")

    # ===== TIẾP TỤC HOẶC KẾT THÚC =====
    continue_program = input(
        "\nTiếp tục chương trình? (y/n): "
    ).lower()

    if continue_program == "n":
        print("\nChương trình kết thúc")
        is_run_while = False
        