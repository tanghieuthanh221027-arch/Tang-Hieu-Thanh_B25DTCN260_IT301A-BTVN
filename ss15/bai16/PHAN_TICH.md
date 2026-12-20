# Phân tích và thiết kế: điểm đánh giá tài xế

## 1. Input / Output

Gọi n là số đánh giá và k là số tài xế cần xét. Mỗi đánh giá gồm mã tài xế và số sao. Hàm `normalize` bỏ khoảng trắng hai đầu và viết hoa mã. Hàm `is_valid_stars` kiểm tra số sao theo quy tắc có sẵn.

| Hàm              | Đầu vào (kiểu dữ liệu)                                          | Trả về khi hợp lệ                                                                                                                             | Trả về trong các bẫy                                                                                                                                                           |
| ----------------- | --------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `averages_v1`   | `ratings: list[tuple[str, object]]`, `drivers: list[str]`         | Dict theo thứ tự drivers. Mỗi mã chuẩn hóa ứng với (trung bình làm tròn 2 chữ số, số đánh giá hợp lệ).                         | Bỏ qua sao sai và mã ngoài danh sách. Tài xế chưa có đánh giá hợp lệ nhận `(None, 0)`. Nếu drivers rỗng, trả `{}`.                                           |
| `averages_v2`   | `ratings: list[tuple[str, object]]`, `drivers: list[str]`         | Cùng kiểu kết quả và thứ tự với giải pháp 1.                                                                                            | Gộp các cách viết của cùng một mã. Sao sai không làm tăng tổng hay số lượt. Nếu ratings rỗng, mỗi tài xế nhận `(None, 0)`. Nếu drivers rỗng, trả `{}`. |
| `warning_lines` | Hai list như trên và `threshold` là số nguyên hoặc số thực | List chuỗi theo thứ tự drivers, mỗi dòng dành cho tài xế có ít nhất 3 đánh giá hợp lệ và điểm đã làm tròn dưới ngưỡng. | Bỏ qua tài xế có 0–2 đánh giá hoặc điểm bằng ngưỡng. Nếu không ai cần nhắc, trả `["Không có tài xế cần nhắc nhở"]`.                                    |

Ví dụ dùng 12 đánh giá trong file mẫu, theo đúng thứ tự ở mục 6. Danh sách cần xét gồm TX1001, TX1002, TX1003 và TX1004.

```python
{'TX1001': (4.67, 3), 'TX1002': (3.33, 3),
 'TX1003': (3.67, 3), 'TX1004': (None, 0)}
```

Với ngưỡng 3.8, hàm cảnh báo trả về hai dòng theo thứ tự sau.

```text
TX1002: 3.33 sao (3 đánh giá) - cần nhắc nhở
TX1003: 3.67 sao (3 đánh giá) - cần nhắc nhở
```

## 2. Giải pháp 1

Ý tưởng

Lần lượt chọn từng tài xế và duyệt lại toàn bộ danh sách đánh giá. Mỗi lần gặp đúng mã và số sao hợp lệ thì cộng số sao và tăng số lượt. Sau khi duyệt hết, tính trung bình nếu số lượt lớn hơn 0.

Minh họa trên ví dụ ở mục 1

Với TX1001, các lượt 1, 3 và 12 có điểm 5, 4 và 5. Tổng là 14 nên kết quả là (4.67, 3). Khi chuyển sang TX1002, đặt lại tổng và số lượt bằng 0, sau đó xét lại từ lượt đầu tiên.

Mã giả

```text
Tạo result rỗng
Với mỗi driver trong drivers:
    Chuẩn hóa driver
    total = 0, count = 0
    Với mỗi (code, stars) trong ratings:
        Nếu normalize(code) bằng driver và is_valid_stars(stars):
            total = total + stars
            count = count + 1
    Nếu count bằng 0: result[driver] = (None, 0)
    Ngược lại: result[driver] = (round(total / count, 2), count)
Trả về result
```

## 3. Giải pháp 2

Ý tưởng

Khởi tạo hai bảng băm totals và counts với các mã tài xế đã chuẩn hóa theo thứ tự drivers. Duyệt ratings một lần, chỉ cập nhật tổng và số lượt khi mã có trong bảng và số sao hợp lệ. Cuối cùng, duyệt các mã trong totals để tính trung bình.

Minh họa trên ví dụ ở mục 1

TX1002 nhận lần lượt 3, 4 và 3 sao, nên cặp (tổng, số lượt) lần lượt là (3, 1), (7, 2), (10, 3). Lượt 9 có 0 sao nên cặp này giữ nguyên. Điểm trung bình là round(10 / 3, 2) = 3.33.

Mã giả

```text
Tạo result, totals và counts rỗng
Với mỗi driver trong drivers:
    Chuẩn hóa driver
    totals[driver] = 0, counts[driver] = 0
Với mỗi (code, stars) trong ratings:
    code = normalize(code)
    Nếu code có trong totals và is_valid_stars(stars):
        totals[code] = totals[code] + stars
        counts[code] = counts[code] + 1
Với mỗi driver trong totals:
    count = counts[driver]
    Nếu count bằng 0: result[driver] = (None, 0)
    Ngược lại: result[driver] = (round(totals[driver] / count, 2), count)
Trả về result
```

## 4. Đo thời gian và số thao tác

| Kích thước         | Giải pháp 1 (giây) | Giải pháp 2 (giây) | Số thao tác GP1 | Số thao tác GP2 |
| --------------------- | --------------------- | --------------------- | ----------------- | ----------------- |
| n = 10.000, k = 1.000 | 1.035827              | 0.003237              | 10.000.000        | 10.000            |
| n = 20.000, k = 2.000 | 3.804840              | 0.005962              | 40.000.000        | 20.000            |
| n = 40.000, k = 4.000 | 14.455655             | 0.014165              | 160.000.000       | 40.000            |

Phiên bản Python và máy đo

Python 3.15.2 - 13th Gen Intel(R) Core(TM) i5-13420H , 15.710807800293 , Microsoft Windows 11 Home Single Language

Cách đo

- Với mỗi n, tạo k = n // 10 mã tài xế khác nhau. Đánh giá thứ i, tính từ 0, thuộc tài xế có chỉ số i % k và có 1 + i % 5 sao. Mỗi tài xế có 10 đánh giá hợp lệ.
- Tạo dữ liệu trước khi đo. Dùng `timeit.timeit(lambda: f(ratings, drivers), number=1)` cho từng hàm trên cùng bộ dữ liệu. Bảng ghi thời gian một lần chạy.
- Chạy riêng một bản có biến đếm. Tăng biến đếm một đơn vị mỗi lần xét `code == driver` ở GP1 hoặc `code in totals` ở GP2. Một lần tra cứu dict được tính là một thao tác ở mức Python. Số phép so sánh khóa bên trong bảng băm phụ thuộc vào va chạm và không được đo ở đây.

## 5. So sánh

Giả sử độ dài mã có giới hạn, thao tác trên dict có chi phí trung bình O(1). Bộ nhớ phụ không tính dict kết quả mà cả hai hàm cùng phải trả về.

| Tiêu chí                | Giải pháp 1                                                                                                 | Giải pháp 2                                                                                                   |
| ------------------------- | ------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------- |
| Thời gian (Big-O)        | O(n × k) khi n ≥ 1 vì mỗi tài xế cần một lượt quét. Nếu n = 0 vẫn mất O(k) để tạo kết quả. | Trung bình O(n + k) vì khởi tạo k mã, quét n đánh giá rồi tính kết quả cho tối đa k mã.         |
| Bộ nhớ phụ (Big-O)     | O(1) cho các biến tổng, số lượt và mã đang xét                                                      | O(k) cho totals và counts                                                                                      |
| Kết quả đo             | 14,455655 giây với 40.000 đánh giá                                                                       | 0,014165 giây với cùng dữ liệu                                                                             |
| Dễ đọc, dễ bảo trì  | Dễ theo dõi từng tài xế, ít biến                                                                       | Phải cập nhật đồng thời hai bảng, nhưng các bước khởi tạo, thống kê và tính điểm tách biệt |
| Phù hợp với bối cảnh | Phù hợp dữ liệu nhỏ hoặc dùng để kiểm tra kết quả                                                 | Phù hợp báo cáo tuần có 200.000 đánh giá và 20.000 tài xế                                           |

Giải pháp được chọn và lý do

Chọn `averages_v2` cho `warning_lines`. Với dữ liệu tuần, GP1 phải so sánh mã 4 tỷ lần, còn GP2 chỉ cần 200.000 lần kiểm tra mã trong bảng, cùng hai lượt duyệt các mã tài xế. Chi phí thêm hai dict hợp lý vì GP2 đã vượt qua kiểm thử giới hạn 2 giây và trả đúng 12.000 dòng cảnh báo ở ngưỡng 3.5. Cả 6 kiểm thử đều đạt, bao gồm phép đối chiếu hai giải pháp trên 200 bộ dữ liệu ngẫu nhiên.

## 6. Chạy tay

Mỗi cặp dưới đây ghi (tổng sao, số lượt hợp lệ). A, B, C, D lần lượt là TX1001, TX1002, TX1003, TX1004. Hai cột dùng đơn vị bước khác nhau. GP1 hoàn thành một tài xế sau mỗi lần quét 12 lượt. GP2 cập nhật sau từng đánh giá và bắt đầu với cả bốn cặp bằng (0, 0).

| Bước | Giải pháp 1                                                  | Giải pháp 2                                                                          |
| ------ | -------------------------------------------------------------- | -------------------------------------------------------------------------------------- |
| 1      | Xét xong A → A (14, 3)                                       | `('TX1001', 5)` → A (5, 1) · B (0, 0) · C (0, 0) · D (0, 0)                      |
| 2      | Xét xong B → A (14, 3) · B (10, 3)                          | `('TX1002', 3)` → A (5, 1) · B (3, 1) · C (0, 0) · D (0, 0)                      |
| 3      | Xét xong C → A (14, 3) · B (10, 3) · C (11, 3)             | `('tx1001 ', 4)` → A (9, 2) · B (3, 1) · C (0, 0) · D (0, 0)                     |
| 4      | Xét xong D → A (14, 3) · B (10, 3) · C (11, 3) · D (0, 0) | `('TX1003', 4)` → A (9, 2) · B (3, 1) · C (4, 1) · D (0, 0)                      |
| 5      | —                                                             | `('TX1002', 4)` → A (9, 2) · B (7, 2) · C (4, 1) · D (0, 0)                      |
| 6      | —                                                             | `('TX1002', 3)` → A (9, 2) · B (10, 3) · C (4, 1) · D (0, 0)                     |
| 7      | —                                                             | `('TX1003', 6)` (sao sai) → A (9, 2) · B (10, 3) · C (4, 1) · D (0, 0)           |
| 8      | —                                                             | `('TX1003', 3)` → A (9, 2) · B (10, 3) · C (7, 2) · D (0, 0)                     |
| 9      | —                                                             | `('TX1002', 0)` (sao sai) → A (9, 2) · B (10, 3) · C (7, 2) · D (0, 0)           |
| 10     | —                                                             | `('TX1009', 5)` (ngoài danh sách) → A (9, 2) · B (10, 3) · C (7, 2) · D (0, 0) |
| 11     | —                                                             | `('TX1003', 4)` → A (9, 2) · B (10, 3) · C (11, 3) · D (0, 0)                    |
| 12     | —                                                             | `('TX1001', 5)` → A (14, 3) · B (10, 3) · C (11, 3) · D (0, 0)                   |

Dấu — cho biết GP1 đã xét xong 4 tài xế. Lượt 3 được tính cho TX1001 sau khi chuẩn hóa. Lượt 7 và 9 có số sao sai, lượt 10 thuộc TX1009 nên không làm thay đổi kết quả.

| Tài xế | Tổng sao | Số lượt hợp lệ | Kết quả của cả hai hàm |
| -------- | --------- | ------------------- | --------------------------- |
| TX1001   | 14        | 3                   | (4.67, 3)                   |
| TX1002   | 10        | 3                   | (3.33, 3)                   |
| TX1003   | 11        | 3                   | (3.67, 3)                   |
| TX1004   | 0         | 0                   | (None, 0)                   |

Số phép so sánh theo quy ước ở mục 4

- Giải pháp 1 duyệt ratings 4 lần, thực hiện 4 × 12 = 48 lần so sánh mã.
- Giải pháp 2 duyệt ratings 1 lần, thực hiện 12 lần kiểm tra mã trong dict. Hai vòng còn lại duyệt 4 mã để khởi tạo và 4 mã để tính kết quả.
