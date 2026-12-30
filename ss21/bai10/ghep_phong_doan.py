"""Ghép hai phòng vừa đúng ngân sách cho đoàn trên iVIVU: xếp theo giá rồi dùng hai con trỏ."""


def by_price(room):
    """Có sẵn. Khóa sắp xếp: (giá, mã phòng)."""
    return room[1], room[0]


def sort_rooms(rooms):
    """Trả list mới gồm các phòng xếp tăng dần theo giá, cùng giá thì theo mã phòng; không đổi list rooms."""
    return sorted(rooms , key = by_price)


def find_pair(sorted_rooms, budget):
    """Hai con trỏ trên list đã xếp theo giá: trả ((lo, hi), số bước) với lo < hi và tổng hai giá bằng budget, hoặc (None, số bước)."""
    lo = 0
    hi = len(sorted_rooms) - 1
    
    steps = 0
    
    while lo < hi:
        total = sorted_rooms[lo][1] + sorted_rooms[hi][1]
        steps += 1
        
        if total == budget:
            return ((lo , hi) , steps)
        
        elif total < budget:
            lo += 1
        else:
            hi -= 1
    return (None , steps)

def pair_rooms(rooms, budget):
    """Dòng kết quả cho một ngân sách: "Ngân sách 1310: P204 (610) + P101 (700), 6 bước" hoặc "Ngân sách 1040: không ghép được, 6 bước"."""
    sorted_rooms = sort_rooms(rooms)
    pair, steps = find_pair(sorted_rooms, budget)
    
    if pair is None :
        return f'Ngân sách {budget}: không ghép được, {steps} bước'
    
    lo , hi = pair
    
    code_lo , price_lo = sorted_rooms[lo]
    code_hi , price_hi = sorted_rooms[hi]
    
    return f'Ngân sách {budget}: {code_lo} ({price_lo}) + {code_hi} ({price_hi}), {steps} bước'


def pair_many(rooms, budgets):
    """List dòng kết quả cho nhiều ngân sách; chỉ xếp danh sách phòng một lần."""
    result = []
    sorted_rooms = sort_rooms(rooms)
    
    for budget in budgets :
        pair , steps = find_pair(sorted_rooms , budget)
        
        if pair is None:
            result.append(f'Ngân sách {budget}: không ghép được, {steps} bước')
            continue
        
        lo , hi = pair
        
        code_lo , price_lo = sorted_rooms[lo]
        code_hi , price_hi = sorted_rooms[hi]
    
        result.append(f'Ngân sách {budget}: {code_lo} ({price_lo}) + {code_hi} ({price_hi}), {steps} bước')
        
    return result
        

if __name__ == "__main__":
    rooms = [("P101", 700), ("P102", 450), ("P203", 950), ("P204", 610), ("P305", 520), ("P306", 890), ("P407", 780)]
    for line in pair_many(rooms, [1310, 1400, 1040, 2000]):
        print(line)
    print(pair_rooms([("P501", 700), ("P502", 700)], 1400))
    print(pair_rooms([("P501", 700)], 1400))
    print(rooms[0])