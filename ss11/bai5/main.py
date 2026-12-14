"""Chương trình menu dòng lệnh hàng đợi thanh toán MoMo."""

from thanh_toan import make_queue, money, submit, process, bench_drain, memory_report

SIZES = (20000, 40000, 80000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== MOMO - HÀNG ĐỢI THANH TOÁN =====")
    print("1. Xem hàng đợi")
    print("2. Gửi yêu cầu")
    print("3. Xử lý yêu cầu")
    print("4. Đo ba cách cài hàng đợi")
    print("5. Thoát")


def main():
    queue = make_queue()

    while True :
        show_menu()

        choice = input('Chọn chức năng (1-5): ').strip()

        try :
            if choice == '1':
                for value in queue.requests :
                    code, phone, amount = value

                    print(f'{code} | {phone} | {money(amount)}')

                print(f'Đang chờ: {len(queue.requests)} yêu cầu')

            elif choice == '2':
                phone_text = input('Số điện thoại: ')
                amount_text = input('Số tiền: ')

                value = submit(queue, phone_text, amount_text)

                print(f'Đã nhận {value[0]}: {money(value[2])}.')

            elif choice == '3':
                k_text = input('Số yêu cầu cần xử lý: ')

                result = process(queue, k_text)

                for value in result :
                    print(f'Đã xử lý {value[0]}: {money(value[2])}')

                print(f'Đang chờ: {len(queue.requests)} yêu cầu')

            elif choice == '4':
                result = bench_drain(SIZES)

                print('n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)')

                for n, ms_list, ms_linked, ms_deque in result :
                    print(f'{n} | {ms_list:.1f} | {ms_linked:.1f} | {ms_deque:.1f}')

                byte_list, byte_deque = memory_report(80000)

                print(f'80000 phần tử: list {byte_list} byte, deque {byte_deque} byte')

            elif choice == '5':
                print('MoMo cảm ơn bạn!')
                break

            else :
                print('Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.')

        except ValueError as error :
            print(f'Lỗi: {error}')


if __name__ == "__main__":
    main()