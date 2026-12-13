# Phân tích và thiết kế: kiểm tra thẻ định dạng

## 1. Input / Output

| Hàm               | Đầu vào (kiểu dữ liệu)   | Trả về khi hợp lệ | Trả về trong các bẫy                                                        |
| ------------------ | ------------------------------ | --------------------- | ------------------------------------------------------------------------------- |
| `check_tags`     | text (str): mô tả sản phẩm | None                  | Chuỗi thông báo lỗi đầu tiên, gồm tên thẻ, vị trí và nguyên nhân |
| `review_message` | text (str): mô tả sản phẩm | Hợp lệ (n thẻ).    | Từ chối: kèm thông báo lỗi từ check_tags                                 |

## 2. Ngăn xếp lưu gì; chạy tay

| Thẻ (vị trí) | Ngăn xếp sau thẻ                      |
| --------------- | ---------------------------------------- |
| Ban đầu       | []                                       |
| < b > (0)       | [('b' ,  0)]                            |
| < i > (8)       | [('b', 0), ('i', 8)]                     |
| < / b > (14)    | [('b', 0), ('i', 8)] — phát hiện lỗi |
| < / i > (18)    | Không xử lý vì hàm đã kết thúc  |

## 3. Ba kiểu sai và ba thông báo

| Kiểu sai                     | Ví dụ dấu ngoặc | Nguyên nhân                                        |
| ----------------------------- | ------------------- | ---------------------------------------------------- |
| Đóng không đúng thứ tự | `([)]`            | Phần tử đóng không khớp với đỉnh ngăn xếp |
| Thừa dấu đóng             | `())`             | Gặp phần tử đóng khi ngăn xếp rỗng           |
| Thiếu dấu đóng            | `([`              | Ngăn xếp vẫn còn phần tử sau khi duyệt hết   |

## 4. Thẻ chưa đóng: báo thẻ nào

Khi còn nhiều thẻ chưa đóng, cần báo thẻ được mở sau cùng vì theo nguyên tắc LIFO, thẻ này phải được đóng đầu tiên.

## 5. Bộ dữ liệu thử

## 6. Độ phức tạp

| Thao tác                               | Độ phức tạp thời gian            |
| --------------------------------------- | ------------------------------------- |
| Tách thẻ bằng find_tags()            | O(n²) trong trường hợp xấu nhất |
| Duyệt danh sách thẻ                  | O(t), chưa tính xử lý tên thẻ   |
| Thêm phần tử vào Stack              | O(1) khấu hao                        |
| Lấy phần tử ở đỉnh Stack          | O(1)                                  |
| Xóa phần tử ở đỉnh Stack          | O(1)                                  |
| Chuẩn hóa và so sánh tên các thẻ | O(n) tổng cộng                      |
