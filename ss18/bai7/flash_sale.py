"""Hợp nhất đơn flash sale từ hai máy chủ của Shopee: hai giải pháp cùng kết quả, đổi giải pháp, đo so sánh."""
import random
import timeit


def make_servers():
    """Có sẵn. Dữ liệu mẫu: hai máy chủ, mỗi máy chủ là list (thời điểm, mã đơn, số lượng) đã xếp theo thời điểm."""
    server_a = [("10:00:01", "SP10001", 2), ("10:00:03", "SP10004", 1), ("10:00:03", "SP10005", 3), ("10:00:07", "SP10008", 1)]
    server_b = [("10:00:02", "SP10002", 1), ("10:00:03", "SP10003", 2), ("10:00:05", "SP10006", 2), ("10:00:06", "SP10007", 1)]
    return server_a, server_b


def merge_count(left , right):
    result = []
    i = j = 0
    count = 0 
    
    while i < len(left) and j < len(right):
        count += 1
        
        if left[i][0] <= right[j][0]:
            result.append(left[i])
            i += 1
            
        else :
            result.append(right[j])
            j += 1
            
    result.extend(left[i:])
    result.extend(right[j:])
    
    return (result , count)


def sort_count(items):
    if len(items) <= 1 :
        return (items.copy() , 0)
    
    mid = len(items) // 2
    
    left , count_left = sort_count(items[:mid])
    right , count_right = sort_count(items[mid:])
    
    result , count_merge = merge_count(left , right)
    
    count = count_left + count_right + count_merge
    
    return (result , count)

def merge_v1(server_a, server_b):
    """Giải pháp 1: nối hai máy chủ (A trước) rồi Merge sort tự viết theo thời điểm; trả (list MỚI, số phép so sánh).

    Cùng thời điểm thì đơn của máy chủ A trước; không sửa hai máy chủ.
    """
    items = server_a + server_b

    return sort_count(items)

def merge_v2(server_a, server_b):
    """Giải pháp 2: cùng kết quả với merge_v1 nhưng chỉ đi qua hai máy chủ một lần (không xếp lại); trả (list MỚI, số phép so sánh)."""
    return merge_count(server_a , server_b)


def choose(which):
    """Trả hàm hợp nhất của giải pháp which ("1" hoặc "2")."""
    which = which.strip()
    
    if which == "1":
        return merge_v1
    elif which == "2":
        return merge_v2
    else :
        raise ValueError("Giải pháp phải là 1 hoặc 2")


def allocate(merged, stock_text):
    """Phân bổ stock sản phẩm theo thứ tự đơn: mỗi đơn nhận min(số lượng, hàng còn lại); trả list (mã đơn, số nhận) của các đơn được giao."""
    try :
        stock = int(stock_text)
    except (ValueError , TypeError):
        raise ValueError("Số hàng phải là số nguyên từ 1 đến 100000")
    
    if not 1 <= stock <= 100000:
        raise ValueError("Số hàng phải là số nguyên từ 1 đến 100000")
    
    result = []
    
    for time , code , quantity in merged:
        if stock == 0 :
            break
        
        received = min(stock , quantity)
        
        result.append((code , received))
        
        stock -= received
        
    return result


def benchmark(sizes=(2000, 4000, 8000)):
    """Mỗi n một dòng (n, ms giải pháp 1, ms giải pháp 2, so sánh giải pháp 1, so sánh giải pháp 2); hai máy chủ n/2 đơn, hạt giống 18."""
    result = []
    
    rng = random.Random(18)
    
    for n in sizes:
        count = n // 2
        
        server_a = make_fake_server(rng , count , "A")
        server_b = make_fake_server(rng , n - count , "B")
        
        ms_v1 = timeit.timeit(lambda : merge_v1(server_a , server_b) , number = 1) * 1000
        ms_v2 = timeit.timeit(lambda : merge_v2(server_a , server_b) , number = 1) * 1000
        
        _ , count_v1 = merge_v1(server_a , server_b)
        _ , count_v2 = merge_v2(server_a , server_b)
        
        result.append((n , ms_v1 , ms_v2 , count_v1 , count_v2))
        
    return result


def make_fake_server(rng, count, prefix):
    """Có sẵn. Máy chủ giả: count đơn, thời điểm tăng dần (mỗi đơn cách đơn trước 0 đến 2 giây)."""
    second, out = 36000, []
    for k in range(count):
        second += rng.randint(0, 2)
        out.append(("%02d:%02d:%02d" % (second // 3600, second // 60 % 60, second % 60), prefix + "%06d" % k, rng.randint(1, 3)))
    return out