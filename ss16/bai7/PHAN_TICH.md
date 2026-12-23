# Phân tích và thiết kế: lịch hẹn Vinmec

## 1. Input / Output

| Chức năng       | Dữ liệu nhập (kiểu)            | Kết quả in ra khi hợp lệ                              | Thông báo trong các bẫy                                                                                                                 |
| ----------------- | ---------------------------------- | --------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------- |
| Xem lịch         | "1" (str)                          | 1. 07:45 &#124; VM1002                                    | Không còn lịch hẹn                                                                                                                      |
| Thêm lịch       | "2", mã hẹn và giờ khám (str) | Đã thêm, đứng thứ 1 trong lịch                     | Lỗi: Mã hẹn phải có dạng VM và 4 chữ sốLỗi: Mã hẹn đã có: VM1001Lỗi: Giờ khám phải có dạng HH:MM từ 07:00 đến 17:00 |
| Gọi bệnh nhân  | "3" (str)                          | Mời bệnh nhân VM1005 (hẹn 07:00)                      | Lỗi: Không còn lịch hẹn                                                                                                                |
| Đổi giải pháp | "4", sau đó "1" hoặc "2" (str)  | Đang dùng giải pháp 1 hoặc Đang dùng giải pháp 2 | Lỗi: Giải pháp phải là 1 hoặc 2                                                                                                       |
| Đo thời gian    | "5" (str)                          | Bảng thời gian thêm 100, 200, 400 lịch hẹn theo ms   | Phép đo dùng lịch riêng, giữ nguyên lịch khám                                                                                      |
| Thoát            | "6" (str)                          | Tạm biệt!                                               | Chương trình kết thúc                                                                                                                  |
| Chọn sai         | Ví dụ "0" (str)                  | In lại menu                                              | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.                                                                              |

## 2. Luồng chương trình

1. Tạo lịch mẫu gồm 4 lịch hẹn bằng make_schedule(), mặc định dùng ScheduleV2.
2. In menu và đọc lựa chọn. Khi xem lịch, lấy bản sao bằng snapshot() và đánh số từ 1.
3. Khi thêm, chuẩn hóa mã, kiểm tra trùng mã rồi kiểm tra giờ. Nếu hợp lệ, thêm và in vị trí mới. Khi gọi, lấy cặp đầu tiên và bỏ mã khỏi tập mã đang chờ.
4. Khi đổi giải pháp, đọc menu phụ và truyền bản sao lịch vào lớp được chọn. Hàm khởi tạo dựng lại tập mã. Nếu lựa chọn sai, giữ nguyên đối tượng cũ.
5. Khi đo, tạo dữ liệu trước khi bấm giờ. Mỗi giải pháp bắt đầu với lịch rỗng và nhận cùng chuỗi lịch hẹn.
6. Sau mỗi thao tác hoặc lỗi, quay lại menu. Chọn 6 để kết thúc.

## 3. Hai giải pháp: ý tưởng, hình, mã giả

Cả hai dùng list chứa các cặp (giờ, mã) và set chứa mã đang chờ. Do giờ có dạng HH:MM và mã có độ dài cố định, có thể so sánh trực tiếp hai tuple. Nếu giờ trùng, Python so mã. Ví dụ VM1001 đứng trước VM1004 lúc 08:30.

Giải pháp 1 thêm vào cuối rồi dùng Selection Sort để xếp lại toàn bộ lịch. Giải pháp 2 tìm vị trí chèn bằng tìm kiếm nhị phân trên lịch đang có.

```mermaid
flowchart TD
    A["Thêm VM1005 lúc 07:00 vào lịch mẫu"] --> B["V1 thêm vào cuối rồi xếp lại 5 lịch"]
    A --> C["V2 tìm được chỉ số 0 rồi chèn vào đầu"]
    B --> D["1. 07:00 VM1005"]
    C --> D
    D --> E["2. 07:45 VM1002"] --> F["3. 08:30 VM1001"] --> G["4. 08:30 VM1004"] --> H["5. 10:15 VM1003"]
```

Mã giả sau khi kiểm tra dữ liệu và tạo cặp mới x = (giờ, mã)

```text
V1:
    Thêm x vào cuối lịch và ghi mã vào set
    Với mỗi i từ 0 đến độ dài lịch - 2:
        Tìm vị trí nhỏ nhất theo (giờ, mã) trong đoạn từ i đến cuối
        Đổi chỗ phần tử tại i với phần tử vừa tìm
    Trả chỉ số của x cộng 1

V2:
    left = 0, right = độ dài lịch
    Khi left < right:
        mid = (left + right) // 2
        Nếu lịch[mid] < x thì left = mid + 1
        Ngược lại right = mid
    Chèn x tại left và ghi mã vào set
    Trả left + 1
```

## 4. Số phép so sánh mỗi lần thêm

Gọi n là số lịch trước khi thêm. Chỉ tính các lần so sánh giữa hai lịch hẹn trong bước xếp hoặc tìm vị trí.

- V1 xếp n + 1 phần tử nên so sánh n + (n − 1) + ... + 1 = n(n + 1)/2 lần. Sau đó index() dò thêm tối đa n + 1 phần tử để trả vị trí.
- V2 tìm vị trí với tối đa ⌈log₂(n + 1)⌉ lần so sánh. Chèn đầu list phải dịch n tham chiếu nên thời gian xấu nhất vẫn là O(n).
- Với 4 lịch mẫu, thêm VM1005 lúc 07:00 cần 10 lần so sánh khi xếp ở V1. V2 xét lần lượt các chỉ số 2, 1, 0 rồi chèn vào đầu sau 3 lần so sánh.

## 5. So sánh 5 tiêu chí và số đo

| Tiêu chí                | Giải pháp 1                                                 | Giải pháp 2                                                              |
| ------------------------- | ------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Tốc độ mỗi lần thêm | O(n²)                                                        | O(n) xấu nhất                                                            |
| Bộ nhớ                  | O(n) cho list và set                                         | O(n) cho list và set                                                      |
| Dễ đọc                 | Hai vòng lặp chọn phần tử nhỏ nhất                     | Cần hiểu khoảng tìm kiếm [left, right)                                |
| Dễ bảo trì             | Phải kiểm tra giới hạn vòng lặp và vị trí đổi chỗ | Dùng lại các phương thức của V1, cần giữ lịch luôn có thứ tự |
| Phù hợp bối cảnh      | Lịch ít thay đổi, dùng làm mốc so sánh                | Nhận lịch liên tục, tận dụng thứ tự sẵn có                       |

| Số lịch thêm | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
| --------------: | -----------------: | -----------------: |
|             100 |                7.5 |                0.1 |
|             200 |               57.5 |                0.4 |
|             400 |              499.6 |                0.5 |

Phiên bản Python, máy đo: Python 3.15.2 - 13th Gen Intel(R) Core(TM) i5-13420H , 15.710807800293 , Microsoft Windows 11 Home Single LanguagePython 3.12.16, Linux, Intel Xeon Platinum 857. Đây là số đo trong môi trường chạy thử, mỗi cách đo một lần với timeit, hạt giống 7. Kết quả làm tròn đến 0,1 ms.

Bảng đo toàn bộ quá trình thêm từ lịch rỗng. Khi số lịch tăng gấp đôi, thời gian V1 tăng khoảng 7,7 rồi 8,7 lần, gần mức 8 lần dự kiến khi cộng dồn chi phí bậc hai của từng lần thêm. V2 mất tối đa O(n²) cho cả n lần thêm. Các số đo V2 dưới 1 ms nên việc làm tròn ảnh hưởng nhiều đến tỷ lệ.

## 6. Lựa chọn

Chọn ScheduleV2 vì mỗi lần thêm chỉ cần tìm vị trí của một lịch mới. Với 400 lịch, V2 mất 0,5 ms trong lần đo này, còn V1 mất 499,6 ms. V2 cũng đạt kiểm thử thêm 5.000 lịch trong giới hạn 2 giây. Cả hai vẫn cần dịch các phần tử khi gọi bệnh nhân đầu tiên bằng pop(0).
