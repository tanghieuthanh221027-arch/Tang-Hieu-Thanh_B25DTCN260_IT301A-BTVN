"""Nghiệp vụ lệnh chuyển tiền chờ xử lý tại Agribank.

Lệnh là tuple (mã lệnh, số tài khoản nhận, số tiền). Lệnh được xử lý theo thứ tự nhập: lấy ở head, nhập ở tail.
Danh sách lệnh là danh sách liên kết đơn có head, tail, size. Không dùng list Python để lưu danh sách lệnh.
"""
import sys
import timeit


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class OrderLine:
    """Danh sách liên kết đơn có head, tail, size; issued là số lệnh đã cấp mã."""

    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0
        self.issued = 0

    def add_last(self, value):
        """Thêm value sau tail, tăng size."""
        new_node = Node(value)
        
        if self.head is None :
            self.head = self.tail = new_node
            
        else :
            self.tail.next = new_node
            self.tail = new_node
        self.size += 1 
        

    def remove_first(self):
        """Lấy và trả về giá trị ở head, giảm size; rỗng báo IndexError("danh sách rỗng, không có phần tử để lấy")."""
        if self.head is None :
            raise IndexError("Danh sách rỗng , không có phần tử để lấy")
        
        value = self.head.value
        self.head = self.head.next
        
        if self.head is None:
            self.tail = None
            
        self.size -= 1
        
        return value

def money(value):
    """Có sẵn. 2500000 -> "2.500.000đ"."""
    return f"{value:,}".replace(",", ".") + "đ"


def submit(line, account_text, amount_text):
    """Nhập lệnh: tài khoản đủ 13 chữ số, số tiền là số nguyên 10.000 đến 500.000.000. Mã lệnh "LC" + số lệnh đã cấp (4 chữ số).
    Lỗi: "Số tài khoản phải gồm 13 chữ số", "Số tiền phải là số nguyên từ 10.000 đến 500.000.000". Trả về lệnh vừa nhập."""
    account_text = account_text.strip()
    
    if len(account_text) != 13 or not account_text.isdigit():
        raise ValueError("Số tài khoản phải gồm 13 chữ số")
    
    try:
        amount = int(amount_text)
        
    except ValueError:
        raise ValueError('Số tiền phải là số nguyên từ 10.000 đến 500.000.000')
    
    if not 10000 <= amount <= 500000000:
        raise ValueError('Số tiền phải là số nguyên từ 10.000 đến 500.000.000')
    
    line.issued += 1 
    
    code = f'LC{line.issued:04d}'

    value = (code , account_text , amount)
    
    line.add_last(value)
    return value
    

def make_line():
    """Có sẵn. Danh sách mẫu 4 lệnh."""
    line = OrderLine()
    for account, amount in [("1500201234567", "2500000"), ("3100205551234", "15000000"),
                            ("1500209876543", "750000"), ("5400201112223", "120000000")]:
        submit(line, account, amount)
    return line


def pending_total(line):
    """Tổng số tiền các lệnh đang chờ, duyệt từ head."""
    total = 0 
    
    current = line.head
    
    while current is not None :
        money = current.value[2]
        total += money
        
        current = current.next
        
    return total


def process(line, k_text):
    """Xử lý tối đa k lệnh (k nguyên dương) theo thứ tự, trả về list lệnh đã xử lý.
    Lỗi: "Số lệnh phải là số nguyên dương"; không còn lệnh: "Không có lệnh chờ xử lý"."""
    try :
        k = int(k_text)
        
    except ValueError:
        raise ValueError("Số lệnh phải là số nguyên dương")
    
    if k <= 0:
        raise ValueError("Số lệnh phải là số nguyên dương")
    
    if line.head is None :
        raise ValueError("Không có lệnh chờ xử lý")

    count = min(k , line.size)
    
    result = []
    
    for _ in range(count):
        value = line.remove_first()
        
        result.append(value)
        
    return result
        


def bench_drain(sizes, number=1):
    """Với từng n: dựng sẵn list và OrderLine n phần tử (không tính giờ), đo (ms) lấy hết từ đầu bằng pop(0) và bằng remove_first.
    Trả về list bộ (n, ms list, ms danh sách liên kết)."""
    result = []
    
    def drain_list(data):
        while data :
            data.pop(0)
    
    def drain_linked(line):
        while line.head is not None :
            line.remove_first()
    
    for n in sizes :
        total_list = 0
        total_linked = 0
        
        for _ in range(number):
            data = list(range(n))

            line = OrderLine()
            
            for i in range(n) :
                line.add_last(i)
                
            total_list += timeit.timeit(lambda : drain_list(data) , number= 1)
            total_linked += timeit.timeit(lambda : drain_linked(line) , number= 1)
            
        ms_list = total_list / number * 1000
        ms_linked = total_linked / number * 1000
            
        result.append((n , ms_list , ms_linked))
            
    return result 

def memory_per_item():
    """Byte cho mỗi phần tử: list = (getsizeof([0] * 1000) - getsizeof([])) / 1000; node = getsizeof(Node(0)) + getsizeof(Node(0).__dict__).
    Không tính bộ nhớ của chính giá trị. Trả về (byte mỗi ô list, byte mỗi node)."""
    empty_size = sys.getsizeof([])
    full_size = sys.getsizeof([0] * 1000)
    
    byte_list = (full_size - empty_size) / 1000

    node = Node(0)

    byte_node = sys.getsizeof(node) + sys.getsizeof(node.__dict__)

    return (byte_list, byte_node)