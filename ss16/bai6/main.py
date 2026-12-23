"""Chương trình menu dòng lệnh hàng chờ pha chế The Coffee House. Chạy: python main.py"""
from hang_cho_pha import make_orders, add_order, insertion_view, serve, bench


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== THE COFFEE HOUSE - HÀNG CHỜ PHA CHẾ =====")
    print("1. Xem hàng chờ")
    print("2. Nhận đơn")
    print("3. Pha xong đơn sớm nhất")
    print("4. Đo hai cách xếp")
    print("5. Thoát")


def main():
    """Vòng lặp menu; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    orders = make_orders()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        try:
            if choice == "1":
                rows = insertion_view(orders)
                if not rows:
                    print("Không có đơn chờ")
                for i, (code, time, drink) in enumerate(rows, 1):
                    print(f"{i}. {time} | {code} | {drink}")

            elif choice == "2":
                code = input("Mã đơn: ")
                time_text = input("Giờ đặt (HH:MM): ")
                drink = input("Món: ")
                code = add_order(orders, code, time_text, drink)
                print(f"Đã nhận {code}")

            elif choice == "3":
                code, time, drink = serve(orders)
                print(f"Mời nhận {code}: {drink} (đặt lúc {time})")

            elif choice == "4":
                print("n | Insertion (ms) | Selection (ms) | bản chép (byte)")
                for size in (1000, 2000, 4000):
                    n, insertion, selection, byte_copy = bench(size)
                    print(f"{n} | {insertion:.1f} | {selection:.1f} | {byte_copy}")

            elif choice == "5":
                print(f"Còn {len(orders)} đơn chờ. Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()
