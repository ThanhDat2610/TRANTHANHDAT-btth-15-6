def clock_in(attendance_book):
    employee_id = input("Nhập mã nhân viên: ").strip().upper()
    for employee in attendance_book:
        if employee["id"] == employee_id:
            print("Mã nhân viên đã tồn tại!")
            return
    employee_name = input("Nhập tên nhân viên: ")
    check_in_time = input("Nhập giờ vào (HH:MM): ")
    new_employee = { "id": employee_id, "name": employee_name,"times": (check_in_time,None)}
    attendance_book.append(new_employee)
    print(f"Thành công: Đã ghi nhận "f"{employee_id} chấm công vào lúc "f"{check_in_time}!")
def clock_out(attendance_book):
    employee_id = input("Nhập mã nhân viên: ").strip().upper()
    found = False
    for employee in attendance_book:
        if employee["id"] == employee_id:
            found = True
            clock_out_time = input("Nhập giờ ra (HH:MM): ")
            old_clock_in = employee["times"][0]
            employee["times"] = (old_clock_in,clock_out_time)
            print("Chấm công ra thành công!")
            break
    if not found:
        print("Không tìm thấy nhân viên!")