"""Chương trình menu dòng lệnh danh sách chờ nâng hạng Vietnam Airlines. Chạy: python main.py"""
from nang_hang import make_waitlist, add_passenger, priority_list, upgrade


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETNAM AIRLINES - CHỜ NÂNG HẠNG VN220 =====")
    print("1. Xem danh sách ưu tiên")
    print("2. Thêm hành khách chờ")
    print("3. Cấp ghế Thương gia")
    print("4. Thoát")


def show_rows(rows):
    """Có sẵn. In từng dòng "1. VN1003 Chi | Bạch kim | 150000 điểm | 07:20"."""
    for k, (code, name, tier, points, time) in enumerate(rows, 1):
        print("%d. %s %s | %s | %d điểm | %s" % (k, code, name, tier, points, time))


def main():
    """Vòng lặp menu: đọc lựa chọn 1-4; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    waitlist = make_waitlist()
    
    while True :
        show_menu()
        
        choice = input("Chọn chức năng (1-4): ").strip()
        
        try :
            if choice == "1" :
                result = priority_list(waitlist)
                
                if not result :
                    print("Danh sách chờ đang trống")
                    
                show_rows(result)
                                
            elif choice == "2" :
                code = input("Mã hành khách: ")
                name = input("Tên: ")
                tier = input("Hạng thẻ: ")
                points = input("Điểm tích lũy: ")
                time = input("Giờ check-in (HH:MM): ")
                
                code = add_passenger(waitlist , code , name , tier , points , time)
                print(f"Đã thêm {code}")
                
            elif choice == "3":
                seats_text = input("Nhập số ghế trống: ")
                
                upgraded = upgrade(waitlist , seats_text)
                print("Được nâng hạng:")
                
                show_rows(upgraded)
                print(f"Còn {len(waitlist)} hành khách chờ")
                
            elif choice == "4":
                print("Tạm biệt!")
                break
            
            else :
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")
                
        except ValueError as error:
            print(f"Lỗi : {error}")


if __name__ == "__main__":
    main()