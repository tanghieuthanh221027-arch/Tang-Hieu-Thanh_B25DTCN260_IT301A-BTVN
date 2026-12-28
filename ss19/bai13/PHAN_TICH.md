# Phân tích và thiết kế: lịch sử đơn của khách

## 1. Input / Output

orders là list các dict có ba trường khach, luc và ma kiểu str. Dữ liệu đã xếp tăng dần theo mã khách, cùng khách thì theo thời điểm. Các hàm chỉ đọc dữ liệu.

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| lower_bound | items (list đã xếp), key (hàm lấy khóa), value (giá trị so sánh được với khóa) | Chỉ số đầu tiên có khóa ≥ value (int) | Trùng khóa thì lấy vị trí đầu nhóm. Không có khóa đủ lớn thì trả len(items). List rỗng trả 0. |
| upper_bound | items (list đã xếp), key (hàm lấy khóa), value (giá trị so sánh được với khóa) | Chỉ số đầu tiên có khóa > value (int) | Bỏ qua toàn bộ nhóm bằng value. Không có khóa lớn hơn thì trả len(items). List rỗng trả 0. |
| orders_of | orders (list), customer (str) | List mã đơn theo thời gian từ cũ đến mới | Khách không có đơn hoặc list rỗng thì trả []. |
| orders_in_period | orders (list), customer, start, end (str) | List mã đơn có thời điểm từ start đến trước end | Khoảng rỗng hoặc không có đơn thì trả []. Nếu start > end, trả chuỗi “Khoảng thời gian không hợp lệ: {start} - {end}”. |
| summary | orders (list), customer (str) | Chuỗi như “KH03: 3 đơn, đầu tiên GH322, gần nhất GH611” | Khách không có đơn hoặc list rỗng thì trả “{customer}: không có đơn”. |

## 2. Giải thuật hai hàm tìm và lưu đồ

Hai hàm cùng tìm chỉ số nhỏ nhất thỏa điều kiện. Chúng chỉ khác ở phép so sánh. lower_bound dùng `key(items[mid]) >= value`, còn upper_bound dùng `key(items[mid]) > value`.

1. Gán left = 0, right = len(items) − 1 và ket_qua = len(items). Giá trị mặc định này được giữ lại nếu không có phần tử phù hợp.
2. Nếu left > right thì trả ket_qua. Nếu còn phần tử, tính mid = (left + right) // 2.
3. Nếu khóa tại mid thỏa điều kiện, lưu ket_qua = mid. Đặt right = mid − 1 để tìm tiếp vị trí nhỏ hơn.
4. Nếu chưa thỏa, đặt left = mid + 1 vì mọi khóa từ đầu đến mid đều chưa thỏa.
5. Quay lại bước 2.

Lưu đồ chung cho hai hàm, với điều kiện ở nút D được chọn theo từng hàm.

```mermaid
flowchart TD
    A([Bắt đầu]) --> B["left = 0, right = n - 1, ket_qua = n"]
    B --> C{"left <= right?"}
    C -->|Không| K["Trả ket_qua"]
    K --> H([Kết thúc])
    C -->|Có| M["mid = (left + right) // 2"]
    M --> D{"Khóa tại mid thỏa điều kiện?"}
    D -->|Có| E["ket_qua = mid, right = mid - 1"]
    D -->|Không| F["left = mid + 1"]
    E --> C
    F --> C
```

## 3. Chạy tay với "KH03"

Dùng by_customer để lấy mã khách. Các cột left, right và mid là giá trị trước khi so sánh. Cột ket_qua ghi giá trị sau khi xét mid.

| Chỉ số | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| Mã khách | KH01 | KH03 | KH03 | KH03 | KH05 | KH07 | KH07 |
| Mã đơn | GH501 | GH322 | GH507 | GH611 | GH605 | GH455 | GH620 |

### lower_bound

| Bước | left | right | mid | Khóa | Cập nhật | ket_qua |
|---|---:|---:|---:|---|---|---:|
| 1 | 0 | 6 | 3 | KH03 | Bằng, lưu 3 rồi giảm right xuống 2 | 3 |
| 2 | 0 | 2 | 1 | KH03 | Bằng, lưu 1 rồi giảm right xuống 0 | 1 |
| 3 | 0 | 0 | 0 | KH01 | Nhỏ hơn, tăng left lên 1 | 1 |

Dừng vì 1 > 0. Nếu dừng ngay ở bước 1, ta sẽ bỏ sót GH322 và GH507.

### upper_bound

| Bước | left | right | mid | Khóa | Cập nhật | ket_qua |
|---|---:|---:|---:|---|---|---:|
| 1 | 0 | 6 | 3 | KH03 | Bằng, tăng left lên 4 | 7 |
| 2 | 4 | 6 | 5 | KH07 | Lớn hơn, lưu 5 rồi giảm right xuống 4 | 5 |
| 3 | 4 | 4 | 4 | KH05 | Lớn hơn, lưu 4 rồi giảm right xuống 3 | 4 |

Dừng vì 4 > 3. Lát cắt orders[1:4] chứa GH322, GH507 và GH611. Số đơn là 4 − 1 = 3. Đơn đầu nằm ở chỉ số 1, đơn gần nhất nằm ở chỉ số 4 − 1 = 3.

## 4. Khóa tuple (mã khách, thời điểm)

Python so sánh hai tuple từ trái sang phải. Nếu khác mã khách, mã khách quyết định thứ tự. Ví dụ, đơn KH01 ngày 01/12 vẫn đứng trước đơn KH03 ngày 28/11 cùng năm. Nếu cùng mã, Python mới so sánh thời điểm. Chuỗi YYYY-MM-DD HH:MM có các trường viết đủ chữ số nên thứ tự chuỗi trùng thứ tự thời gian.

Với KH03, xét khoảng từ 2026-12-01 09:30 đến trước 2026-12-02 10:05.

- lower_bound tại (customer, start) trả 2. Đơn GH507 đúng giờ bắt đầu nên được lấy.
- lower_bound tại (customer, end) trả 3. Lát cắt orders[2:3] dừng trước GH611, đơn đúng giờ kết thúc.

Dùng upper_bound ở mốc cuối sẽ lấy cả các đơn đúng giờ end. Khi start bằng end, hai vị trí trùng nhau nên kết quả rỗng.

## 5. Bộ dữ liệu thử

Dùng danh sách mẫu ở mục 3, trừ khi có ghi khác. Cặp chỉ số được ghi theo thứ tự (lower_bound, upper_bound). Các mốc ngày trong bảng thuộc năm 2026.

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| Tra hai biên và orders_of với KH03 | (1, 4), ['GH322', 'GH507', 'GH611'] | (1, 4), ['GH322', 'GH507', 'GH611'] |
| summary với KH07 | KH07: 2 đơn, đầu tiên GH455, gần nhất GH620 | KH07: 2 đơn, đầu tiên GH455, gần nhất GH620 |
| KH04 nằm giữa hai nhóm | (4, 4), [] | (4, 4), [] |
| KH00 nhỏ hơn mọi mã | (0, 0), [] | (0, 0), [] |
| KH09 lớn hơn mọi mã | (7, 7), [] | (7, 7), [] |
| KH03 từ 01/12 09:30 đến trước 02/12 10:05 | ['GH507'] | ['GH507'] |
| KH03 từ 01/12 00:00 đến trước 03/12 00:00 | ['GH507', 'GH611'] | ['GH507', 'GH611'] |
| KH03, hai mốc cùng 01/12 09:30 | [] | [] |
| KH03 từ 2026-12-03 đến 2026-12-01 | Khoảng thời gian không hợp lệ: 2026-12-03 - 2026-12-01 | Khoảng thời gian không hợp lệ: 2026-12-03 - 2026-12-01 |
| orders_of([], "KH01") | [] | [] |
| So sánh dữ liệu sau khi tra cứu với bản sao từng dict | Danh sách và các dict giữ nguyên | Giữ nguyên |
| 20.000 lượt orders_of trên 200.000 đơn, hạt giống 19 | Dưới 2 giây, truy vấn đầu khớp kết quả duyệt tuần tự | Khoảng 0,52 giây, truy vấn đầu khớp |

Đo trên Python 3.12.16, Linux. Thời gian chỉ tính phần tra cứu theo bộ kiểm thử, không tính bước tạo đơn và danh sách mã khách.

## 6. Độ phức tạp

Gọi n là tổng số đơn, k là số đơn của khách và m là số đơn của khách trong khoảng cần tìm (m ≤ k). Coi độ dài mã và thời điểm có giới hạn. Bộ nhớ bên dưới tính cả kết quả.

| Hàm | Thời gian xấu nhất | Bộ nhớ | Giải thích |
|---|---|---|---|
| lower_bound | O(log n) | O(1) | Thu hẹp khoảng tìm kiếm còn khoảng một nửa mỗi bước. |
| upper_bound | O(log n) | O(1) | Tìm biên sau nhóm bằng vòng lặp. |
| orders_of | O(log n + k) | O(k) | Tìm hai biên rồi cắt và lấy mã của k đơn. |
| orders_in_period | O(log n + m) | O(m) | Tìm hai biên theo tuple, chỉ lấy m đơn trong khoảng. Khoảng ngược trả ngay trong O(1). |
| summary | O(log n) | O(1) | Lấy hiệu hai biên và đọc trực tiếp đơn đầu, đơn cuối. |

Duyệt toàn bộ danh sách mất O(n) cho mỗi lần tra, kể cả khi khách không có đơn. Tìm hai biên giúp bỏ qua các nhóm khách khác. Nếu một khách có cả n đơn, việc trả đủ mọi mã vẫn mất O(n), nhưng summary chỉ cần hai vị trí nên vẫn mất O(log n).
