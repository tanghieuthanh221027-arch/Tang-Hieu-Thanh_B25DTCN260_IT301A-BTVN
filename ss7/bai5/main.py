"""Chương trình menu dòng lệnh sao kê MB Bank. Chạy: python main.py"""
import sys
from sao_ke import make_txs, money, add_tx, latest_first, capacity_steps, benchmark

SIZES = (20000, 40000, 80000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== MB BANK - SAO KÊ TÀI KHOẢN =====")
    print("1. Xem sao kê gần nhất")
    print("2. Ghi giao dịch")
    print("3. Quan sát dung lượng list")
    print("4. Đo bản cũ và bản mới")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    txs = make_txs()
    
    while True :
        show_menu()
        choice = input("Nhập lựa chọn: ").strip()
        
        try :
            if choice == "1":
                k = int(input("Nhập số giao dịch: "))

                if k <= 0:
                    raise ValueError("Số giao dịch phải lớn hơn 0")

                result = latest_first(txs, k)

                for tx in result:
                    print(f"{tx[0]} | {tx[1]} | {money(tx[2])}")
                    
            elif choice == '2':
                content = input('Nội dung : ').strip()
                amount_text = input('Số tiền (âm là tiền ra) : ').strip()
                
                tx = add_tx(txs, content, amount_text)
                
                print(f"Đã ghi {tx[0]}: {money(tx[2])}.")
                
            elif choice == '3':
                try:
                    n = int(input("Nhập số phần tử: "))
                except ValueError:
                    raise ValueError("Số phần tử phải là số nguyên từ 1 đến 100")

                if n < 1 or n > 100:
                    raise ValueError("Số phần tử phải là số nguyên từ 1 đến 100")

                result = capacity_steps(n)

                print("số phần tử | getsizeof (byte)")
                    
                for item in result :
                    print(f"{item[0]} | {item[1]}")
                    
            elif choice == "4":
                result = benchmark(SIZES)

                print("n | insert(0) (ms) | đọc từ cuối (ms)")

                for n, slow_ms, fast_ms in result:
                    print(f"{n} | {slow_ms:.2f} | {fast_ms:.2f}")
                    
            elif choice == "5":
                print('Cảm ơn quý khách đã sử dụng MB Bank!')
                break;
            else : 
                print('Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.') 
        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()