"""Chương trình menu dòng lệnh hợp nhất đơn flash sale Shopee. Chạy: python main.py"""
from flash_sale import make_servers, choose, allocate, benchmark


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SHOPEE - FLASH SALE 10:00 =====")
    print("1. Xem đơn của hai máy chủ")
    print("2. Chọn giải pháp hợp nhất")
    print("3. Xem danh sách đơn hợp nhất")
    print("4. Phân bổ hàng")
    print("5. Đo so sánh hai giải pháp")
    print("6. Thoát")


def show_orders(rows):
    """Có sẵn. In từng dòng "1. 10:00:01 | SP10001 | 2 sp"."""
    for k, (time, code, quantity) in enumerate(rows, 1):
        print("%d. %s | %s | %d sp" % (k, time, code, quantity))


def main():
    """Vòng lặp menu; bắt đầu với giải pháp 2; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    server_a , server_b = make_servers()
    which = "2"
    
    merge_function = choose(which)
    
    while True :
        show_menu()
        
        choice = input("Chọn chức năng (1-6): ").strip()
        
        try :
            if choice == "1":
                print("Máy chủ A:")
                show_orders(server_a)
                print("Máy chủ B:")
                show_orders(server_b)
                
            elif choice == "2":
                print('1. Nối rồi Merge Sort')
                print('2. Trộn trực tiếp')
                
                new_which = input("Chọn giải pháp (1-2): ").strip()
                merge_function = choose(new_which)
                
                which = new_which
                print(f"Đang dùng giải pháp {which}")
                
            elif choice == "3":
                result , count = merge_function(server_a , server_b)
                
                show_orders(result)
                
                print(f'Giải pháp {which}: {len(result)} đơn, {count} phép so sánh')
                
            elif choice == "4":
                stock_text = input("Nhập số hàng trong kho: ").strip()
                
                merged , _ = merge_function(server_a , server_b)
                
                result = allocate(merged , stock_text)
                
                for code , received in result :
                    print(f'{code} nhận {received} sp')
                
                print(f'Giao cho {len(result)} đơn')
                
            elif choice == "5":
                result = benchmark()
                
                print("n | giải pháp 1 (ms) | giải pháp 2 (ms) | so sánh 1 | so sánh 2")
                
                for n , ms_v1 , ms_v2 , count_v1 , count_v2 in result:
                    print(f'{n} | {ms_v1:.1f} | {ms_v2:.1f} | {count_v1} | {count_v2}')
            
            elif choice == "6":
                print("Tạm biệt!")
                break
            
            else :
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")
        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()