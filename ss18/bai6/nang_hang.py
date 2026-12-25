"""Danh sách chờ nâng hạng ghế của Vietnam Airlines: xếp ưu tiên theo nhiều tiêu chí bằng một khóa tuple."""

TIERS = ("Bạch kim", "Vàng", "Titan", "Bạc", "Thường")  # thứ tự ưu tiên giảm dần
TIER_RANK = {name: k for k, name in enumerate(TIERS)}    # Bạch kim -> 0, ..., Thường -> 4


def make_waitlist():
    """Có sẵn. Dữ liệu mẫu: list (mã, tên, hạng thẻ, điểm tích lũy, giờ check-in) theo thứ tự đăng ký chờ."""
    return [("VN1001", "An", "Bạc", 52000, "06:40"), ("VN1002", "Bình", "Vàng", 88000, "06:55"),
            ("VN1003", "Chi", "Bạch kim", 150000, "07:20"), ("VN1004", "Dũng", "Vàng", 88000, "06:30"),
            ("VN1005", "Giang", "Titan", 61000, "06:10"), ("VN1006", "Hà", "Thường", 0, "06:05"),
            ("VN1007", "Khánh", "Vàng", 120000, "07:05")]


def check_tier(text):
    """Chuẩn hóa hạng thẻ (không phân biệt hoa thường, bỏ khoảng trắng thừa); trả tên đúng trong TIERS."""
    text = " ".join(text.lower().split())

    for tier in TIERS:
        if tier.lower()== text:
            return tier
    raise ValueError("Hạng thẻ phải là một trong: Bạch kim, Vàng, Titan, Bạc, Thường")

def add_passenger(waitlist, code, name, tier_text, points_text, time_text):
    """Thêm hành khách vào cuối danh sách chờ; trả mã. Kiểm tra theo thứ tự: mã, trùng mã, tên, hạng, điểm, giờ."""
    code = code.strip().upper()
    
    if len(code) != 6 or not code.startswith("VN") or not code[2:].isdigit():
        raise ValueError("Mã hành khách phải có dạng VN và 4 chữ số")
    
    for passenger in waitlist :
        if passenger[0] == code :
            raise ValueError(f"Hành khách đã trong danh sách chờ: {code}")
        
    name = name.strip()
    
    if name == "":
        raise ValueError("Tên hành khách không được để trống")
    
    tier = check_tier(tier_text)
    
    try :
        points = int(points_text)
    except (ValueError , TypeError):
        raise ValueError("Điểm tích lũy phải là số nguyên từ 0 đến 10000000")
    
    if not 0 <= points <= 10000000:
        raise ValueError("Điểm tích lũy phải là số nguyên từ 0 đến 10000000")
    
    time = time_text.strip()
    
    if len(time) != 5 or time[2] != ":":
        raise ValueError("Giờ check-in phải có dạng HH:MM")
    
    hour = time[:2]
    minute = time[3:]
    if not hour.isdigit() or not minute.isdigit():
        raise ValueError("Giờ check-in phải có dạng HH:MM")

    hour = int(hour)
    minute = int(minute)
    
    if not 0 <= hour <= 23:
        raise ValueError("Giờ check-in phải có dạng HH:MM")
    
    if not 0 <= minute <= 59:
        raise ValueError("Giờ check-in phải có dạng HH:MM")
    
    new_passenger = (code , name , tier , points , time)
    waitlist.append(new_passenger)
    
    return code


def priority_list(waitlist):
    """List MỚI theo thứ tự ưu tiên: hạng thẻ cao trước, điểm cao trước, check-in sớm trước, mã nhỏ trước.

    Một lần sorted với khóa tuple; hạng thẻ so bằng TIER_RANK, không so chuỗi tên hạng; không sửa waitlist.
    """
    return sorted(waitlist, key=lambda passenger: (
        TIER_RANK[passenger[2]],
        -passenger[3],
        passenger[4],
        passenger[0]
    ))


def upgrade(waitlist, seats_text):
    """Cấp k ghế hạng Thương gia cho k người đầu danh sách ưu tiên: xóa họ khỏi waitlist, trả list người được cấp."""
    if not waitlist:
        raise ValueError("Danh sách chờ đang trống")
    
    n = len(waitlist)
    
    try :
        k = int(seats_text)
        
    except (ValueError , TypeError):
        raise ValueError(f"Số ghế phải từ 1 đến {n}")
    
    if not 1 <= k <= n:
        raise ValueError(f"Số ghế phải từ 1 đến {n}")
    
    ranked = priority_list(waitlist)
    
    upgraded = ranked[:k]
    upgraded_codes = set()
    
    for passenger in upgraded:
        upgraded_codes.add(passenger[0])
        
    remaining = []
    
    for passenger in waitlist:
        if passenger[0] not in upgraded_codes:
            remaining.append(passenger)
            
    waitlist[:] = remaining
    
    return upgraded