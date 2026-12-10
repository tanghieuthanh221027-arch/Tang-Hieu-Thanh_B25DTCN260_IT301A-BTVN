# Phân tích và thiết kế: lệnh chờ Agribank

## 1. Input / Output

| Chức năng            | Dữ liệu nhập (kiểu)               | Kết quả in ra khi hợp lệ                      | Thông báo trong các bẫy                                     |
| ---------------------- | ------------------------------------- | ------------------------------------------------- | --------------------------------------------------------------- |
| Xem lệnh chờ         | Không có                            | Danh sách lệnh, số lượng và tổng tiền     | Danh sách rỗng thì tổng số lệnh và số tiền bằng 0     |
| Nhập lệnh            | account_text (str), amount_text (str) | Mã lệnh, số tiền và số lệnh đang chờ     | Số tài khoản hoặc số tiền không hợp lệ                 |
| Xử lý lệnh          | k_text (str)                          | Các lệnh đã xử lý và số lệnh còn lại   | k không phải số nguyên dương hoặc không còn lệnh chờ |
| Đo so sánh với list | SIZES (tuple)                         | Bảng thời gian và bộ nhớ của hai cấu trúc | Không tính thời gian khởi tạo dữ liệu                    |
| Thoát                 | Lựa chọn 5 (str)                    | Thông báo kết thúc chương trình            | Lựa chọn ngoài phạm vi menu thì báo lỗi                  |

## 2. Luồng chương trình

1. Khởi tạo danh sách lệnh bằng make_line().
2. Hiển thị menu và nhập lựa chọn.
3. Nếu chọn 1: duyệt danh sách và tính tổng tiền đang chờ.
4. Nếu chọn 2: kiểm tra dữ liệu, sinh mã lệnh và thêm vào cuối danh sách.
5. Nếu chọn 3: kiểm tra k và xử lý tối đa k lệnh theo thứ tự FIFO.
6. Nếu chọn 4: đo thời gian thực thi và bộ nhớ của hai cấu trúc dữ liệu.
7. Nếu chọn 5: kết thúc chương trình.
8. Nếu dữ liệu không hợp lệ thì thông báo lỗi và quay lại menu.

## 3. Thời gian

| Thao tác                    | list   | Danh sách liên kết | Lý do                                                                                               |
| ---------------------------- | ------ | --------------------- | ---------------------------------------------------------------------------------------------------- |
| Lấy một phần tử ở đầu | O(n)   | O(1)                  | List phải dịch chuyển các tham chiếu còn lại, danh sách liên kết chỉ cần cập nhật head |
| Lấy hết n phần tử        | O(n²) | O(n)                  | List phải dịch chuyển nhiều lần, danh sách liên kết chỉ thực hiện n lần xóa đầu       |

Phiên bản Python, máy đo: Python 3.15.2 - 13th Gen Intel(R) Core(TM) i5-13420H , 15.710807800293 , Microsoft Windows 11 Home Single Language

| n      | pop(0) (ms) | remove_first (ms) |
| ------ | ----------- | ----------------- |
| 10.000 | 5.8         | 1.0               |
| 20.000 | 24.9        | 1.4               |
| 40.000 | 94.2        | 3.1               |

## 4. Bộ nhớ

Bộ nhớ mỗi ô list: 8 byte.

Bộ nhớ mỗi node: 152 byte.

## 5. Kết luận

Lựa chọn danh sách liên kết đơn cho hệ thống Agribank vì thao tác thêm cuối và xóa đầu đều có độ phức tạp O(1). Mặc dù tốn nhiều bộ nhớ hơn list, danh sách liên kết có hiệu năng tốt hơn khi xử lý số lượng lớn lệnh theo nguyên tắc FIFO
