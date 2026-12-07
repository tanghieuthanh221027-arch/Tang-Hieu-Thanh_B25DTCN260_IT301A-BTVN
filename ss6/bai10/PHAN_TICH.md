
# Phân tích và thiết kế: hàng chờ đơn ở bếp trung tâm

## 1. Input / Output

| Thao tác                                            | Đầu vào        | Trả về khi hợp lệ                                                | Trả về trong các bẫy                                                                                       |
| ---------------------------------------------------- | ----------------- | -------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------- |
| `KitchenQueue(capacity)`                           | int               | khởi tạo đối tượng hàng đợi                       | Báo ValueError nếu capacity không hợp lệ                                                           |
| `enqueue(code)`                                    | Mã đơn hàng | True                                                                 | Hàng đầy trả False                                                                                     |
| `dequeue()`                                        | Không có       | Mã đơn đầu hàng                                            | Hàng rỗng trả None                                                                                      |
| `peek()`, `size()`, `is_full()`, `to_list()` | Không có       | Mã đơn đầu hàng<br /> int<br />bool<br />list đơn hàng | Hàng rỗng trả None <br />Hàng rỗng trả 0<br />Hàng đầy trả True<br />Hàng rỗng trả [] |

## 2. Thông tin cần lưu thêm; vùng lưu trữ qua từng bước của bẫy 2

| Bước        | _data                | Đầu hàng | Số đơn |
| ------------- | -------------------- | ----------- | --------- |
| Khởi tạo | [None , None , None] | 0           | 0         |
| Thêm GF1     | [GF1 , None , None]  | 0           | 1         |
| Lấy GF1    | [None , GF2 , GF3]   | 1           | 2         |
| Thêm GF4     | [GF4 , None , GF3]   | 2           | 2         |

## 3. Công thức ô ghi và ô đầu hàng

Ô ghi đơn hàng : index = (self._front + self._size) % self._capacity
Ô đầu hàng : self._front = (self._front + 1) % self._capacity

## 4. So với list và pop(0)

| Tiêu chí              | List sử dụng pop(0) | Circular Queue |
| ----------------------- | --------------------- | -------------- |
| Thêm đơn             | O(1) khấu hao        | O(1)           |
| Lấy đơn              | O(n)                  | O(1)           |
| Dịch chuyển phần tử | Có                   | Không         |
| Sức chứa              | Có thể thay đổi   | Cố định     |

## 5. Bộ dữ liệu thử

| Dữ liệu                                                 | Kết quả mong đợi | Kết quả chạy thật |
| --------------------------------------------------------- | -------------------- | --------------------- |
| Sức chứa 3, thêm A, B, C rồi lấy một đơn          | A                    | A                     |
| Sức chứa 2, thêm A, B, C                               | True , True , False  | True , True , False   |
| Hàng rỗng, gọi dequeue(),peek(),to_list()              | None , None , []     | None , None , []      |
| Sức chứa 3, thêm A, B, C, lấy 2 đơn rồi thêm D, E | ['C' , 'D' , 'E']    | ['C' , 'D' , 'E']     |
| Sức chứa 1, thêm A, lấy A rồi thêm B                | ['B']                | ['B']                 |
| Khởi tạo sức chứa bằng 0                             | ValueError           | ValueError            |

## 6. Độ phức tạp

| Thao tác | Thời gian  | Bộ nhớ phụ |
| --------- | ----------- | ------------- |
| init()    | O(capacity) | O(1)          |
| enqueue() | O(1)        | O(1)          |
| dequeue() | O(1)        | O(1)          |
| peek()    | O(1)        | O(1)          |
| size()    | O(1)        | O(1)          |
| is_full() | O(1)        | O(1)          |
| to_list   | O(n)        | O(n)          |
