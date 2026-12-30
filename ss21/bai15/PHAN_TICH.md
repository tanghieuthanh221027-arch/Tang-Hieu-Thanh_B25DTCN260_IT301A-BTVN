# Phản biện mã do AI viết: gộp danh sách khách của hai đại lý

## 1. Bộ dữ liệu thử

Mỗi dòng ghi hai danh sách đầu vào theo thứ tự đại lý thứ nhất và thứ hai. Kết quả có dạng (danh sách gộp, số khách chung). Các mã trong dấu nháy được giữ nguyên khoảng trắng để thấy sự khác biệt.

| STT | Dữ liệu                                   | Kết quả đúng (dự đoán trước) | Kết quả mã AI            | Lỗi nào lộ ra                                                    | Sau khi sửa         |
| --- | ------------------------------------------- | ------------------------------------- | --------------------------- | ------------------------------------------------------------------- | -------------------- |
| 1   | `[" kh01 "]` và `["KH01"]`             | (['KH01'], 1)                         | `([' kh01 ', 'KH01'], 0)` | Chưa chuẩn hóa                                                   | (['KH01'], 1)        |
| 2   | ['KH02'] và ['kh02']                       | (['KH02'], 1)                         | (['KH02', 'kh02'], 0)       | Phân biệt hoa thường                                            | (['KH02'], 1)        |
| 3   | ['KH03', 'KH03'] và ['KH03']               | (['KH03'], 1)                         | (['KH03'], 2)               | Đếm hai lần cùng một khách                                    | (['KH03'], 1)        |
| 4   | ['KH04'] và ['KH04', 'KH04']               | (['KH04'], 1)                         | (['KH04'], 1)               | Lặp riêng bên thứ hai vẫn đúng                               | (['KH04'], 1)        |
| 5   | ['B', 'A', 'B'] và ['C', 'A']              | (['B', 'A', 'C'], 1)                  | (['B', 'A', 'C'], 1)        | B lặp nhưng không có bên kia. Kiểm tra thứ tự gặp trước. | (['B', 'A', 'C'], 1) |
| 6   | [] và []                                   | ([], 0)                               | ([], 0)                     | Hai danh sách rỗng                                                | ([], 0)              |
| 7   | [] và `[" x ", "X"]`                     | (['X'], 0)                            | `([' x ', 'X'], 0)`       | Một khách có hai cách viết trong cùng danh sách              | (['X'], 0)           |
| 8   | ['A', 'A', 'B'] và ['B', 'A', 'B']         | (['A', 'B'], 2)                       | (['A', 'B'], 3)             | Đếm thừa A                                                       | (['A', 'B'], 2)      |
| 9   | Hai dãy mã rời nhau, mỗi dãy 8.000 mã | Gộp đủ 16.000 mã đúng thứ tự  | Đúng, 1.790,983 ms        | Chi phí dò list tăng nhanh                                       | Đúng, 3,874 ms     |

Tám bộ đầu được kiểm tra trong check_cases(), bao gồm so sánh hai list đầu vào với bản sao. Bộ 9 thuộc benchmark(), chỉ đo hàm gộp. Ba test gốc đều đạt cả trước và sau khi sửa.

## 2. Phân tích từng lỗi

### Lỗi 1

Hai dòng `if code not in result` và `if code in second` so sánh mã thô. Python coi "a" và "A" là hai chuỗi khác nhau. Khoảng trắng ở đầu hoặc cuối cũng làm thay đổi kết quả.

Ví dụ ngắn nhất để thấy lỗi định dạng đầu ra là first = ["a"], second = []. Bản cũ trả ["a"] trong khi mã cần in là ["A"]. Với ["a"] và ["A"], cả kết quả gộp và số khách chung đều sai.

Cách sửa là gọi normalize(code) để bỏ khoảng trắng hai đầu và viết hoa trước khi kiểm tra hoặc lưu mã.

### Lỗi 2

Trong count_shared, vòng lặp qua first thực hiện `count += 1` mỗi khi mã có mặt trong second. Một khách xuất hiện hai lần trong first có thể được tính hai lần.

Ví dụ first = ["A", "A"], second = ["A"] cho kết quả 2 thay vì 1. Nếu đảo hai danh sách, mã cũ lại trả 1 vì phép kiểm tra thành viên chỉ cho biết có hay không. Số khách chung đúng phải giữ nguyên khi đổi thứ tự hai đại lý.

Bản sửa đưa các mã chuẩn hóa của first vào tập remaining. Khi gặp mã chung ở second, tăng biến đếm rồi xóa mã đó khỏi remaining. Các lần gặp lại sẽ không được tính thêm. Chỉ tập tạm thay đổi.

### Lỗi 3 (hiệu năng)

Khi result có m phần tử và mã cần tìm chưa xuất hiện, `code not in result` phải kiểm tra cả m phần tử. Ví dụ ["A"] và ["B"] đã cần dò A trước khi thêm B. Với N mã khác nhau, số lần so sánh là 0 + 1 + … + (N − 1) = N(N − 1)/2. Nếu mỗi bên có n mã khác nhau và hai bên không giao nhau, N = 2n. Tại n = 8.000, số lần so sánh là 127.992.000.

Trong count_shared, nếu hai bên không có khách chung, mỗi mã của first phải dò hết second. Gọi a và b là độ dài hai danh sách, u là số mã khác nhau sau chuẩn hóa. Giả sử mã có độ dài giới hạn.

| Hàm         | Thời gian bản cũ, xấu nhất  | Thời gian bản sửa, trung bình | Bộ nhớ bản sửa       |
| ------------ | -------------------------------- | --------------------------------- | ------------------------ |
| merge_guests | O((a + b)²)                     | O(a + b)                          | O(u) cho seen và result |
| count_shared | O(ab) khi hai bên có dữ liệu | O(a + b)                          | O(a) cho remaining       |

Bản gộp dùng list để lưu thứ tự và set để tra mã đã gặp. Vòng ngoài chỉ chọn lần lượt hai đại lý nên tổng số lượt xử lý mã là a + b. Phép tra, thêm và xóa trên set có chi phí trung bình O(1).

## 3. Số đo timeit 

Mỗi đại lý có n mã khác nhau, hai bên không có mã chung. Dùng cùng dữ liệu cho hai phiên bản merge_guests. Tạo dữ liệu trước khi đo, dùng timeit.repeat với repeat=3, number=1 và lấy trung vị. Tỉ lệ bằng thời gian hiện tại chia cho thời gian ở dòng trước.

| Số mã mỗi danh sách |                 Mã AI (ms) | Tỉ lệ so với dòng trên | Sau khi sửa (ms) | Tỉ lệ so với dòng trên |
| ----------------------- | --------------------------: | --------------------------: | ----------------: | --------------------------: |
| 2.000                   |                     119,162 |                          — |             0,627 |                          — |
| 4.000                   |                     340,198 |                   2,85 lần |             2,225 |                   3,55 lần |
| 8.000                   |                   1.790,983 |                   5,26 lần |             3,874 |                   1,74 lần |
| 60.000                  | 100.742,779 (ước lượng) |                  56,25 lần |            51,043 |                  13,18 lần |

Từ 2.000 lên 8.000, kích thước tăng 4 lần và thời gian bản cũ tăng khoảng 15 lần, gần mức 16 lần dự kiến theo mô hình bậc hai. Thời gian bản sửa tăng khoảng 6,18 lần trong cùng khoảng. Các lần đo ngắn có dao động. Kết luận về độ phức tạp dựa trên số lần duyệt và chi phí tra cứu, không chỉ dựa vào tỉ lệ đo.

Từ 8.000 lên 60.000, kích thước tăng 7,5 lần. Ước lượng bản cũ bằng thời gian chưa làm tròn ở 8.000 nhân 7,5², được khoảng 100,74 giây. Bản sửa được đo thật với 60.000 mã mỗi bên. merge_guests mất 51,043 ms và count_shared mất 41,486 ms. Cả hai đều dưới 2.000 ms trên máy đo.

## 4. Đánh giá lời giải thích của AI

1. Nhận xét rằng toán tử in luôn tra rất nhanh thiếu điều kiện về cấu trúc dữ liệu. Tra trên list có thể phải xét toàn bộ phần tử, còn tra trên set trung bình mất O(1).
2. Kết luận một vòng lặp thì thời gian O(n) là sai. Mỗi lần lặp có thể chứa một phép dò tuyến tính. Đó là nguyên nhân cả hai hàm cũ đều có thể tốn thời gian bậc hai khi hai bên cùng có n mã.
3. Giả định mã luôn đúng định dạng trái với dữ liệu chép từ Excel. Cần chuẩn hóa để cùng một khách được nhận diện thống nhất.

Ba test gốc đều xanh vì test gộp chỉ lặp mã đã viết giống nhau, test đếm dùng first không lặp và test rỗng không cần dò mã. Cả ba đều thiếu trường hợp khác hoa thường, khoảng trắng, khách chung bị lặp trong first và giới hạn thời gian trên dữ liệu lớn.

## 5. Nhật ký giữ – sửa – loại bỏ

| Phần mã                                | Giữ / Sửa / Bỏ      | Lý do                                                                                  |
| ---------------------------------------- | ---------------------- | --------------------------------------------------------------------------------------- |
| Tên hàm, tham số và summary          | Giữ                   | Bảo toàn cách gọi và chuỗi hiển thị.                                            |
| result và append                        | Giữ                   | Ghi lại thứ tự gặp lần đầu.                                                      |
| first + second                           | Bỏ trong bản sửa    | Duyệt hai danh sách lần lượt, tránh tạo list nối tạm.                          |
| So sánh mã thô                        | Sửa                   | Chuẩn hóa bằng strip và upper trước khi đối chiếu.                             |
| code not in result                       | Sửa                   | Dùng seen để tránh dò toàn bộ list kết quả.                                    |
| Đếm từng lần xuất hiện trong first | Sửa                   | Dùng remaining và loại mã ngay khi đếm.                                           |
| Hai thân hàm gốc                      | Giữ làm đối chứng | Đổi tên thêm hậu tố _old để chạy lại dữ liệu thử và đo trong cùng tệp. |
| Ba test sẵn có và ví dụ mẫu        | Giữ                   | Kiểm tra lại hành vi cũ, bổ sung các ca còn thiếu trong check_cases().          |
