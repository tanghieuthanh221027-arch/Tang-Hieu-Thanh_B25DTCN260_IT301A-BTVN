"""Hàng chờ pha chế của The Coffee House: xếp theo giờ đặt, phục vụ đơn sớm nhất, đo hai cách xếp."""
import random
import sys
import timeit


def make_orders():
    """Có sẵn. Dữ liệu mẫu: list đơn (mã, giờ đặt HH:MM, món) theo thứ tự máy nhận đơn."""
    return [("CH101", "08:05", "Cà phê sữa đá"), ("CH102", "08:07", "Trà đào"), ("CH104", "08:06", "Bạc xỉu"),
            ("CH103", "08:07", "Latte"), ("CH105", "08:10", "Cold brew")]


def check_time(text):
    """Giờ HH:MM từ 07:00 đến 22:00; trả chuỗi đã bỏ khoảng trắng."""
    time = text.strip()
    
    if len(time) != 5 or time[2] != ":":
        raise ValueError("Giờ đặt phải có dạng HH:MM từ 07:00 đến 22:00")
    
    hour_text = time[:2]
    minute_text= time[3:]
        
    if not hour_text.isdigit() or not minute_text.isdigit():
        raise ValueError("Giờ đặt phải có dạng HH:MM từ 07:00 đến 22:00")
    
    hour = int(hour_text)
    minute = int(minute_text)
    
    if not 0 <= minute <= 59:
        raise ValueError("Giờ đặt phải có dạng HH:MM từ 07:00 đến 22:00")
        
    total_minutes = hour * 60 + minute
    
    if not 420 <= total_minutes <= 1320 :
        raise ValueError("Giờ đặt phải có dạng HH:MM từ 07:00 đến 22:00")
    
    return time


def add_order(orders, code, time_text, drink):
    """Nhận đơn mới vào cuối; mã CH + 3 chữ số, không trùng; trả mã."""
    code = code.strip().upper()
    drink = drink.strip()
    
    if len(code) != 5 or not code.startswith("CH") or not code[2:].isdigit():
        raise ValueError("Mã đơn phải có dạng CH và 3 chữ số")
    
    for order in orders :
        if order[0] == code :
            raise ValueError(f"Mã đơn đã có: {code}")

    time = check_time(time_text)
    
    if drink == "":
        raise ValueError("Tên món không được để trống")
    
    orders.append((code , time , drink))
    
    return code
    
    
def insertion_view(orders):
    """List MỚI theo giờ đặt tăng dần, cùng giờ theo mã; Insertion sort; không sửa orders."""
    result = orders.copy()
    n = len(result)

    for i in range(1, n):
        key = result[i]
        j = i - 1
        
        while j >= 0:
            if result[j][1] > key[1] or (result[j][1] == key[1] and result[j][0] > key[0]):
                result[j+1] = result[j]            
                j -= 1
            else : 
                break
            
        result[j + 1] = key
        
    return result
        
        
def selection_view(orders):
    """Cùng kết quả với insertion_view nhưng bằng Selection sort (để đo so sánh)."""
    result = orders.copy()
    n = len(result)
    
    for i in range(n - 1):
        min_index = i
        for j in range(i + 1 , n):
            if result[j][1] < result[min_index][1] or (result[j][1] == result[min_index][1] and result[j][0] < result[min_index][0]):
                min_index = j
                
        result[i] , result[min_index] = result[min_index] , result[i]
            
    return result


def serve(orders):
    """Lấy ra đơn sớm nhất (theo insertion_view) khỏi hàng chờ; trả đơn đó."""
    if not orders :
        raise ValueError("Không có đơn chờ")
    
    result = insertion_view(orders)
    order = result[0]
    orders.remove(order)
    
    return order


def bench(size):
    """(size, ms Insertion, ms Selection, số byte của list chép) trên hàng chờ gần xếp xong: đã xếp rồi chen 5 đơn muộn ở đầu."""
    orders = []
    late = min(5 , size)
    
    for i in range(size):
        time = "08:00" if i < size - late else "08:30"
        orders.append((f"CH{i:05d}", time, "Cà phê"))
        
    orders = orders[size - late:] + orders[:size - late]
    ms_insertion = timeit.timeit(lambda: insertion_view(orders), number=1) * 1000
    ms_selection = timeit.timeit(lambda: selection_view(orders), number=1) * 1000
    byte_copy = sys.getsizeof(orders.copy())
    return size, ms_insertion, ms_selection, byte_copy