"""Chương trình menu dòng lệnh tìm kỳ dòng tiền thấp nhất Techcombank. Chạy: python main.py"""
from dong_tien import make_flows, check_days, choose, scan_many, benchmark


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TECHCOMBANK - KỲ DÒNG TIỀN THẤP NHẤT =====")
    print("1. Xem dòng tiền từng ngày")
    print("2. Chọn giải pháp")
    print("3. Tìm kỳ thấp nhất")
    print("4. Tìm cho nhiều độ dài kỳ")
    print("5. Đo so sánh hai giải pháp")
    print("6. Thoát")


def show_period(k, start, total):
    """Có sẵn. In một kỳ: "Kỳ 3 ngày: ngày 6 đến 8, dòng tiền ròng -41 triệu"."""
    print("Kỳ %d ngày: ngày %d đến %d, dòng tiền ròng %+d triệu" % (k, start, start + k - 1, total))


def main():
    """Vòng lặp menu; bắt đầu với giải pháp 2; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    flows = make_flows()
    which = "2"
    find = choose(which)

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()

        try:
            if choice == "1":
                values = []

                for value in flows:
                    values.append(f"{value:+d}")

                print("Dòng tiền ròng (triệu đồng): " + ", ".join(values))
                print(f"Có {len(flows)} ngày")

            elif choice == "2":
                print("1. Cộng lại từng kỳ")
                print("2. Cửa sổ trượt")

                new_which = input("Chọn giải pháp (1-2): ").strip()

                find = choose(new_which)
                which = new_which

                print(f"Đang dùng giải pháp {which}")

            elif choice == "3":
                text = input("Số ngày của kỳ: ")
                k = check_days(text, len(flows))

                start, total = find(flows, k)

                show_period(k, start, total)

            elif choice == "4":
                text = input("Các số ngày cách nhau bằng dấu chấm phẩy: ")

                result = scan_many(find, flows, text)

                for k, start, total in result:
                    show_period(k, start, total)

            elif choice == "5":
                print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")

                for n, ms_v1, ms_v2 in benchmark():
                    print(f"n={n} | {ms_v1:.1f} | {ms_v2:.2f}")

            elif choice == "6":
                print("Tạm biệt!")
                break

            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")

        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()