# Phân tích và thiết kế: Heo đất góp tăng dần

## 1. Input / Output

| Hàm                 | Trường hợp thường                                              | Bẫy 1: đã đủ         | Bẫy 2: tháng nghỉ góp                                              | Bẫy 3: không bao giờ đạt                               | Bẫy 4: 600 tháng                                              | Bẫy 5: dữ liệu sai                                        |
| -------------------- | ------------------------------------------------------------------- | ------------------------- | ---------------------------------------------------------------------- | ----------------------------------------------------------- | --------------------------------------------------------------- | ------------------------------------------------------------ |
| `savings_schedule` | list                                                                | []                        | tháng nghỉ vẫn có trong lịch, số dư giữ nguyên                | None                                                        | đúng 600 tháng: list 600 phần tử; quá 600:None            | không kiểm tra                                             |
| `months_needed`    | int = độ dài lịch                                               | 0                         | tính cả tháng nghỉ: 11                                             | None                                                        | 600 hoặc None                                                  | không kiểm tra                                             |
| `plan_message`     | "Cần 5 tháng , tháng cuối góp 800000 số dư 5000000" | "Đã đủ mục tiêu" | "Cần 11 tháng , tháng cuối góp 800000 , số dư 3600000" | "Không đạt mục tiêu trong 600 tháng , góp thêm" | như trên, mục tiêu 1.000 tỷ góp 1.000đ ra "không đạt" | goal <= 0 / balance < 0 -> dữ liệu không hợp lệ |

## 2. Ba câu hỏi kiểm tra; độ sâu call stack; hàm viết bằng vòng lặp

| Hàm             | Cơ sở                                              | Phần ghép                                                                                                                        | Tiến về cơ sở                                         | Độ sâu lớn nhất |
| ---------------- | ---------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------- | -------------------- |
| savings_schedule | không có                                          | thêm (tháng , số dư) vào list sau mỗi tháng                                                                          | biến month chạy 1 -> 600                             | 1 khung              |
| months_needed    | không có                                          | len(lịch) , giữ None nếu lịch là None                                                                                  | không có                                               | 2 khung              |
| plan_message     | không có                                          | ghép chuỗi từ tháng cuối của lịch                                                                                           | không có                                               | 2 khung              |
| savings_schedule | balance >= goal trả []<br />month > 600 trả None | đặt (tháng này , số dư tháng này) lên đầu lịch của các tháng sau; nếu kết quả con là None thì trả None | month tăng 1 sau mỗi lần gọi , tiến về 601 | 601 khung            |

## 3. Đệ quy hay vòng lặp cho savings_schedule; giới hạn 600 tháng



Chọn vòng lặp vì:

* Giới hạn 600 tháng khiến bản đệ quy sâu tới 601 khung, trong khi giới hạn mặc định của Python là 1000. Chạy được nhưng chỉ còn dư khoảng 400 khung, và nếu hàm được gọi từ sâu bên trong ứng dụng thì còn ít hơn nữa.
* Vòng lặp đã gọn và rõ, không tốn call stack, không phải chỉnh setrecursionlimit.
* Đo thực tế (mục nghiên cứu): bản đệ quy theo tháng chạy được 900 tháng nhưng báo RecursionError ở 1000 tháng với giới hạn mặc định, nên nếu nhóm nâng giới hạn kế hoạch thì bản đệ quy phải sửa còn vòng lặp thì không.

## 4. Chạy tay bẫy 2

| Tháng | Mức góp | Có góp? | Số dư |
| ------ | --------- | --------- | ------- |
| 1      | -200.000  | không    | 0       |
| 2      | -100.000  | không    | 0       |
| 3      | 0         | không    | 0       |
| 4      | 100.000   | có      | 100.000 |

## 5. Độ phức tạp

| Hàm             | Thời gian | Bộ nhớ                                                    |
| ---------------- | ---------- | ----------------------------------------------------------- |
| savings_schedule | O(n)       | O(n) cho list kết quả; call stack O(1) vì là vòng lặp |
| months_needed    | O(n)       | O(n) vì tạo lịch rồi lấy độ dài; call stack O(1     |
| plan_message     | O(n)       | O(n), cộng O(số chữ số) của `money`; call stack O(1) |

## Nghiên cứu mở rộng

Giới hạn độ sâu đệ quy, rủi ro khi nâng giới hạn:

`sys.getrecursionlimit()` cho biết số khung hàm lồng nhau tối đa mà Python cho phép (mặc định 1000); `sys.setrecursionlimit(n)` đổi số đó. Giới hạn này bảo vệ chương trình khỏi đệ quy vô hạn hoặc quá sâu: Python dừng sớm và báo `RecursionError`, một lỗi mà chương trình bắt được. Nếu nâng giới hạn quá cao, call stack thật của tiến trình hoặc bộ nhớ có thể cạn trước khi Python kịp chặn. Khi đó cả tiến trình bị hệ điều hành ngắt đột ngột (kiểu lỗi segmentation fault) mà không có `RecursionError` nào để bắt, nên đây là hậu quả không được báo trước.

| Giới hạn  | Độ sâu chạy được |
| ----------- | ----------------------- |
| mặc định | 998                     |
| 5.000       | 4998                    |

Phiên bản Python: 

Đề xuất khi nâng lên 5.000 tháng: giữ savings_schedule là vòng lặp và chỉ đổi LIMIT_MONTHS = 5000 , không đụng tới call stack. Nếu có người viết lại bằng đệ quy thì nên đổi về vòng lặp, thay vì tăng setrecursionlimit  cao hơn, vì nguy cơ tiến trình bị ngắt đột ngột nói trên.

Nguồn đã đọc:

1. `tài liệu Python, mục sys.getrecursionlimit và sys.setrecursionlimit (https://docs.python.org/3/library/sys.html)`
2. hỏi AI (Claude) để giải thích và soạn khung
