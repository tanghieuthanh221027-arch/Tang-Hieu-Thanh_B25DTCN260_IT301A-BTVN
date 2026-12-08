
# Phân tích và thiết kế: sao kê MB Bank

## 1. Input / Output

| Chức năng                 | Dữ liệu nhập (kiểu)          | Kết quả in ra khi hợp lệ                        | Thông báo trong các bẫy                                                                           |
| --------------------------- | -------------------------------- | --------------------------------------------------- | ----------------------------------------------------------------------------------------------------- |
| Xem sao kê gần nhất      | k (int)                          | k giao dịch mới nhất                             | k lớn hơn số giao dịch thì in tất cả, lịch sử rỗng thì không in gì, k sai thì báo lỗi |
| Ghi giao dịch              | content (str), amount_text (str) | Mã giao dịch và số tiền vừa ghi               | Nội dung không được để trống; Số tiền phải là số nguyên khác 0 (âm là tiền ra)      |
| Quan sát dung lượng list | n (int)                          | Các mốc thay đổi dung lượng list              | Số phần tử phải là số nguyên từ 1 đến 100                                                   |
| Đo bản cũ và bản mới  | SIZES (tuple)                    | Bảng thời gian thực thi của hai thuật toán    | Không có                                                                                            |
| Thoát                      | Lựa chọn 5 (str)               | Thông báo cảm ơn và kết thúc chương trình | Lựa chọn ngoài 1–5 thì báo không hợp lệ                                                      |

## 2. Luồng chương trình

1. Khởi tạo danh sách giao dịch bằng make_txs().
2. Sử dụng vòng lặp while True để hiển thị menu.
3. Nhập lựa chọn của người dùng.
4. Nếu chọn 1: nhập k, kiểm tra dữ liệu và hiển thị các giao dịch mới nhất.
5. Nếu chọn 2: nhập nội dung và số tiền, kiểm tra dữ liệu rồi thêm giao dịch.
6. Nếu chọn 3: nhập n, kiểm tra phạm vi và hiển thị các mốc thay đổi dung lượng list.
7. Nếu chọn 4: chạy benchmark và hiển thị thời gian của hai thuật toán.
8. Nếu chọn 5: in lời cảm ơn và kết thúc vòng lặp.
9. Nếu lựa chọn không hợp lệ thì thông báo lỗi.
10. Sử dụng try...except để xử lý lỗi dữ liệu và tiếp tục hiển thị menu.

## 3. insert(0) và đọc từ cuối

Phiên bản Python, máy đo: Python 3.15.2 - 13th Gen Intel(R) Core(TM) i5-13420H , 15.710807800293 , Microsoft Windows 11 Home Single Language

| n      | insert(0) (ms) | Đọc từ cuối (ms) |
| ------ | -------------- | -------------------- |
| 20.000 | 37.87          | 0.40                 |
| 40.000 | 152.73         | 1.06                 |
| 80.000 | 708.42         | 2.09                 |

## 4. Mốc dung lượng list (n = 40)

| Số phần tử | getsizeof (byte) | Tăng thêm |
| ------------- | ---------------- | ----------- |
| 0             | 56               | 0           |
| 1             | 88               | 32          |
| 5             | 120              | 32          |
| 9             | 184              | 64          |
| 17            | 248              | 64          |
| 25            | 312              | 64          |
| 33            | 376              | 64          |

Vì sao append tính trung bình vẫn nhanh: Python cấp phát dư bộ nhớ cho list nên không phải mở rộng vùng nhớ sau mỗi lần thêm phần tử. Vì vậy, dù đôi lúc phải sao chép các tham chiếu khi mở rộng, append() vẫn có độ phức tạp trung bình khấu hao O(1).
