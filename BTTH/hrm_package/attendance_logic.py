def clock_in(attendance_book):
    print("\n--- CHẤM CÔNG VÀO ---")
    emp_id = input("Nhập mã nhân viên: ").strip()
    for emp in attendance_book:
        if emp["id"] == emp_id:
            print(f"Thất bại: Mã nhân viên {emp_id} đã tồn tại!")
            return        
    name = input("Nhập tên nhân viên: ").strip()
    time_in = input("Nhập giờ vào (HH:MM): ").strip()
    new_record = {
        "id": emp_id,
        "name": name,
        "times": (time_in, None)
    }
    attendance_book.append(new_record)
    print(f"✅ Thành công: Đã ghi nhận {emp_id} chấm công vào lúc {time_in}!")


def clock_out(attendance_book):
    print("\n--- CHẤM CÔNG RA ---")
    emp_id = input("Nhập mã nhân viên: ").strip()
    for emp in attendance_book:
        if emp["id"] == emp_id:
            time_out = input("Nhập giờ ra (HH:MM): ").strip()
            old_time_in = emp["times"][0]
            emp["times"] = (old_time_in, time_out)
            print(f"Thành công: Nhân viên {emp_id} đã chấm công ra lúc {time_out}!")
            return
            
    print(f"Thất bại: Không tìm thấy nhân viên có mã {emp_id}!")