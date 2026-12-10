from quay_thu_ngan import make_store, join, serve, merge_v1, merge_v2, benchmark

SIZES = (500, 1000, 2000)


def show_menu():
    print()
    print("===== CO.OPMART - QUẦY THU NGÂN =====")
    print("1. Xem hai quầy")
    print("2. Khách vào quầy")
    print("3. Đóng quầy 2, chuyển khách sang quầy 1")
    print("4. Phục vụ khách")
    print("5. Đo so sánh hai giải pháp")
    print("6. Thoát")


def main():
    store = make_store()

    while True :
        show_menu()

        choice = input('Chọn chức năng (1-6): ').strip()

        try :
            if choice == '1':
                print(f'Quầy 1: {store.lanes[0].to_text()}')
                print(f'Quầy 2: {store.lanes[1].to_text()}')

            elif choice == '2':
                lane_text = input('Quầy: ').strip()

                number = join(store, lane_text)

                print(f'Khách số {number} vào quầy {lane_text}.')

            elif choice == '3':
                print('1. Giải pháp 1')
                print('2. Giải pháp 2')

                method = input('Chọn giải pháp: ').strip()

                a = store.lanes[0]
                b = store.lanes[1]

                if method == '1':
                    moved = merge_v1(a, b)

                elif method == '2':
                    moved = merge_v2(a, b)

                else :
                    print('Lựa chọn không hợp lệ.')
                    continue

                print(f'Đã chuyển {moved} khách sang quầy 1.')

            elif choice == '4':
                lane_text = input('Quầy: ').strip()

                number = serve(store, lane_text)

                print(f'Quầy {lane_text} phục vụ khách số {number}.')

            elif choice == '5':
                result = benchmark(SIZES)

                print('n | giải pháp 1 (ms) | giải pháp 2 (ms)')

                for n, ms1, ms2 in result :
                    print(f'{n} | {ms1:.2f} | {ms2:.2f}')

            elif choice == '6':
                print('Co.opmart cảm ơn quý khách!')
                break

            else :
                print('Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.')

        except ValueError as error :
            print(f'Lỗi: {error}')


if __name__ == '__main__':
    main()