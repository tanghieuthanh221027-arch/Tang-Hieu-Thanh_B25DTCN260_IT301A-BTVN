"""Chương trình menu dòng lệnh lệnh chuyển tiền chờ Agribank. Chạy: python main.py"""
from lenh_cho import make_line, money, submit, pending_total, process, bench_drain, memory_per_item

SIZES = (10000, 20000, 40000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AGRIBANK - LỆNH CHUYỂN TIỀN CHỜ XỬ LÝ =====")
    print("1. Xem lệnh chờ")
    print("2. Nhập lệnh")
    print("3. Xử lý lệnh")
    print("4. Đo so sánh với list")
    print("5. Thoát")


def main():
    line = make_line()

    while True :
        show_menu()
        choice = input('Chọn chức năng (1-5): ').strip()

        try :
            if choice == '1':
                current = line.head

                while current is not None :
                    value = current.value

                    print(f'{value[0]} | {value[1]} | {money(value[2])}')

                    current = current.next

                total = pending_total(line)

                print(f'Tổng: {line.size} lệnh, {money(total)}')

            elif choice == '2':
                account_text = input('Tài khoản nhận: ').strip()
                amount_text = input('Số tiền: ').strip()

                value = submit(line, account_text, amount_text)

                print(f'Đã nhập {value[0]}: {money(value[2])}. Còn {line.size} lệnh chờ.')

            elif choice == '3':
                k_text = input('Số lệnh cần xử lý: ').strip()

                result = process(line, k_text)

                for value in result :
                    print(f'Đã xử lý {value[0]}: {money(value[2])}')

                print(f'Còn {line.size} lệnh chờ.')

            elif choice == '4':
                result = bench_drain(SIZES)

                print('n | pop(0) (ms) | remove_first (ms)')

                for n, ms_list, ms_linked in result :
                    print(f'{n} | {ms_list:.1f} | {ms_linked:.1f}')

                byte_list, byte_node = memory_per_item()

                print(f'Bộ nhớ mỗi phần tử: list {byte_list:g} byte, node {byte_node} byte')

            elif choice == '5':
                print('Agribank cảm ơn quý khách!')
                break

            else :
                print('Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.')

        except ValueError as error :
            print(f'Lỗi: {error}')


if __name__ == "__main__":
    main()