"""Phần 2 (AI-1): đo thời gian lấy hết n phần tử bằng ba cách cài hàng đợi."""
import timeit
from collections import deque
from ctdl import LinkedQueue


def do_goi_het(cac_n):
    """Với từng n: dựng sẵn (không tính giờ) list, LinkedQueue, deque có n phần tử; đo (ms) việc lấy hết
    từ đầu bằng pop(0), dequeue(), popleft() (mỗi cách đo 1 lần bằng timeit, number=1).
    Trả về list bộ (n, ms_list, ms_linked, ms_deque), mỗi số làm tròn 1 chữ số thập phân."""
    result = []
    
    for n in cac_n:
        data_list = list(range(n))
        data_linked = LinkedQueue()
        for i in range(n):
            data_linked.enqueue(i)
            
        data_deque = deque(range(n))
        
        def drain_list(data):
            while data :
                data.pop(0)
                    
        def drain_linked(linked):
            while linked.head is not None :
                linked.dequeue()
        
        def drain_deque(data):
            while data :
                data.popleft()
                
        # Chỉ tính thời gian lấy hết phần tử, không tính thời gian tạo hàng.
        ms_list = round(timeit.timeit(lambda: drain_list(data_list), number=1) * 1000, 1)
        ms_linked = round(timeit.timeit(lambda: drain_linked(data_linked), number=1) * 1000, 1)
        ms_deque = round(timeit.timeit(lambda: drain_deque(data_deque), number=1) * 1000, 1)
        
        result.append((n , ms_list , ms_linked , ms_deque))
    
    return result 
