"""Tra số hiệu bưu gửi EMS của Bưu điện Việt Nam (VNPost): list xếp sẵn + tìm kiếm nhị phân và set; đo thời gian, bộ nhớ."""
from bisect import bisect_left
import random
import sys
import timeit


def make_codes():
    """Có sẵn. Dữ liệu mẫu: các số hiệu đang lưu kho, đã xếp tăng dần."""
    return ["EE100200301VN", "EE100200315VN", "EE100200342VN", "EE100200388VN", "EE100200410VN",
            "EE100200457VN", "EE100200493VN", "EE100200520VN"]


def check_code(text):
    """Số hiệu dạng EE + 9 chữ số + VN (không phân biệt hoa thường); trả chuỗi viết hoa."""
    code = text.strip().upper()

    if len(code) != 13 or not code[2:11].isdigit() or not code.startswith("EE") or not code.endswith("VN"):
        raise ValueError("Lỗi: Số hiệu phải có dạng EE, 9 chữ số, VN")
    
    return code      


class Tracker:
    """Kho bưu gửi: codes là list luôn xếp tăng dần, code_set là set cùng nội dung (hai cấu trúc luôn khớp)."""

    def __init__(self, codes=()):
        self.codes = sorted(codes)
        self.code_set = set(self.codes)

    def has_list(self, code):
        """Có số hiệu trong list không: tìm vị trí bằng bisect rồi so một phần tử; không dùng in trên list."""
        index = bisect_left(self.codes , code)
        
        return index < len(self.codes) and self.codes[index] == code
    
    def has_set(self, code):
        """Có số hiệu trong set không."""
        return code in self.code_set

    def add(self, text):
        """Nhận bưu gửi vào kho; trả (số hiệu, vị trí trong list)."""
        code = check_code(text)
        
        if self.has_set(code):
            raise ValueError(f"Lỗi: Số hiệu đã có: {code}")
        
        index = bisect_left(self.codes , code)
        
        self.codes.insert(index , code)
        
        self.code_set.add(code)
        return (code , index)

    def deliver(self, text):
        """Phát xong: bỏ số hiệu khỏi cả list và set; trả số hiệu."""
        code = check_code(text)
        
        index = bisect_left(self.codes , code)
        
        if index >= len(self.codes) or self.codes[index] != code :
            raise ValueError(f"Không có số hiệu: {code}")
        
        del self.codes[index]
        self.code_set.remove(code)
        return code

    def batch(self, text):
        """Kiểm tra nhiều số hiệu (cách nhau bởi khoảng trắng hoặc dấu phẩy); trả (list có, list không có) theo thứ tự nhập."""
        codes = text.replace(",", " ").split()
        
        if not codes:
            raise ValueError("Chưa nhập số hiệu nào")
        
        found = []
        missing = []
        
        for item in codes:
            code = check_code(item)
            
            if self.has_list(code):
                found.append(code)
            else :
                missing.append(code)
                
        return(found , missing)
    

def benchmark(sizes=(100000, 200000, 400000), queries=20000):
    """Mỗi n một dòng (n, ms list nhị phân, ms set, KB list, KB set) cho cùng queries số hiệu ngẫu nhiên; hạt giống 20."""
    result = []
    
    rng = random.Random(20)
    
    for n in sizes:
        codes = []
        for i in range(n):
            code = f"EE{i:09d}VN"
            codes.append(code)
            
        tracker = Tracker(codes)
        
        search_codes = []

        for _ in range(queries):
            number = rng.randint(0, n - 1)
            
            search_code = f'EE{number:09d}VN'
            
            search_codes.append(search_code)
            
        def search_list():
            for search_code in search_codes:
                tracker.has_list(search_code)

        def search_set():
            for search_code in search_codes:
                tracker.has_set(search_code)
                
        ms_binary_list = timeit.timeit(lambda : search_list() , number= 1) * 1000
        ms_set = timeit.timeit(lambda : search_set() , number= 1) * 1000
        
        kb_list = sys.getsizeof(tracker.codes) / 1024
        kb_set = sys.getsizeof(tracker.code_set) / 1024
        
        result.append((n , ms_binary_list , ms_set , kb_list , kb_set))
        
    return result
