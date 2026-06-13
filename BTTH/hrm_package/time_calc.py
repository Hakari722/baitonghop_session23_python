from datetime import datetime

def evaluate_flex_time(attendance_book):
    print("\n--- ĐÁNH GIÁ VI PHẠM (FLEX-TIME) ---")
    limit_in_time = datetime.strptime("10:00", "%H:%M")
    for emp in attendance_book:
        clock_in_str = emp["times"][0]
        clock_out_str = emp["times"][1]
        if clock_out_str is None:
            print(f"{emp['id']} - {emp['name']}: [Đang làm việc] - Chưa đủ dữ liệu đánh giá.")
            continue
        time_in = datetime.strptime(clock_in_str, "%H:%M")
        time_out = datetime.strptime(clock_out_str, "%H:%M")
        if time_in > limit_in_time:
            print(f" {emp['id']} - Vi phạm: Đến muộn quá 90 phút ({clock_in_str}).")
        else:
            work_duration = time_out - time_in
            total_seconds = work_duration.total_seconds()
            required_seconds = 9 * 3600 
            if total_seconds < required_seconds:
                print(f"{emp['id']} - Vi phạm: Về sớm, chưa hoàn thành đủ 9 tiếng bù giờ.")
            else:
                print(f"{emp['id']} - Hợp lệ: Hoàn thành ca làm việc.")
    print("-" * 50)