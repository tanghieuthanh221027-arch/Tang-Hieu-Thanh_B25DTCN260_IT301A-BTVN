from chuoi_ngay import make_days, make_big_days, to_text, report_fast, add_day, benchmark, slow_fails

SIZES = (200, 400, 800)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== BÁCH HÓA XANH - THƯỞNG CHUỖI NGÀY MUA =====")
    print("1. Xem các ngày mua gần nhất")
    print("2. Ghi ngày mua")
    print("3. Báo cáo chuỗi và điểm thưởng")
    print("4. Đo bản cũ và bản mới")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in 'Lỗi: <thông báo>'."""
    days = make_days()

    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()

            if choice == "1":
                k = int(input("Số ngày cần xem: "))
                if k <= 0:
                    raise ValueError("Số ngày cần xem phải là số nguyên dương")
                recent = reversed(days[-k:])
                print(", ".join(to_text(day) for day in recent))

            elif choice == "2":
                text = input("Ngày mua (YYYY-MM-DD): ").strip()
                new_day = add_day(days, text)
                _, current, _ = report_fast(days)
                print(f"Đã ghi {to_text(new_day)}. Chuỗi hiện tại: {current} ngày.")

            elif choice == "3":
                longest, current, points = report_fast(days)
                print(
                    f"Chuỗi dài nhất: {longest} ngày | "
                    f"Chuỗi hiện tại: {current} ngày | "
                    f"Điểm thưởng: {points}"
                )

            elif choice == "4":
                print("n | bản cũ (ms) | bản mới (ms)")
                for n, slow_ms, fast_ms in benchmark(SIZES):
                    print(f"{n} | {slow_ms:.3f} | {fast_ms:.3f}")
                status = "gặp RecursionError" if slow_fails(3000) else "không gặp RecursionError"
                print(f"Bản cũ với 3000 ngày: {status}")

            elif choice == "5":
                break

            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

        except ValueError as exc:
            # Thông báo lỗi không làm chương trình kết thúc.
            if choice == "1" and str(exc).startswith("invalid literal for int()"):
                print("Lỗi: Số ngày cần xem phải là số nguyên dương")
            else:
                print(f"Lỗi: {exc}")
        except (EOFError, KeyboardInterrupt):
            print()
            break


if __name__ == "__main__":
    main()
