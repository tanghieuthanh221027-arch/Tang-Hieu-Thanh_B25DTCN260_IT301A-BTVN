"""Chương trình menu dòng lệnh minigame Shopee. Chạy: python main.py"""
from lac_xu import make_turns, add_turn, unique_v1, unique_v2, count_turns, benchmark

SIZES = (2000, 4000, 8000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SHOPEE - MINIGAME LẮC XU =====")
    print("1. Ghi lượt tham gia")
    print("2. Danh sách người chơi")
    print("3. Số lượt của một người")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    turns = make_turns()

    while True:
        show_menu()
        choice = input("Nhập lựa chọn: ").strip()

        try:
            if choice == "1":
                text = input("Nhập mã người dùng: ").strip()
                user = add_turn(turns, text)

                print(f"Đã ghi lượt của {user:06d}. Tổng {len(turns)} lượt.")

            elif choice == "2":
                print("1. Giải pháp 1")
                print("2. Giải pháp 2")

                method = input("Chọn giải pháp: ").strip()

                if method == "1":
                    result = unique_v1(turns)
                elif method == "2":
                    result = unique_v2(turns)
                else:
                    print("Lựa chọn không hợp lệ.")
                    continue

                users = ", ".join(f"{user:06d}" for user in result)

                print(f"{len(result)} người chơi: {users}")

            elif choice == "3":
                text = input("Nhập mã người dùng: ").strip()

                try:
                    user = int(text)
                except ValueError:
                    raise ValueError("Mã người dùng phải là số từ 0 đến 999999")

                if user < 0 or user > 999999:
                    raise ValueError("Mã người dùng phải là số từ 0 đến 999999")

                count = count_turns(turns, user)

                print(f"{user:06d} đã lắc {count} lượt.")

            elif choice == "4":
                result = benchmark(SIZES)

                print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")

                for n, ms1, ms2 in result:
                    print(f"{n} | {ms1:.2f} | {ms2:.2f}")

            elif choice == "5":
                print("Đã khóa minigame. Tạm biệt!")
                break

            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()