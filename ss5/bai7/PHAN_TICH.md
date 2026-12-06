# Phân tích và thiết kế: đổi tiền Tết Vietcombank

## 1. Input / Output

| Chức năng                     | Dữ liệu nhập (kiểu)                                         | Kết quả in ra khi hợp lệ                                                                                             | Thông báo trong các bẫy                                                                                                                                                     |
| ------------------------------- | --------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1. Phương án ít tờ nhất   | Số tiền (str, chuyển sang int)                               | Đổi: 3 tờ 500.000đ, 1 tờ 200.000đ, 1 tờ 50.000đ, 1 tờ 20.000đ, 1 tờ 10.000đ với 1.780.000đ; lưu lịch sử | 10.000đ lấy 1 tờ; bỏ mệnh giá 0 tờ. Số tiền sai báo lỗi (*) và không lưu.                                                                                         |
| 2. Số cách đổi              | Giải pháp (str: 1 hoặc 2), số tiền (str, chuyển sang int) | Có 451 cách đổi 500.000đ.                                                                                           | 10.000đ: 1 cách; 20.000đ: 2 cách; 30.000đ: 2 cách; 3.000.000đ: 393119 cách (V2 dưới 1 giây). Số tiền sai báo lỗi (*); menu phụ sai: Lựa chọn không hợp lệ. |
| 3. Lịch sử đổi trong phiên | Không cần nhập thêm; history (list)                         | Đã đổi: 1.780.000đ - ...                                                                                            | Chưa có lượt đổi nào. nếu danh sách rỗng.                                                                                                                             |
| 4. Đo so sánh hai giải pháp | Bộ số tiền (tuple[int]): 500000, 1000000, 1500000            | Bảng số tiền và thời gian hai giải pháp (ms)                                                                      | Số đo thay đổi tùy máy; không tăng giới hạn đệ quy.                                                                                                                 |
| 5. Thoát                       | Lựa chọn 5 (str)                                              | Chúc mừng năm mới! Hẹn gặp lại.                                                                                   | Kết thúc chương trình; lịch sử chỉ lưu trong phiên.                                                                                                                   |
| Menu chính sai                 | Chuỗi ngoài 1–5                                              | Không thực hiện chức năng                                                                                           | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.                                                                                                                  |

(*) Lỗi: Số tiền phải là bội của 10.000đ, từ 10.000đ đến 3.000.000đ (ví dụ: 15000, 3500000, số âm, 0, số thập phân, chữ hoặc chuỗi rỗng).

Hai cách chỉ khác thứ tự đưa tờ tiền được tính là một cách. Ví dụ 30.000đ có hai cách: ba tờ 10.000đ hoặc một tờ 20.000đ và một tờ 10.000đ. Trạng thái nội bộ amount = 0 có một cách đổi (không lấy tờ nào), nhưng không phải đầu vào hợp lệ của menu.

## 2. Luồng chương trình

```
Khởi tạo history = []
Lặp:
    In menu, đọc lựa chọn
    1: kiểm tra tiền -> fewest_notes -> in phương án -> lưu history
    2: đọc giải pháp; nếu sai báo lỗi và quay về menu
       kiểm tra tiền -> gọi hàm tương ứng -> in số cách
    3: in history hoặc thông báo rỗng
    4: benchmark(AMOUNTS) -> in bảng ms
    5: in lời chào -> thoát
    Khác: báo lựa chọn không hợp lệ
    Nếu ValueError: in lỗi số tiền rồi tiếp tục
```

Chỉ chức năng 1 ghi lịch sử vì chức năng 2 chỉ tra cứu số cách. Lịch sử lưu trong RAM theo yêu cầu phiên làm việc. Các hàm nghiệp vụ không nhập hoặc in dữ liệu.

Phương án ít tờ nhất (tham lam kết hợp đệ quy):

Tại mỗi mệnh giá, dùng divmod để lấy số tờ tối đa và phần tiền còn lại. Gọi đệ quy với mệnh giá tiếp theo. Với bộ mệnh giá 1–2–5 theo các bậc thập phân đã cho, cách tham lam cho số tờ tối thiểu; không khẳng định điều này cho mọi bộ mệnh giá tùy ý. Có thể kiểm chứng bằng quy hoạch động tìm số tờ tối thiểu trên toàn bộ 300 số tiền hợp lệ.

## 3. Hai giải pháp đếm số cách đổi

### Giải pháp 1 (cây lời gọi với 50.000đ)

Gọi F(a,i) là số cách đổi a bằng các mệnh giá từ chỉ số i. Hai nhánh không giao nhau: dùng ít nhất một tờ DENOMS[i] (trừ tiền, giữ i), hoặc không dùng tờ nào của mệnh giá đó (tăng i). Vì không quay lại mệnh giá đã bỏ nên không đếm trùng hoán vị.

Cây lời gọi với 50.000đ

Đơn vị 10.000đ, chỉ số 0..5 tương ứng 50,20,10,5,2,1. Các nhánh âm trả 0; dưới đây gộp các chuỗi nhánh bỏ mệnh giá lớn và các nhánh âm để dễ nhìn.

Các nhánh bỏ mệnh giá 1 khi tiền còn dương đều đến F(a,6)=0 (lược bỏ trong cây). Kết quả 4 cách: 1 tờ 50.000; 5 tờ 10.000; 1 tờ 20.000 + 3 tờ 10.000; 2 tờ 20.000 + 1 tờ 10.000.

F(1,5), F(2,5), F(3,5) xuất hiện nhiều lần nhưng không được lưu kết quả. Khi số tiền tăng, số lời gọi trùng tăng mạnh. Đặt A = amount/10000, m = số mệnh giá: độ sâu tối đa O(A+m); thời gian có cận trên thô O(2^(A+m)), không phải khẳng định tăng theo hàm mũ theo A khi m cố định. Bộ nhớ phụ O(A+m) do stack.

### Giải pháp 2

Chuẩn hóa số tiền về đơn vị 10.000đ để giảm kích thước mảng. dp[s] là số cách đổi s bằng các mệnh giá đã xét. dp[0]=1, các vị trí khác ban đầu bằng 0. Duyệt mệnh giá ở vòng ngoài, tổng tiền tăng dần ở vòng trong để dùng được nhiều tờ cùng mệnh giá mà không đếm trùng thứ tự.

Minh họa với 50.000đ

DP không có cây gọi đệ quy; các trạng thái của cây F được thay thế bằng cập nhật bảng. Mệnh giá lớn hơn 50.000 không làm thay đổi bảng.

| Mệnh giá đã xử lý | 0 | 10k | 20k | 30k | 40k | 50k |
| ----------------------- | -: | --: | --: | --: | --: | --: |
| Khởi tạo              | 1 |   0 |   0 |   0 |   0 |   0 |
| 50k                     | 1 |   0 |   0 |   0 |   0 |   1 |
| 20k                     | 1 |   0 |   1 |   0 |   1 |   1 |
| 10k                     | 1 |   1 |   2 |   2 |   3 |   4 |

Kết quả dp[5]=4, giống giải pháp 1. Với 3 triệu, chỉ cần 301 phần tử và tối đa 6×300 lượt cập nhật. Thời gian O(mA), bộ nhớ phụ O(A), không đệ quy. Hàm tạo bảng mới mỗi lần nên không cần xóa cache khi benchmark.

## 4. So sánh

Quy ước A = số tiền / 10.000, m = số mệnh giá (m = 6).

| Tiêu chí                  | Giải pháp 1                                        | Giải pháp 2                                       |
| --------------------------- | ---------------------------------------------------- | --------------------------------------------------- |
| Tốc độ (số đo)         | 116,423 ms với 1.500.000đ; nhiều lời gọi trùng | 0,030 ms với 1.500.000đ; O(mA)                    |
| Bộ nhớ phụ               | O(A + m), lưu các khung gọi hàm                  | O(A), mảng DP một chiều                          |
| Độ sâu đệ quy          | O(A + m)                                             | Không đệ quy                                     |
| Độ dễ đọc              | Ngắn, dễ hiểu theo hai nhánh                     | Cần hiểu ý nghĩa dp và thứ tự duyệt         |
| Phù hợp quầy đổi tiền | Phù hợp minh họa và số tiền nhỏ               | Phù hợp xử lý thực tế, kể cả số tiền lớn |

Phiên bản Python, máy đo: Python 3.13.5, Linux x86_64 (môi trường chạy của ChatGPT), giới hạn đệ quy 1000. Đo bằng timeit với number=1, không tính thời gian nhập/xuất.

| Số tiền   | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
| ----------- | ------------------ | ------------------ |
| 500.000đ   | 1.064580           | 0.015305           |
| 1.000.000đ | 18.180318          | 0.022580           |
| 1.500.000đ | 116.422899         | 0.030104           |

Giải pháp 2 tính 3.000.000đ được 393119 cách, trung bình 0,084128 ms/lần (100 lần đo riêng), đáp ứng giới hạn 1 giây. Các số đo trên cần được cập nhật khi chạy trên máy cá nhân nếu giảng viên yêu cầu.

Lựa chọn và lý do: Em chọn giải pháp 2 (quy hoạch động) vì mỗi trạng thái được xử lý theo từng mệnh giá, tránh tính lại các bài toán con, tốc độ nhanh và không phụ thuộc vào giới hạn đệ quy. Giải pháp 1 vẫn được giữ để so sánh. Không tăng giới hạn đệ quy vì việc này không giải quyết nguyên nhân tính toán trùng lặp.
