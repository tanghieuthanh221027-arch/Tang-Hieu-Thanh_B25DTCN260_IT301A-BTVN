"""Chương trình menu dòng lệnh báo cáo bán chạy FPT Shop. Chạy: python main.py"""
from ban_chay import make_sales, sales_report, add_sale, benchmark


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== FPT SHOP - MẪU MÁY BÁN CHẠY =====")
    print("1. Xem báo cáo bán chạy")
    print("2. Thêm dòng bán")
    print("3. Đo bản cũ và bản mới")
    print("4. Thoát")


def main():
    """Vòng lặp menu dùng sales_report (bản mới)."""
    sales = make_sales()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            lines = sales_report(sales)
            if not lines:
                print("Chưa có dòng bán")
            for line in lines:
                print(line)

        elif choice == "2":
            # Lưu nguyên văn để báo cáo chỉ rõ dòng sai.
            model = input("Mã mẫu máy: ")
            qty = input("Số lượng: ")
            k = add_sale(sales, model, qty)
            print(f"Đã thêm dòng {k}")

        elif choice == "3":
            print("n | bản cũ (ms) | bản mới (ms)")
            for n, old_ms, new_ms in benchmark():
                print(f"{n} | {old_ms:.1f} | {new_ms:.1f}")

        elif choice == "4":
            print("Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()

