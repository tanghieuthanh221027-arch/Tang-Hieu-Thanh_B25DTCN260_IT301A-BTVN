"""Chương trình menu dòng lệnh lịch hẹn khám Vinmec. Chạy: python main.py"""
from lich_hen import make_schedule, switch, benchmark


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VINMEC - LỊCH HẸN KHÁM =====")
    print("1. Xem lịch hẹn")
    print("2. Thêm lịch hẹn")
    print("3. Gọi bệnh nhân tiếp theo")
    print("4. Chọn giải pháp")
    print("5. Đo so sánh hai giải pháp")
    print("6. Thoát")


def main():
    """Vòng lặp menu; bắt đầu với giải pháp 2; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    # Chỉ tạo lịch mẫu một lần để giữ các thay đổi sau mỗi lượt.
    schedule = make_schedule()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()

        try:
            if choice == "1":
                items = schedule.snapshot()
                if not items:
                    print("Không còn lịch hẹn")
                for index, (time, code) in enumerate(items, 1):
                    print(f"{index}. {time} | {code}")
                    
            elif choice == "2":
                code = input("Mã hẹn: ")
                time_text = input("Giờ khám (HH:MM): ")
                position = schedule.add(code, time_text)
                print(f"Đã thêm, đứng thứ {position} trong lịch")

            elif choice == "3":
                time, code = schedule.pop_next()
                print(f"Mời bệnh nhân {code} (hẹn {time})")

            elif choice == "4":
                print("1. Thêm rồi xếp lại toàn bộ lịch")
                print("2. Tìm vị trí và chèn lịch mới")
                which = input("Chọn giải pháp (1-2): ").strip()
                # Nếu switch báo lỗi, lịch hiện tại vẫn được giữ nguyên.
                schedule = switch(schedule, which)
                print(f"Đang dùng giải pháp {which}")

            elif choice == "5":
                print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
                for n, ms_v1, ms_v2 in benchmark():
                    print(f"{n} | {ms_v1:.1f} | {ms_v2:.1f}")

            elif choice == "6":
                print("Tạm biệt!")
                break
            
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")

        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()