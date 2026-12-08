
# Phân tích và thiết kế: minigame Shopee

## 1. Input / Output

| Chức năng                  | Dữ liệu nhập (kiểu)     | Kết quả in ra khi hợp lệ                             | Thông báo trong các bẫy                        |
| ---------------------------- | --------------------------- | -------------------------------------------------------- | -------------------------------------------------- |
| Ghi lượt tham gia          | text (str)                  | Mã người dùng và tổng số lượt                   | Mã người dùng phải là số từ 0 đến 999999 |
| Danh sách người chơi     | Giải pháp 1 hoặc 2 (str) | Danh sách mã không trùng và tổng số người chơi | Lựa chọn không hợp lệ                         |
| Số lượt của một người | Mã người dùng (str)     | Mã người dùng và số lượt tham gia                | Mã người dùng phải là số từ 0 đến 999999 |
| Đo so sánh hai giải pháp | SIZES (tuple)               | Bảng thời gian thực thi của hai giải pháp          | Không có                                         |
| Thoát                       | Lựa chọn 5 (str)          | Thông báo kết thúc chương trình                   | Lựa chọn ngoài 1–5 thì báo không hợp lệ   |

## 2. Luồng chương trình

1. Khởi tạo danh sách lượt tham gia bằng make_turns().
2. Hiển thị menu và nhập lựa chọn.
3. Nếu chọn 1: kiểm tra mã người dùng và ghi lượt tham gia.
4. Nếu chọn 2: chọn giải pháp và hiển thị danh sách người chơi không trùng lặp.
5. Nếu chọn 3: nhập mã người dùng và đếm số lượt tham gia.
6. Nếu chọn 4: chạy benchmark và hiển thị kết quả so sánh.
7. Nếu chọn 5: kết thúc chương trình.
8. Nếu dữ liệu không hợp lệ thì thông báo lỗi và quay lại menu.

## 3. Hai giải pháp

### Giải pháp 1 : Khởi tạo danh sách kết quả rỗng, duyệt từng mã trong turns. Sử dụng not in để kiểm tra mã đã tồn tại trong danh sách kết quả hay chưa. Nếu chưa tồn tại thì thêm vào bằng append()

### Giải pháp 2: Khởi tạo danh sách seen gồm 1.000.000 giá trị False. Duyệt từng mã trong turns, sử dụng mã người dùng làm chỉ số truy cập seen. Nếu seen[turn] là False thì đánh dấu True và thêm mã vào danh sách kết quả.

## 4. So sánh

| Tiêu chí                 | Giải pháp 1                       | Giải pháp 2                                       |
| -------------------------- | ----------------------------------- | --------------------------------------------------- |
| Tốc độ (Big-O, số đo) | O(n²), chậm khi dữ liệu lớn    | O(n + M), nhanh khi dữ liệu lớn                  |
| Bộ nhớ phụ (getsizeof)  | O(1), không cần mảng đánh dấu | O(M), khoảng 8 MB trên Python 64-bit thông dụng |
| Độ dễ đọc             | Đơn giản, dễ hiểu              | Cần hiểu kỹ thuật đánh dấu                   |
| Dễ bảo trì              | Không phụ thuộc phạm vi mã     | Phụ thuộc vào MAX_ID                             |
| Phù hợp đợt 12.12      | Không phù hợp                    | Phù hợp                                           |

Phiên bản Python, máy đo: Python 3.15.2 - 13th Gen Intel(R) Core(TM) i5-13420H , 15.710807800293 , Microsoft Windows 11 Home Single Language

| n     | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
| ----- | ------------------ | ------------------ |
| 2.000 | 14.55              | 3.10               |
| 4.000 | 22.06              | 2.39               |
| 8.000 | 81.15              | 2.78               |

Lựa chọn và lý do: Chọn giải pháp 2 vì truy cập trực tiếp theo chỉ số giúp kiểm tra trùng lặp với thời gian O(1). Mặc dù tốn thêm bộ nhớ, giải pháp này xử lý dữ liệu lớn nhanh hơn và phù hợp với đợt 12.12
