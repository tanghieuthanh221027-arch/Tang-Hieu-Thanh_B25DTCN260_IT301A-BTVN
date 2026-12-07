
# Phân tích và thiết kế: hoạt động mới nhất trước

## 1. Input / Output

| Hàm                          | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ                        | Trả về trong các bẫy                          |
| ----------------------------- | ---------------------------- | -------------------------------------------- | ------------------------------------------------- |
| `latest_first_v1(events)`   | List                         | List mới theo thứ tự mới nhất trước   | List rỗng trả [], giữ nguyên sự kiện trùng |
| `latest_first_v2(events)`   | List                         | List mới theo thứ tự mới nhất trước   | List rỗng trả [], giữ nguyên sự kiện trùng |
| `recent_message(events, k)` | List chuỗi, số nguyên     | Chuỗi thông báo k hoạt động mới nhất | Xử lý k ≤ 0, k > n và list rỗng              |

## 2. Giải pháp 1

Ý tưởng:Duyệt danh sách từ đầu đến cuối, sử dụng insert(0 , event) để chèn từng sự kiện vào đầu danh sách kết quả

Minh họa trên ví dụ ở mục 1:[] → [A] → [B, A] → [C, B, A] → [D, C, B, A]

Mã giả:

BẮT ĐẦU
    Khởi tạo result = []

    VỚI mỗi event trong events:
        Chèn event vào vị trí 0 của result

    Trả về result
KẾT THÚC

## 3. Giải pháp 2

Ý tưởng:Duyệt danh sách từ chỉ số cuối cùng về chỉ số 0, sử dụng append() để thêm từng sự kiện vào cuối danh sách kết quả

Minh họa trên ví dụ ở mục 1:[] → [D] → [D, C] → [D, C, B] → [D, C, B, A]

Mã giả:

BẮT ĐẦU
    Khởi tạo result = []

    VỚI i từ độ dài events - 1 giảm dần về 0:
        Lấy event tại vị trí i
        Thêm event vào cuối result

    Trả về result
KẾT THÚC

## 4. Đo thời gian và số thao tác

| Kích thước | Giải pháp 1 (giây) | Giải pháp 2 (giây) | Số thao tác GP1 | Số thao tác GP2 |
| ------------- | --------------------- | --------------------- | ----------------- | ----------------- |
| 25.000        | 0,059941              | 0,000602              | 312.487.500       | 25.000            |
| 50.000        | 0,239795              | 0,001309              | 1.249.975.000     | 50.000            |
| 100.000       | 0,954085              | 0,002505              | 4.999.950.000     | 100.000           |

Phiên bản Python và máy đo:Python 3.15.2

## 5. So sánh

| Tiêu chí                        | Giải pháp 1          | Giải pháp 2                        |
| --------------------------------- | ---------------------- | ------------------------------------ |
| Thời gian (Big-O)                | O(n²)                 | O(n)                                 |
| Bộ nhớ phụ (Big-O)             | O(n)                   | O(n)                                 |
| Kết quả đo (100.000 sự kiện) | 0,954085 giây         | 0,002505 giây                       |
| Dễ đọc, dễ bảo trì          | Đơn giản, dễ hiểu | Dễ hiểu, cần xác định chỉ số |
| Phù hợp với bối cảnh         | Dữ liệu nhỏ         | Dữ liệu lớn                       |

Giải pháp được chọn và lý do: Chọn giải pháp 2 vì có độ phức tạp O(n), không phải dịch chuyển các phần tử khi chèn và có tốc độ xử lý nhanh hơn. Phù hợp với ứng dụng Grab có số lượng sự kiện lớn

## 6. Chạy tay

Với `events = ["A", "B", "C", "D"]`:

| Bước     | Giải pháp 1    | Giải pháp 2    |
| ---------- | ---------------- | ---------------- |
| Khởi tạo | `[]`           | `[]`           |
| 1          | `[A]`          | `[D]`          |
| 2          | `[B, A]`       | `[D, C]`       |
| 3          | `[C, B, A]`    | `[D, C, B]`    |
| 4          | `[D, C, B, A]` | `[D, C, B, A]` |

Số tham chiếu phải dịch: 

* Giải pháp 1: 0 + 1 + 2 + 3 = 6.
* Giải pháp 2: 0 lượt dịch chuyển do chèn đầu
