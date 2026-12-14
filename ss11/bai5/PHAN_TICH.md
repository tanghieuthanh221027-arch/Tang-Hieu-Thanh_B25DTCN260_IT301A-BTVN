
# Phân tích và thiết kế: hàng đợi thanh toán MoMo

## 1. Input / Output

| Chức năng                   | Dữ liệu nhập (kiểu)             | Kết quả in ra khi hợp lệ                                             | Thông báo trong các bẫy                                                                                                                |
| ----------------------------- | ----------------------------------- | ------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------ |
| Xem hàng đợi               | Không có                          | Mã yêu cầu, số điện thoại, số tiền và số yêu cầu đang chờ | Hàng đợi rỗng: Đang chờ: 0 yêu cầu                                                                                                 |
| Gửi yêu cầu                | phone_text (str), amount_text (str) | Mã yêu cầu vừa được cấp và số tiền                            | Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0; Lỗi: Số tiền phải là số nguyên từ 1.000 đến 50.000.000       |
| Xử lý yêu cầu             | k_text (str)                        | Danh sách yêu cầu đã xử lý theo FIFO                              | Lỗi: Số yêu cầu phải là số nguyên dương; Lỗi: Không có yêu cầu đang chờ. Nếu k lớn hơn số yêu cầu thì xử lý hết |
| Đo ba cách cài hàng đợi | SIZES (tuple)                       | Bảng thời gian và bộ nhớ của các cấu trúc dữ liệu             | Không tính thời gian khởi tạo hàng đợi, bộ nhớ được đo trực tiếp trên máy                                                |
| Thoát                        | Lựa chọn 5 (str)                  | MoMo cảm ơn bạn!                                                      | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.                                                                             |

## 2. Luồng chương trình

1. Khởi tạo hàng đợi gồm 4 yêu cầu mẫu bằng make_queue().
2. Hiển thị menu và nhập lựa chọn từ người dùng.
3. Nếu chọn 1: duyệt và hiển thị các yêu cầu đang chờ.
4. Nếu chọn 2: kiểm tra số điện thoại và số tiền, cấp mã yêu cầu mới rồi thêm vào cuối hàng đợi bằng append().
5. Nếu chọn 3: kiểm tra k và hàng đợi, xác định số yêu cầu cần xử lý bằng min(k, len(queue.requests)), sau đó lấy từng yêu cầu bằng popleft().
6. Nếu chọn 4: khởi tạo ba cấu trúc dữ liệu, đo thời gian lấy hết phần tử và đo bộ nhớ của list và deque.
7. Nếu chọn 5: kết thúc chương trình.
8. Nếu lựa chọn hoặc dữ liệu không hợp lệ thì thông báo lỗi và quay lại menu.

## 3. Thời gian

| Cách         | Lấy một phần tử (Big-O) | Lấy hết n phần tử (Big-O) |
| ------------- | --------------------------- | ----------------------------- |
| list.pop(0)   | O(n)                        | O(n²)                        |
| LinkedQueue   | O(1)                        | O(n)                          |
| deque.popleft | O(1)                        | O(n)                          |

Phiên bản Python, máy đo: Python 3.15.2 - 13th Gen Intel(R) Core(TM) i5-13420H , 15.710807800293 , Microsoft Windows 11 Home Single Language

| n      | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms) |
| ------ | ---------------- | ---------------- | ---------- |
| 20.000 | 26.8             | 1.4              | 0.4        |
| 40.000 | 101.4            | 3.3              | 1.5        |
| 80.000 | 359.7            | 7.5              | 2.0        |

## 4. Bộ nhớ

Bộ nhớ khi chứa 80.000 phần tử:

| Cấu trúc dữ liệu | Bộ nhớ (byte) |
| -------------------- | --------------- |
| List                 | 640.056         |
| Deque                | 660.624         |
| Chênh lệch         | 20.568          |

## 5. Kết luận

Lựa chọn deque để triển khai hệ thống hàng đợi thanh toán MoMo vì đảm bảo nguyên tắc FIFO, có độ phức tạp O(1) khi thêm cuối và lấy đầu hàng đợi, đồng thời có hiệu năng thực tế tốt hơn list và LinkedQueue trong số liệu mẫu.

Mặc dù deque sử dụng nhiều bộ nhớ hơn list một lượng nhỏ trong lần đo mẫu, cấu trúc này phù hợp hơn khi hệ thống phải xử lý hàng chục nghìn yêu cầu thanh toán vào giờ cao điểm. Việc sử dụng thư viện collections có sẵn cũng giúp giảm công sức triển khai, hạn chế lỗi và dễ bảo trì
