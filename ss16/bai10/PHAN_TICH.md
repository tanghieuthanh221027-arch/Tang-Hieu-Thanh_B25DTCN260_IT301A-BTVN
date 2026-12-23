# Phân tích và thiết kế: báo cáo bán chạy FPT Shop

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem báo cáo | "1" (str) | Mỗi mẫu một dòng, ví dụ 1. IP15-128: 3 máy | Chưa có dòng bán nếu danh sách rỗng. Dòng sai được liệt kê sau bảng, ví dụ Bỏ qua dòng 4: số lượng 'x' không hợp lệ hoặc Bỏ qua dòng 6: mã máy trống |
| Thêm dòng bán | "2", mã mẫu và số lượng (str) | Đã thêm dòng 10 | Vẫn lưu dòng sai. Nếu nhập 2.5 ở dòng 11, lần xem sau in Bỏ qua dòng 11: số lượng '2.5' không hợp lệ |
| Đo hai bản | "3" (str) | Bảng thời gian theo ms với 500, 1.000 và 2.000 dòng | Dùng dữ liệu riêng, không làm thay đổi hóa đơn đang xem |
| Thoát | "4" (str) | Tạm biệt! | Kết thúc vòng lặp |
| Chọn sai | Ví dụ "9" (str) | In lại menu | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4. |

## 2. Luồng chương trình

1. Gọi make_sales() một lần để lấy 9 dòng mẫu. Lặp lại thao tác in menu và đọc lựa chọn.
2. Khi xem báo cáo, gọi sales_report(sales) rồi in từng dòng. Nếu toàn bộ hóa đơn sai thì vẫn in thông báo cho từng dòng.
3. Khi thêm, lưu nguyên mã và số lượng bằng add_sale(). Ví dụ thêm rn13 với số lượng 5 ở dòng 10 sẽ đưa RN13 từ 1 lên 6 máy, đứng đầu báo cáo.
4. Khi đo, tạo dữ liệu trước khi tính giờ rồi chạy cả hai hàm trên cùng đầu vào.
5. Chọn 4 để thoát. Nếu nhập sai lựa chọn thì báo lỗi và tiếp tục.

## 3. Vì sao slow_report chậm

Gọi n là số dòng, U là tổng số máy hợp lệ, m là số mã khác nhau sau chuẩn hóa và b là số dòng bị bỏ qua. Giả sử độ dài mã và số lượng có giới hạn.

- Tạo units mất O(n + U) thời gian và O(U) bộ nhớ vì mỗi máy chiếm một ô tham chiếu. Một dòng bán 1.000 máy tạo ra 1.000 ô dù chỉ có một mã.
- Với mỗi phần tử trong units, bản cũ dò tối đa m dòng trong rows để kiểm tra mã đã gặp. Thao tác này tốn tối đa O(Um).
- Mỗi mã mới lại gọi units.count một lần. Có m lần duyệt đủ U phần tử, tổng cộng Θ(Um). Đây là phần tốn nhiều thời gian khi U lớn.
- Bubble Sort thực hiện m(m − 1)/2 phép so sánh kể cả khi các mẫu đã đúng thứ tự.

Tổng thời gian O(n + U + Um + m²), rút gọn thành O(n + Um) vì m ≤ U. Bộ nhớ gồm O(U + m + b) cho units, bảng tổng và thông báo lỗi.

## 4. Thiết kế sales_report và vì sao cùng kết quả

Duyệt hóa đơn một lần, đánh số từ 1. Bỏ khoảng trắng hai đầu mã và chuyển sang chữ hoa. Nếu mã rỗng, ghi lỗi mã trước cả khi số lượng cũng sai. Kiểm tra số lượng sau khi bỏ khoảng trắng nhưng giữ chuỗi gốc để in lỗi. Các giá trị 0, -1, x và 2.5 đều bị bỏ qua.

Với dòng hợp lệ, cộng số lượng vào dict theo mã. Bản cũ thêm mã q lần rồi đếm, bản mới cộng thẳng q vào tổng. Hai cách làm tăng tổng của cùng một mã đúng q đơn vị và đều bỏ qua các dòng sai.

Tạo cặp (-tổng, mã) cho mỗi mẫu rồi dùng Insertion Sort theo thứ tự tăng dần của cặp. Tổng lớn hơn cho số âm nhỏ hơn nên đứng trước. Khi bằng tổng, mã nhỏ hơn đứng trước. Ví dụ IP15-128, OPPO-A3 và SS-A55 đều bán 3 máy nên được xếp theo đúng thứ tự này. Nối các thông báo lỗi theo thứ tự ban đầu vào cuối báo cáo. Danh sách đầu vào chỉ được đọc.

Cộng dồn mất trung bình O(n) nhờ dict. Insertion Sort mất O(m) khi đã đúng thứ tự và O(m²) trong trường hợp xấu nhất. Với 200 mẫu chỉ cần tối đa 19.900 lần so sánh giữa các mẫu, kể cả khi có 200.000 dòng bán. Tổng thời gian O(n + m²) với chi phí băm trung bình. Bộ nhớ O(m + b) tính cả thông báo. Khi m tăng gần bằng n, nên cân nhắc Merge Sort để giảm chi phí xếp xuống O(m log m).

## 5. Bảng số đo trên máy của bạn

| n | bản cũ (ms) | bản mới (ms) |
|---:|---:|---:|
| 500 | 2.8 | 0.1 |
| 1000 | 6.5 | 0.2 |
| 2000 | 13.4 | 0.7 |

Phiên bản Python, máy đo: Python 3.12.16, Linux, Intel Xeon Platinum 8573C. Đây là số đo tham khảo từ môi trường chạy thử của trợ lý. Để lấy số đo cá nhân, chạy python main.py và chọn 3.

Dữ liệu dùng random.Random(10), 50 mã và 1 đến 5 máy mỗi dòng. Mỗi hàm chạy một lần, không tính thời gian sinh dữ liệu. Ở 2.000 dòng, bản mới mất khoảng 0,7 ms so với 13,4 ms của bản cũ. Vì số mẫu bị giới hạn ở 50, khi tăng số dòng thì phần cộng dồn tăng, còn chi phí xếp không tăng đáng kể.

## 6. Nghiên cứu mở rộng: collections.Counter

Counter lưu tổng theo khóa và cho giá trị 0 khi đọc khóa chưa xuất hiện. Mỗi dòng hợp lệ cần cộng số máy bằng totals[code] += quantity. Nếu chỉ đếm số lần gặp mã thì một dòng bán 5 máy sẽ bị tính thành 1.

most_common() xếp tổng giảm dần. Các mã có cùng tổng giữ thứ tự gặp đầu tiên. Thử cho B bán 2 máy trước A bán 2 máy, kết quả trực tiếp là B, A. Báo cáo yêu cầu A, B. Vì vậy nghien_cuu.py dùng lại bước xếp theo cặp (-tổng, mã) để sửa thứ tự trong các nhóm bằng tổng.

Chạy python nghien_cuu.py để kiểm tra và đo lại. Bản Counter, dict và bản cũ cho kết quả giống nhau trên 4 ca cố định và 300 bộ ngẫu nhiên. Chương trình cũng kiểm tra đầu vào không đổi và đối chiếu cả ba kết quả trước mỗi phép đo.

| n | Bản cũ (ms) | dict (ms) | Counter (ms) |
|---:|---:|---:|---:|
| 500 | 2.787 | 0.160 | 0.178 |
| 1000 | 5.593 | 0.256 | 0.315 |
| 2000 | 10.916 | 0.486 | 0.637 |

Số liệu tham khảo trên cùng môi trường ở mục 5, lấy trung bình 10 lần nên có thể khác số đo một lần của menu. Bản dict nhanh nhất trong ba phép đo này. Bản Counter còn thực hiện most_common() trước khi xử lý các mẫu bằng tổng, nên bảng đo phản ánh chi phí của cả hàm báo cáo.

Nguồn đã đọc: [Tài liệu Python về Counter](https://docs.python.org/3/library/collections.html#collections.Counter) và [quy tắc xử lý khi bằng tổng của most_common](https://docs.python.org/3/library/collections.html#collections.Counter.most_common).
