"""Tìm kỳ k ngày liên tiếp có dòng tiền ròng thấp nhất trong tài khoản Techcombank: hai giải pháp cùng kết quả."""
import random
import timeit


def make_flows():
    """Có sẵn. Dòng tiền ròng mỗi ngày (thu trừ chi, triệu đồng; số âm là chi nhiều hơn thu), ngày 1 là phần tử đầu."""
    return [12, -5, -8, 20, -3, -15, -9, -17, 30, -2, -6, -11, -4, 25, -20]


def check_days(text, days):
    """Có sẵn. Số ngày của kỳ là số nguyên từ 1 đến days; trả int."""
    t = text.strip()
    if not t.isdigit() or not 1 <= int(t) <= days:
        raise ValueError("Số ngày phải là số nguyên từ 1 đến %d" % days)
    return int(t)


def worst_period_v1(flows, k):
    """Giải pháp 1: với mỗi ngày bắt đầu, cộng lại k ngày. Trả (ngày bắt đầu từ 1, tổng) của kỳ có tổng NHỎ nhất; bằng nhau chọn kỳ sớm nhất; k không hợp lệ trả None."""
    n = len(flows)
    
    if k <= 0 or k > n:
        return None
    
    best_total = None
    best_start = 1
    
    for i in range(n - k + 1):
        total = 0
        
        for j in range(i , i + k):
            total += flows[j]
            
        if best_total is None or total < best_total:
            best_total = total
            
            best_start = i + 1
            
    return (best_start , best_total)


def worst_period_v2(flows, k):
    """Giải pháp 2: cửa sổ trượt, mỗi bước thêm một ngày và bỏ một ngày; kết quả phải bằng giải pháp 1."""
    n = len(flows)
        
    if k <= 0 or k > n:
        return None
    
    total = 0
    
    for i in range(k):
        total += flows[i]
        
    best_total = total
    best_start = 1
    
    for i in range(k , n):
        total += flows[i] - flows[i - k]
        
        if total < best_total:
            best_total = total
            best_start = i - k + 2
            
    return (best_start , best_total)
        


def choose(which):
    """Trả hàm tìm kỳ theo lựa chọn "1" hoặc "2" (cho phép khoảng trắng); khác thì báo lỗi."""
    which = which.strip()
    
    if which == "1":
        return worst_period_v1
    elif which == "2":
        return worst_period_v2
    else :
        raise ValueError("Giải pháp phải là 1 hoặc 2")


def scan_many(find, flows, text):
    """text dạng "3; 5; 7" là các số ngày của kỳ: trả list (k, ngày bắt đầu, tổng) theo thứ tự nhập, dùng hàm find được truyền vào. Rỗng thì báo lỗi; số thứ m sai thì báo kèm số thứ tự."""
    parts = text.split(";")
    
    days = []
    
    for part in parts:
        part = part.strip()
        
        if part:
            days.append(part)
            
    if not days:
        raise ValueError("Chưa nhập số ngày nào")
    
    result = []
    
    for i, item in enumerate(days, start=1):
        try:
            k = check_days(item, len(flows))
            
        except ValueError as error:
            raise ValueError(f"Số thứ {i}: {error}")
        
        start, total = find(flows, k)
        
        result.append((k, start, total))
        
    return result


def benchmark(sizes=(2000, 4000, 8000)):
    """Có sẵn. Mỗi n một dòng (n, ms giải pháp 1, ms giải pháp 2): n ngày ngẫu nhiên từ -50 đến 50, kỳ n // 4 ngày; hạt giống 22."""
    rows = []
    for size in sizes:
        rng = random.Random(22)
        flows = [rng.randint(-50, 50) for _ in range(size)]
        rows.append((size, timeit.timeit(lambda: worst_period_v1(flows, size // 4), number=1) * 1000,
                     timeit.timeit(lambda: worst_period_v2(flows, size // 4), number=1) * 1000))
    return rows