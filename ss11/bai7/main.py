"""Chương trình menu dòng lệnh hàng chờ cáp treo Vinpearl. Chạy: python main.py"""

from cap_treo import QueueV1, QueueV2, make_station, join, board, switch, benchmark

SIZES = (20000, 40000, 80000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VINPEARL - CÁP TREO =====")
    print("1. Xem hàng chờ")
    print("2. Khách xếp hàng")
    print("3. Cabin rời ga")
    print("4. Chọn giải pháp hàng chờ")
    print("5. Đo so sánh hai giải pháp")
    print("6. Thoát")


def main():
    station = make_station()

    while True :
        show_menu()

        choice = input('Chọn chức năng (1-6): ').strip()

        try :
            if choice == '1':
                values = station.queue.items()

                print(', '.join(values))

                size = station.queue.size()
                capacity = station.queue.capacity

                if station.queue.is_full():
                    print(f'Đang chờ {size}/{capacity} khách (đầy)')

                else :
                    print(f'Đang chờ {size}/{capacity} khách')

            elif choice == '2':
                n_text = input('Số khách: ')

                result = join(station, n_text)

                if len(result) == 1:
                    print(f'Đã cấp vé {result[0]}.')

                else :
                    print(f'Đã cấp vé {result[0]} đến {result[-1]}.')

            elif choice == '3':
                result = board(station)

                print(f"Cabin chở: {', '.join(result)}")

            elif choice == '4':
                print('1. Giải pháp 1  2. Giải pháp 2')

                sub_choice = input('Chọn giải pháp: ').strip()

                if sub_choice == '1':
                    switch(station, QueueV1)

                    print(f'Đang dùng giải pháp 1, giữ {station.queue.size()} khách.')

                elif sub_choice == '2':
                    switch(station, QueueV2)

                    print(f'Đang dùng giải pháp 2, giữ {station.queue.size()} khách.')

                else :
                    print('Lựa chọn không hợp lệ.')

            elif choice == '5':
                result = benchmark(SIZES)

                print('n | giải pháp 1 (ms) | giải pháp 2 (ms)')

                for n, ms_v1, ms_v2 in result :
                    print(f'{n} | {ms_v1:.1f} | {ms_v2:.1f}')

            elif choice == '6':
                print('Cáp treo dừng hoạt động. Tạm biệt!')

                break

            else :
                print('Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.')

        except ValueError as error :
            print(f'Lỗi: {error}')


if __name__ == "__main__":
    main()