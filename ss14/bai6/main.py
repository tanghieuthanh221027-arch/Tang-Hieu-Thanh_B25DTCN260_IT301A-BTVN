"""Chương trình menu dòng lệnh giỏ hàng Hasaki. Chạy: python main.py"""
from gio_hang import add_item, remove_item, merge_lines, memory_report

SIZES = (1000, 10000, 100000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== HASAKI - GIỎ HÀNG =====")
    print("1. Xem giỏ")
    print("2. Thêm sản phẩm")
    print("3. Bỏ sản phẩm")
    print("4. Dán nhiều dòng từ bảng tính")
    print("5. Đo bộ nhớ list, set, dict")
    print("6. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    # Khởi tạo một lần để giữ các thay đổi khi quay lại menu.
    cart = {"SRM0101": 2, "TONER22": 1}

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()

        try:
            if choice == "1":
                result = []
                for sku, quantity in cart.items():
                    result.append(f"{sku} x{quantity}")

                if result:
                    print(", ".join(result))
                else:
                    print("Giỏ hàng trống.")

            elif choice == "2":
                text = input("Sản phẩm: ")
                sku, quantity = add_item(cart, text)
                print(f"Giỏ có {sku} x{quantity}.")

            elif choice == "3":
                sku_text = input("Mã sản phẩm cần bỏ: ")
                quantity = remove_item(cart, sku_text)
                print(f"Đã bỏ {quantity} sản phẩm.")

            elif choice == "4":
                pasted = input("Dán các dòng sản phẩm, cách nhau bằng dấu chấm phẩy: ")
                count = merge_lines(cart, pasted)
                # Số dòng có thể lớn hơn số mã sản phẩm do gộp trùng.
                print(f"Đã gộp {count} dòng. Giỏ có {len(cart)} sản phẩm.")

            elif choice == "5":
                rows = memory_report(SIZES)
                print("n | list (byte) | set (byte) | dict (byte)")
                for n, byte_list, byte_set, byte_dict in rows:
                    print(f"{n} | {byte_list} | {byte_set} | {byte_dict}")

            elif choice == "6":
                print("Đã lưu giỏ hàng. Tạm biệt!")
                break

            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")

        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()