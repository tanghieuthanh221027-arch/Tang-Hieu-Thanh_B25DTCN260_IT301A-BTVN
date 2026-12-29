# Phân tích và thiết kế: tra bưu gửi VNPost

## 1. Input / Output

Mỗi số hiệu gồm EE, 9 chữ số và VN. check_code bỏ khoảng trắng hai đầu và chuyển chữ thành in hoa. Khi sai định dạng ở chức năng 2, 3 hoặc 4, chương trình in “Lỗi: Số hiệu phải có dạng EE, 9 chữ số, VN”.

| Chức năng              | Dữ liệu nhập (kiểu)                                  | Kết quả in ra khi hợp lệ                                                       | Thông báo trong các bẫy                                                                                                          |
| ------------------------ | -------------------------------------------------------- | ---------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------ |
| 1. Xem kho               | Không nhập thêm                                       | In tăng dần từ vị trí 0, ví dụ 0. EE100200301VN                             | Kho rỗng thì không có dòng số hiệu.                                                                                           |
| 2. Nhận                 | Một số hiệu (str)                                     | Đã nhận EE100200400VN ở vị trí 4                                             | Lỗi: Số hiệu đã có: EE100200315VN. Mã mới nhỏ nhất chèn ở 0, lớn nhất chèn cuối.                                     |
| 3. Phát xong            | Một số hiệu (str)                                     | Đã phát EE100200301VN                                                           | Lỗi: Không có số hiệu: EE999999999VN. Kho giữ nguyên.                                                                         |
| 4. Kiểm tra hàng loạt | Chuỗi phân cách bằng khoảng trắng hoặc dấu phẩy | Có 2/3 số hiệu trong kho. Nếu thiếu, in thêm dòng Không có: EE100200301VN | Lỗi: Chưa nhập số hiệu nào nếu chỉ có dấu phẩy hoặc khoảng trắng. Một mã sai định dạng làm cả lượt báo lỗi. |
| 5. Đo so sánh          | Dùng ba kích thước có sẵn                          | In n, thời gian tra list và set (ms), bộ nhớ list và set (KB)                 | Dùng kho riêng để phép đo không làm đổi kho đang quản lý.                                                               |
| 6. Thoát                | Chuỗi "6"                                               | Ví dụ “Kho còn 8 bưu gửi. Tạm biệt!”                                      | Nếu chọn ngoài 1–6, in “Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.”                                        |

## 2. Luồng chương trình

1. Tạo Tracker từ make_codes() một lần trước vòng lặp. codes lưu các mã theo thứ tự tăng dần, code_set chứa cùng các mã.
2. In menu và đọc lựa chọn dưới dạng chuỗi.
3. Chọn 1 để duyệt codes bằng enumerate. Chọn 2 hoặc 3 để gọi add hoặc deliver. Chỉ thay đổi cả hai cấu trúc sau khi kiểm tra thành công.
4. Chọn 4 để thay dấu phẩy bằng khoảng trắng rồi tách chuỗi. Chuẩn hóa từng mã và dùng has_list để phân loại. Chỉ in kết quả sau khi cả lượt hợp lệ.
5. Chọn 5 để gọi benchmark và in từng dòng số đo. Chọn 6 để in số lượng còn lại và thoát.
6. Nếu có ValueError, main in thêm tiền tố “Lỗi: ” trước thông báo rồi quay lại menu.

## 3. has_list và deliver: giải thuật, chạy tay

### has_list

1. Tìm vị trí chèn bên trái bằng bisect_left(self.codes, code).
2. Nếu index bằng độ dài list thì trả False, kể cả khi kho rỗng.
3. Nếu index hợp lệ, trả kết quả so sánh self.codes[index] == code. Mã vắng ở giữa kho có thể cho vị trí chèn hợp lệ nhưng phần tử tại đó là mã lớn hơn.

### deliver

1. Gọi check_code để kiểm tra và chuẩn hóa số hiệu.
2. Gọi bisect_left một lần để tìm index.
3. Nếu index vượt chỉ số cuối hoặc phần tử tại index khác mã cần phát, báo ValueError. Kiểm tra giới hạn trước để tránh IndexError.
4. Xóa phần tử tại index khỏi codes, xóa mã khỏi code_set rồi trả mã vừa phát.

### Chạy tay

Mỗi ví dụ bắt đầu với 8 mã mẫu. Để dễ đọc, bảng chỉ ghi ba chữ số cuối của phần số. Thứ tự ban đầu là 301, 315, 342, 388, 410, 457, 493, 520. Cận phải không thuộc vùng đang xét.

| Mã cần tìm | Khoảng tìm | mid | Mã tại mid | Cập nhật |
| ------------- | ------------ | --: | ------------ | ---------- |
| EE100200315VN | [0, 8)       |   4 | 410          | right = 4  |
| 315           | [0, 4)       |   2 | 342          | right = 2  |
| 315           | [0, 2)       |   1 | 315          | right = 1  |
| 315           | [0, 1)       |   0 | 301          | left = 1   |
| EE100200999VN | [0, 8)       |   4 | 410          | left = 5   |
| 999           | [5, 8)       |   6 | 493          | left = 7   |
| 999           | [7, 8)       |   7 | 520          | left = 8   |

- EE100200315VN có index = 1 và mã khớp. has_list trả True. deliver xóa mã ở cả hai cấu trúc, trả EE100200315VN và kho còn 7 mã.
- EE100200999VN có index = 8 bằng len(codes). has_list trả False. deliver báo “Không có số hiệu: EE100200999VN” và kho vẫn còn 8 mã.

## 4. Số đo và Big-O

Phiên bản Python, máy đo: Python 3.15.2 trên windows 11

|      n | List nhị phân (ms) | Set (ms) | List (KB) | Set (KB) |
| -----: | -------------------: | -------: | --------: | -------: |
| 100000 |                 11.0 |      3.2 |       781 |     4096 |
| 200000 |                 16.6 |      6.3 |      1563 |     8192 |
| 400000 |                 21.4 |      7.1 |      3125 |    16384 |

Với mỗi n, dùng cùng 20.000 lượt tra ngẫu nhiên từ các mã có trong kho, hạt giống 20. Tạo kho và truy vấn trước khi đo. Mỗi thời gian là tổng của 20.000 lượt. Bộ nhớ tính bằng sys.getsizeof chia 1024, chỉ đo vùng chứa, không tính các chuỗi bên trong.

| Thao tác      | List xếp sẵn (xấu nhất) | Set (trung bình) | Tracker dùng cả hai (với chi phí băm trung bình) |
| -------------- | --------------------------- | ----------------- | ------------------------------------------------------ |
| Tra một mã   | O(log n)                    | O(1)              | Tùy phương thức được gọi                       |
| Nhận mã mới | O(n)                        | O(1)              | O(n)                                                   |
| Phát xong     | O(n)                        | O(1)              | O(n)                                                   |

Tìm kiếm nhị phân thu hẹp khoảng tìm sau mỗi lần so sánh. Chèn hoặc xóa gần đầu list phải dịch nhiều phần tử. Với m mã đầu vào, batch gọi has_list m lần nên mất O(m log n) khi n lớn. Bộ kiểm tra cũng xác nhận 60.000 lượt tra trên 300.000 mã hoàn thành trong giới hạn 2 giây.

## 5. Chọn list hay set

Với 400.000 mã, set tra nhanh hơn khoảng 3 lần nhưng vùng chứa tốn khoảng 5,2 lần bộ nhớ của list. List phù hợp khi cần in theo thứ tự, tìm mã kế tiếp hoặc tiết kiệm bộ nhớ. Set phù hợp khi nhân viên chủ yếu cần xác nhận nhanh một mã có trong kho hay không.

Đề xuất giữ cả hai cho bưu cục cần thường xuyên xem kho theo thứ tự và kiểm tra trùng khi nhận hàng. Dùng set để kiểm tra trùng, list để hiển thị và tra hàng loạt theo yêu cầu bài. Sau mỗi lần nhận hoặc phát, cần bảo đảm hai cấu trúc vẫn chứa cùng các mã.
