# Phân tích và thiết kế: hàng chờ giao theo giờ hẹn

## 1. Input / Output

Hàng chờ queue là list các tuple (giờ hẹn, mã đơn), được xếp tăng dần theo giờ, cùng giờ thì theo mã. Giờ có dạng HH:MM. Cả ba hàm đều cập nhật trực tiếp danh sách ban đầu.

| Hàm    | Đầu vào (kiểu dữ liệu)      | Trả về khi hợp lệ                                              | Trả về trong các bẫy                                                                                                                                                             |
| ------- | --------------------------------- | ------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| add     | queue (list), time và code (str) | Vị trí vừa chèn (int), đếm từ 0                             | Trùng cả giờ và mã thì trả chuỗi “Đơn đã có trong hàng chờ: GH203” với mã tương ứng và giữ nguyên hàng. Cùng giờ khác mã vẫn chèn theo thứ tự mã. |
| cancel  | queue (list), time và code (str) | True nếu xóa được đúng cặp giờ và mã                    | False nếu hàng rỗng, sai giờ, sai mã hoặc đơn đã bị hủy. Hàng chờ giữ nguyên.                                                                                        |
| pop_due | queue (list), now (str)           | List mã đơn có giờ hẹn trước now theo thứ tự trong hàng | Không có đơn đến lượt thì trả []. Đơn đúng giờ now vẫn ở lại. Nếu now muộn hơn tất cả giờ hẹn thì trả mọi mã và làm rỗng hàng.                      |

## 2. Vị trí chèn và vị trí tìm thấy trong cancel

bisect_left trả về vị trí có thể chèn đơn mà vẫn giữ đúng thứ tự. Dù đơn cần tìm không tồn tại, hàm vẫn trả về một chỉ số từ 0 đến len(queue).

Trong kịch bản mẫu, sau khi hủy GH205 hai lần, lần đầu thành công và lần sau trả False. Hàng chờ trước khi gọi cancel(queue, "10:00", "GH209") còn ba đơn.

| Index | Giờ hẹn | Mã đơn |
| ----- | --------- | --------- |
| 0     | 08:30     | GH201     |
| 1     | 09:00     | GH203     |
| 2     | 10:15     | GH209     |

| Bước | left | right | mid | Kết quả                             |
| ------ | ---: | ----: | --: | ------------------------------------- |
| 1      |    0 |     3 |   1 | 09:00 sớm hơn 10:00 nên left = 2   |
| 2      |    2 |     3 |   2 | 10:15 muộn hơn 10:00 nên right = 2 |

Khi left = right = 2, vị trí chèn là 2. Đơn ở đó có mã GH209 nhưng hẹn lúc 10:15. Nếu xóa ngay thì sẽ hủy nhầm đơn. Hàm trả False và giữ nguyên hàng chờ.

Điều kiện kiểm tra là `index < len(queue) and queue[index] == (time, code)`. Vế đầu tránh truy cập ngoài danh sách khi hàng rỗng hoặc vị trí chèn nằm sau đơn cuối. Vế sau xác nhận đúng cả giờ và mã.

## 3. Mẹo (now,)

Dấu phẩy trong (now,) tạo tuple một phần tử. Python so sánh tuple từ trái sang phải. Khi các phần tử đầu giống nhau và một tuple kết thúc trước, tuple ngắn hơn được xem là nhỏ hơn. Vì vậy ("09:00",) đứng trước mọi đơn hẹn đúng 09:00.

Xét hàng chờ Q trước khi hủy đơn trong kịch bản mẫu.

```python
Q = [
    ("08:30", "GH201"),
    ("09:00", "GH203"),
    ("09:00", "GH205"),
    ("10:15", "GH209")
]
```

Chạy tay bisect_left(Q, ("09:00",)) với right là cận trên không tính vào khoảng tìm kiếm.

| Bước | left | right | mid | Kết quả                                         |
| ------ | ---: | ----: | --: | ------------------------------------------------- |
| 1      |    0 |     4 |   2 | ("09:00", "GH205") lớn hơn khóa nên right = 2 |
| 2      |    0 |     2 |   1 | ("09:00", "GH203") lớn hơn khóa nên right = 1 |
| 3      |    0 |     1 |   0 | ("08:30", "GH201") nhỏ hơn khóa nên left = 1  |

Kết quả là 1. Chỉ GH201 được lấy ra. Hai đơn lúc 09:00 vẫn ở lại.

bisect_left(Q, ("09:00", "")) cũng trả 1 vì chuỗi rỗng đứng trước mọi mã đơn khác rỗng. Cách viết (now,) ngắn hơn và chỉ cần dùng giờ hẹn.

## 4. Thiết kế từng hàm và lưu đồ add

### add(queue, time, code)

- B1. Tạo new_order = (time, code).
- B2. Dùng bisect_left tìm vị trí chèn index.
- B3. Nếu index còn trong danh sách và đơn tại đó bằng new_order, trả thông báo trùng đơn.
- B4. Chèn new_order bằng queue.insert(index, new_order) rồi trả index.

```mermaid
flowchart TD
    A([Bắt đầu]) --> B["Tạo new_order = (time, code)"]
    B --> C["index = bisect_left(queue, new_order)"]
    C --> D{"index < len(queue)?"}
    D -->|Có| E{"queue[index] == new_order?"}
    D -->|Không| F["Chèn đơn tại index"]
    E -->|Không| F
    E -->|Có| G["Trả thông báo trùng đơn"]
    F --> H["Trả index"]
    H --> I([Kết thúc])
    G --> I
```

### cancel(queue, time, code)

- B1. Tạo tuple (time, code) của đơn cần hủy.
- B2. Tìm index bằng bisect_left.
- B3. Nếu index hợp lệ và đơn tại đó khớp cả giờ lẫn mã, dùng del queue[index] rồi trả True.
- B4. Nếu không khớp hoặc chỉ số nằm ngoài danh sách, trả False.

### pop_due(queue, now)

- B1. Tìm index bằng bisect_left(queue, (now,)).
- B2. Tạo list result rỗng.
- B3. Duyệt i từ 0 đến index − 1, thêm queue[i][1] vào result.
- B4. Dùng del queue[:index] để xóa các đơn vừa lấy trong một lần.
- B5. Trả result.

## 5. Bộ dữ liệu thử

Mỗi dòng dùng dữ liệu ban đầu riêng. Q là hàng chờ bốn đơn ở mục 3. Trong bảng, các danh sách mã được viết gọn theo thứ tự trong hàng.

| Đầu vào                                                   | Kết quả mong đợi                                                         | Kết quả chạy thật                                                         |
| ------------------------------------------------------------ | ---------------------------------------------------------------------------- | ----------------------------------------------------------------------------- |
| Hàng rỗng, thêm lần lượt GH9, GH1, GH5 cùng 09:00     | GH1, GH5, GH9                                                                | GH1, GH5, GH9                                                                 |
| Q, thêm GH203 lúc 09:00                                    | Đơn đã có trong hàng chờ: GH203. Hàng không đổi                   | Đơn đã có trong hàng chờ: GH203. Hàng không đổi                    |
| Q, hủy GH205 lúc 09:00 hai lần                            | True rồi False                                                              | True rồi False                                                               |
| Sau hai lần hủy trên, hủy GH209 lúc 10:00               | False, giữ GH209 lúc 10:15                                                 | False, giữ GH209 lúc 10:15                                                  |
| Hàng rỗng, hủy A lúc 08:00                               | False                                                                        | False                                                                         |
| Q, pop_due lúc 07:00                                        | [], hàng không đổi                                                       | [], hàng không đổi                                                        |
| Q, pop_due lúc 09:00                                        | ['GH201'], còn 3 đơn                                                      | ['GH201'], còn 3 đơn                                                       |
| Q, pop_due lúc 23:59                                        | ['GH201', 'GH203', 'GH205', 'GH209'], hàng rỗng                            | ['GH201', 'GH203', 'GH205', 'GH209'], hàng rỗng                             |
| 50.000 thao tác thêm và hủy ngẫu nhiên, hạt giống 19 | Dưới 2 giây, hàng cuối đúng thứ tự và khớp dữ liệu đối chiếu | Đạt, khoảng 0,34 giây khi chạy riêng hàm kiểm thử, hàng cuối khớp |

Kết quả tham khảo trên Python 3.12.16, Linux. Bản chạy thử được dựng từ ba hàm đã trao đổi, với thông báo trùng đơn đã sửa theo đề. Cả 5 kiểm thử trong test_hang_cho_giao.py đều đạt.

## 6. Độ phức tạp

Gọi n là số đơn ban đầu và k là số đơn được lấy ra. Giả sử độ dài giờ và mã đơn có giới hạn.

| Thao tác                       | Thời gian                                         | Giải thích                                                                                          |
| ------------------------------- | -------------------------------------------------- | ----------------------------------------------------------------------------------------------------- |
| Tìm vị trí bằng bisect_left | O(log n)                                           | Mỗi bước thu hẹp khoảng tìm kiếm còn khoảng một nửa.                                       |
| Chèn bằng insert              | O(n) xấu nhất                                    | Khi chèn đầu hàng phải dịch n phần tử sang phải.                                             |
| Xóa bằng del queue[index]     | O(n) xấu nhất                                    | Khi xóa đầu hàng phải dịch các phần tử còn lại sang trái.                                 |
| add                             | O(log n) nếu trùng, O(n) xấu nhất khi chèn    | Tìm vị trí rồi chèn nếu cần.                                                                   |
| cancel                          | O(log n) nếu không có, O(n) xấu nhất khi xóa | Chỉ xóa khi đúng cả giờ và mã.                                                                |
| pop_due                         | O(n) xấu nhất                                    | Tìm mốc trong O(log n), lấy k mã trong O(k), sau đó xóa một đoạn và dịch phần còn lại. |

Cách cũ thêm vào cuối rồi gọi sort() trên cả danh sách. Với dữ liệu bất kỳ, sort() có thể mất O(n log n). Riêng bài này, phần trước đơn mới đã có thứ tự nên thuật toán sắp xếp của Python có thể xử lý trong O(n). Cách dùng bisect_left chỉ cần O(log n) để xác định vị trí và phát hiện trùng. Khi chèn thật, chi phí dịch phần tử vẫn có thể lên đến O(n).
