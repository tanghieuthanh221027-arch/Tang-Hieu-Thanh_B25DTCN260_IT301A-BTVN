# Phân tích và thiết kế: quầy thu ngân Co.opmart

## 1. Input / Output

| Chức năng       | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ                    | Thông báo trong các bẫy                                     |
| ----------------- | ----------------------- | ----------------------------------------------- | --------------------------------------------------------------- |
| Xem hai quầy     | Không có              | Danh sách khách tại hai quầy                | Quầy rỗng hiển thị None                                     |
| Khách vào quầy | lane_text (str)         | Số thứ tự khách vừa được cấp           | Quầy phải là 1 hoặc 2                                       |
| Đóng quầy 2    | method (str)            | Số khách đã chuyển sang quầy 1            | Lựa chọn không hợp lệ; quầy 2 rỗng thì chuyển 0 khách |
| Phục vụ khách  | lane_text (str)         | Số thứ tự khách được phục vụ           | Quầy phải là 1 hoặc 2; Quầy không có khách              |
| Đo so sánh      | SIZES (tuple)           | Bảng thời gian thực thi của hai giải pháp | Không tính thời gian khởi tạo dữ liệu                    |
| Thoát            | Lựa chọn 6 (str)      | Thông báo kết thúc                          | Lựa chọn ngoài 1–6 thì báo không hợp lệ                |

## 2. Luồng chương trình

1. Khởi tạo hai quầy bằng make_store().
2. Hiển thị menu và nhập lựa chọn.
3. Nếu chọn 1: hiển thị danh sách khách tại hai quầy.
4. Nếu chọn 2: kiểm tra quầy, cấp số thứ tự và thêm khách vào cuối quầy.
5. Nếu chọn 3: chọn giải pháp và chuyển toàn bộ khách từ quầy 2 sang quầy 1.
6. Nếu chọn 4: kiểm tra quầy và phục vụ khách đầu tiên.
7. Nếu chọn 5: đo và hiển thị thời gian thực thi của hai giải pháp.
8. Nếu chọn 6: kết thúc chương trình.
9. Nếu dữ liệu không hợp lệ thì thông báo lỗi và quay lại menu.

## 3. Hai giải pháp

### Giải pháp 1 : Lấy từng node ở đầu quầy 2, duyệt quầy 1 từ head để tìm vị trí thích hợp rồi chèn node vào đúng vị trí. Sau mỗi lần chèn, cập nhật head hoặc tail nếu cần

### Giải pháp 2 : Sử dụng hai con trỏ current_a và current_b để duyệt hai danh sách. So sánh giá trị tại hai con trỏ, chọn node có số nhỏ hơn và nối vào cuối chuỗi kết quả. Tiếp tục cho đến khi cả hai danh sách được duyệt hết.

## 4. So sánh

| Tiêu chí                    | Giải pháp 1                                       | Giải pháp 2                           |
| ----------------------------- | --------------------------------------------------- | --------------------------------------- |
| Tốc độ (Big-O, số đo)    | O(mn + m²), chậm với dữ liệu lớn              | O(n + m), nhanh hơn rõ rệt           |
| Bộ nhớ phụ                 | O(1)                                                | O(1)                                    |
| Độ dễ đọc                | Dễ hiểu, chèn từng node                         | Cần hiểu cách sử dụng hai con trỏ |
| Dễ bảo trì                 | Dễ triển khai nhưng phải tìm kiếm nhiều lần | Cần chú ý cập nhật liên kết      |
| Phù hợp ngày đông khách | Không phù hợp                                    | Phù hợp                               |

Phiên bản Python, máy đo: Python 3.15.2 - 13th Gen Intel(R) Core(TM) i5-13420H , 15.710807800293 , Microsoft Windows 11 Home Single Language

| n | pop(0) (ms) | remove_first (ms) |
| - | ----------- | ----------------- |

| n     | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
| ----- | ------------------ | ------------------ |
| 500   | 8.56               | 0.06               |
| 1.000 | 20.58              | 0.07               |
| 2.000 | 64.87              | 0.14               |

Lựa chọn và lý do: Chọn giải pháp 2 vì chỉ cần duyệt mỗi node một lần, có độ phức tạp O(n + m), không tạo node mới và không tốn thêm bộ nhớ đáng kể. Giải pháp này phù hợp khi siêu thị có số lượng khách lớn.
