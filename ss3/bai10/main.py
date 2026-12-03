"""Chương trình menu dòng lệnh bảng xếp hạng Liên Quân. Chạy: python main.py"""
from xep_hang import make_players, top_fast, rank_fast, find_player, apply_match, benchmark

SIZES = (500, 1000, 2000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GARENA LIÊN QUÂN - BẢNG XẾP HẠNG MÙA 30 =====")
    print("1. Xem top k")
    print("2. Cập nhật điểm sau trận")
    print("3. Tra cứu hạng")
    print("4. Đo so sánh bản cũ và bản mới")
    print("5. Thoát")


def top_menu(players):
    """Chức năng 1: hỏi k (số nguyên dương), in top k "<hạng>. <tên> - <điểm> điểm"."""
    raw_k = input("Số người: ").strip()
    if "_" in raw_k:
        print("Lỗi: Số người phải là số nguyên dương")
        return
    try:
        k_value = int(raw_k)
    except ValueError:
        print("Lỗi: Số người phải là số nguyên dương")
        return
    
    if k_value <= 0:
        print("Lỗi: Số người phải là số nguyên dương")
        return
    top_players = top_fast(players, k_value)
    for rank_num, player in enumerate(top_players, start=1):
        print(f"{rank_num}. {player[0]} - {player[1]} điểm")


def match_menu(players):
    """Chức năng 2: hỏi tên và điểm trận; in điểm mới và hạng mới, hoặc "Lỗi: <thông báo>"."""
    raw_name = input("Tên người chơi: ")
    raw_delta = input("Điểm trận (+/-): ")
    try:
        updated_player = apply_match(players, raw_name, raw_delta)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return
    new_rank = rank_fast(players, updated_player[0])
    print(f"{updated_player[0]} có {updated_player[1]} điểm, hạng {new_rank}/{len(players)}.")
    
def rank_menu(players):
    """Chức năng 3: hỏi tên người chơi và in thứ hạng hiện tại."""
    raw_name = input("Tên người chơi: ")
    clean_name = raw_name.strip()
    player = find_player(players, clean_name)
    if player is None:
        print(f"Không có người chơi {clean_name}")
        return
    current_rank = rank_fast(players, player[0])
    print(f"Hạng của {player[0]}: {current_rank}/{len(players)} ({player[1]} điểm).")


def benchmark_menu():
    """Chức năng 4: in bảng thời gian tra hạng của bản cũ và bản mới với n = 500, 1.000, 2.000."""
    rows = benchmark(SIZES)
    print("n | bản cũ (ms) | bản mới (ms)")
    prev_slow = None
    prev_fast = None
    for index, (n_size, slow_ms, fast_ms) in enumerate(rows):
        if index == 0:
            print(f"{n_size} | {slow_ms:.1f} | {fast_ms:.2f}")
        else:
            slow_ratio = slow_ms / prev_slow if prev_slow else 0.0
            fast_ratio = fast_ms / prev_fast if prev_fast else 0.0
            print(f"{n_size} | {slow_ms:.1f} (x{slow_ratio:.1f}) | {fast_ms:.2f} (x{fast_ratio:.1f})")
        prev_slow = slow_ms
        prev_fast = fast_ms


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    players = make_players()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            top_menu(players)
        elif choice == "2":
            match_menu(players)
        elif choice == "3":
            rank_menu(players)
        elif choice == "4":
            benchmark_menu()
        elif choice == "5":
            print("Đã khóa bảng xếp hạng. GG!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()