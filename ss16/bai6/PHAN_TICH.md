
# Phân tích và thiết kế: hàng chờ pha chế

## 1. Input / Output

Mỗi đơn là một tuple (mã, giờ đặt, tên món). Hàng gốc lưu theo thứ tự máy nhận đơn. Khi xem hoặc phục vụ, ưu tiên giờ đặt sớm hơn, cùng giờ thì mã nhỏ hơn đứng trước.

| Chức năng                  | Dữ liệu nhập (kiểu)                          | Kết quả in ra khi hợp lệ                                                   | Thông báo trong các bẫy                                                                                                                                                            |
| ---------------------------- | ------------------------------------------------ | ------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1. Xem hàng chờ            | Lựa chọn "1" (str)                             | Mỗi đơn một dòng, ví dụ 1. 08:05 &#124; CH101 &#124; Cà phê sữa đá | Không có đơn chờ                                                                                                                                                                  |
| 2. Nhận đơn               | Mã, giờ đặt, tên món (str)                 | Đã nhận CH106                                                               | Lỗi: Mã đơn phải có dạng CH và 3 chữ sốLỗi: Mã đơn đã có: CH101Lỗi: Giờ đặt phải có dạng HH:MM từ 07:00 đến 22:00Lỗi: Tên món không được để trống |
| 3. Pha xong đơn sớm nhất | Lựa chọn "3" (str)                             | Mời nhận CH106: Matcha (đặt lúc 08:03)                                    | Lỗi: Không có đơn chờ                                                                                                                                                            |
| 4. Đo hai cách xếp        | Chương trình dùng n = 1000, 2000, 4000 (int) | In thời gian hai thuật toán theo ms và số byte của bản chép            | Dùng cùng dữ liệu cho hai cách, giữ nguyên hàng đang chờ                                                                                                                     |
| 5. Thoát                    | Lựa chọn "5" (str)                             | Còn 4 đơn chờ. Tạm biệt! (nếu còn 4 đơn)                             | Nếu hàng rỗng thì số đơn còn lại là 0                                                                                                                                        |
| Chọn sai                    | Ví dụ "x" (str)                                | Quay lại menu                                                                 | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.                                                                                                                         |

## 2. Luồng chương trình

1. Gọi make_orders() một lần trước vòng lặp để tạo 5 đơn ban đầu.
2. In menu, đọc lựa chọn và bỏ khoảng trắng hai đầu.
3. Chọn 1 thì gọi insertion_view() trên hàng hiện tại và in bản đã xếp. CH104 đặt lúc 08:06 nên đứng trước CH102 dù đến máy sau. CH102 và CH103 cùng đặt lúc 08:07 nên CH102 đứng trước.
4. Chọn 2 thì đọc mã, giờ và món. Chuẩn hóa mã, kiểm tra định dạng và trùng mã. Kiểm tra giờ đúng HH:MM, phút từ 00 đến 59, tổng số phút từ 420 đến 1320. Chỉ thêm vào cuối khi tên món sau khi bỏ khoảng trắng còn nội dung và mọi điều kiện đều đạt.
5. Chọn 3 thì kiểm tra hàng rỗng, lấy đơn đầu tiên của bản đã xếp rồi xóa đúng tuple đó khỏi hàng gốc. Nếu CH106 đặt lúc 08:03 được nhận sau 5 đơn mẫu thì CH106 vẫn được phục vụ trước.
6. Chọn 4 thì tạo dữ liệu riêng cho từng kích thước, đo hai cách xếp và in bảng.
7. Chọn 5 thì in số đơn còn lại và kết thúc. Khi có lỗi hoặc chọn sai, in thông báo rồi quay lại menu.

## 3. Số phép so sánh trên hàng gần xếp

Tính một lần đối chiếu hai đơn theo giờ và mã là một phép so sánh. Dữ liệu đo có 5 đơn lúc 08:30 đứng trước n − 5 đơn lúc 08:00. Mỗi nhóm đã tăng dần theo mã. Riêng dữ liệu đo dùng mã giả lập 5 chữ số để phân biệt 4.000 đơn. Chức năng nhận đơn vẫn yêu cầu CH và 3 chữ số.

Insertion Sort dịch 5 đơn muộn sang phải mỗi khi chèn một đơn sớm. Tổng số lần dịch là 5(n − 5). Có thêm 4 lần so sánh trong nhóm muộn và n − 6 lần so sánh để dừng trong nhóm sớm. Đơn sớm đầu tiên được chèn tới vị trí 0 nên không cần so sánh thêm. Tổng là 6n − 27 với n ≥ 6, tức O(n) trên bộ dữ liệu này.

Selection Sort luôn quét hết phần chưa xếp. Tổng số phép so sánh là (n − 1) + (n − 2) + ... + 1 = n(n − 1)/2, tức O(n²).

| n     | Insertion | Selection |
| ----- | --------: | --------: |
| 1.000 |     5.973 |   499.500 |
| 2.000 |    11.973 | 1.999.000 |
| 4.000 |    23.973 | 7.998.000 |

## 4. Bảng số đo trên máy của bạn

| n    | Insertion (ms) | Selection (ms) | bản chép (byte) |
| ---- | -------------: | -------------: | ----------------: |
| 1000 |            0.5 |           48.2 |              8056 |
| 2000 |            1.0 |          157.6 |             16056 |
| 4000 |            1.9 |          688.9 |             32056 |

Phiên bản Python, máy đo:Python 3.15.2 - 13th Gen Intel(R) Core(TM) i5-13420H , 15.710807800293 , Microsoft Windows 11 Home Single Language Python 3.12.16, Linux, Intel Xeon Platinum 857. Số liệu lấy từ chức năng 4 trong môi trường chạy thử. Mỗi hàm được đo một lần bằng timeit, gồm cả bước chép list trong hàm. Dữ liệu được tạo trước khi đo.

Khi n tăng gấp đôi, thời gian Insertion tăng khoảng 2,0 và 1,9 lần. Selection tăng khoảng 3,27 và 4,37 lần. Kết quả phù hợp với số lần so sánh ở mục 3. Thời gian từng lần đo còn phụ thuộc tải máy và cách làm tròn. Chọn Insertion cho hàng gần xếp vì chỉ cần dịch một số ít đơn trong mỗi lượt. Nếu thứ tự bị đảo ngược hoàn toàn, Insertion cũng có thể mất O(n²).

## 5. Bộ nhớ phụ

Trên máy đo, bản chép chiếm 56 + 8n byte. Tăng từ 1.000 lên 2.000 đơn làm dung lượng tăng 8.000 byte. Tăng từ 2.000 lên 4.000 đơn làm dung lượng tăng thêm 16.000 byte.

orders.copy() tạo list mới chứa các tham chiếu đến những tuple có sẵn. sys.getsizeof() chỉ đo list, không cộng bộ nhớ của các tuple và chuỗi. Cả hai hàm cần O(n) bộ nhớ cho bản chép và O(1) cho các biến dùng khi xếp.

Nên dùng bản chép khi xem để giữ thứ tự máy nhận đơn. Nếu được phép thay đổi thứ tự gốc và cần tiết kiệm bộ nhớ thì có thể xếp tại chỗ với O(1) bộ nhớ phụ.
