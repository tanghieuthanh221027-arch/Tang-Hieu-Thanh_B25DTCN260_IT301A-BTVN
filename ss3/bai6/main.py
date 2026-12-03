"""Chương trình menu dòng lệnh sổ quỹ Circle K. Chạy: python main.py"""
from so_quy import make_book, money, balance, running_balances, add_tx, totals, top_expenses, benchmark

SIZES = (20000, 40000, 80000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CIRCLE K LÊ LỢI - SỔ QUỸ TRONG CA =====")
    print("1. Xem sổ quỹ")
    print("2. Ghi giao dịch")
    print("3. Báo cáo")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def format_tx(tx):
    """Một dòng giao dịch: "GD001 | THU | 450.000đ"."""
    return f"{tx[0]} | {tx[1]} | {money(tx[2])}"


def view_menu(book):
    """Chức năng 1, menu phụ: 1 toàn bộ kèm số dư sau mỗi giao dịch; 2 k giao dịch gần nhất (mới nhất trước)."""
    print("1. Toàn bộ kèm số dư  2. k giao dịch gần nhất")
    choice = input("Chọn cách xem: ").strip()
    if choice == "1":
        balances = running_balances(book)
        for i in range(len(book)):
            print(format_tx(book[i]), "| số dư", money(balances[i]))
    elif choice == "2":
        k_str = input("Số giao dịch: ").strip()
        if not k_str.isdecimal() or int(k_str) == 0:
            print("Lỗi: Số giao dịch phải là số nguyên dương")
            return
        k = int(k_str)
        for tx in book[::-1][:k]:          # đảo sổ để mới nhất lên trước
            print(format_tx(tx))
    else:
        print("Lựa chọn không hợp lệ.")


def add_menu(book):
    """Chức năng 2: hỏi loại và số tiền; in mã mới và số dư hoặc "Lỗi: <thông báo>"."""
    kind_text = input("Loại (THU/CHI): ")
    amount_text = input("Số tiền (đồng): ")
    try:
        new_tx = add_tx(book, kind_text, amount_text)
        print(f"Đã ghi {new_tx[0]}. Số dư: {money(balance(book))}")
    except ValueError as error:
        print("Lỗi:", error)


def report_menu(book):
    """Chức năng 3, menu phụ: 1 tổng thu, tổng chi, số dư; 2 top 3 khoản chi lớn nhất."""
    print("1. Tổng thu chi  2. Top 3 khoản chi lớn nhất")
    choice = input("Chọn báo cáo: ").strip()
    if choice == "1":
        total_in, total_out, final_balance = totals(book)
        print(f"Tổng thu: {money(total_in)} | Tổng chi: {money(total_out)} | Số dư: {money(final_balance)}")
    elif choice == "2":
        top = top_expenses(book, 3)
        if len(top) == 0:
            print("Chưa có khoản chi nào.")
        for i in range(len(top)):
            print(f"{i + 1}. {format_tx(top[i])}")
    else:
        print("Lựa chọn không hợp lệ.")


def benchmark_menu():
    """Chức năng 4: in bảng thời gian tính số dư và kích thước list sổ với n = 20.000, 40.000, 80.000."""
    result = benchmark(SIZES)
    print("n | tính số dư (ms) | getsizeof list sổ (byte)")
    for i in range(len(result)):
        n, ms, size_bytes = result[i]
        if i == 0:
            print(f"{n} | {ms:.2f} | {size_bytes}")
        else:
            ratio = ms / result[i - 1][1]   # so với dòng trước
            print(f"{n} | {ms:.2f} (x{ratio:.1f}) | {size_bytes}")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    book = make_book()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            view_menu(book)
        elif choice == "2":
            add_menu(book)
        elif choice == "3":
            report_menu(book)
        elif choice == "4":
            benchmark_menu()
        elif choice == "5":
            print(f"Chốt ca với số dư {money(balance(book))}. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()