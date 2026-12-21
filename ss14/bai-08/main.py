"""Chương trình menu dòng lệnh tồn kho Coolmate. Chạy: python main.py"""
from ton_kho import StockV1, StockV2, make_store, parse, switch, benchmark

SIZES = (2000, 4000, 8000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== COOLMATE - TỒN KHO =====")
    print("1. Tra tồn theo mã")
    print("2. Nhập kho")
    print("3. Xuất kho")
    print("4. Chọn giải pháp sổ tồn")
    print("5. Đo so sánh hai giải pháp")
    print("6. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    store = make_store()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()

        try:
            if choice == "1":
                sku = input("Mã SKU: ").strip().upper()
                quantity = store.stock.qty(sku)
                print(f"{sku}: tồn {quantity}")

            elif choice == "2":
                sku, quantity = parse(input("Hàng nhập: "))
                remaining = store.stock.add(sku, quantity)
                print(f"Đã nhập {quantity} {sku}. Tồn: {remaining}")

            elif choice == "3":
                sku, quantity = parse(input("Hàng xuất: "))
                remaining = store.stock.take(sku, quantity)
                print(f"Đã xuất {quantity} {sku}. Tồn: {remaining}")

            elif choice == "4":
                print("1. Danh sách các cặp")
                print("2. Bảng băm chaining")
                option = input("Chọn giải pháp (1-2): ").strip()
                if option == "1":
                    switch(store, StockV1)
                elif option == "2":
                    switch(store, StockV2)
                else:
                    print("Lựa chọn không hợp lệ.")
                    continue

                print(f"Đang dùng giải pháp {option}, giữ {store.stock.size()} mã.")

            elif choice == "5":
                # Đo trên kho riêng, không thay đổi số liệu của người dùng.
                print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
                for n, ms_v1, ms_v2 in benchmark(SIZES):
                    print(f"{n} | {ms_v1:.1f} | {ms_v2:.1f}")

            elif choice == "6":
                print(f"Sổ tồn có {store.stock.size()} mã. Tạm biệt!")
                break

            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")

        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()

