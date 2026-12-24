
# Đề xuất và phân tích giải pháp: bảng giờ toàn mạng

## 1. Input / Output

| Hàm               | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ                                                            | Trả về trong các bẫy                                                                                           |
| ------------------ | ---------------------------- | -------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------ |
| merge_schedules_v1 | List lịch bến              | List mới gồm tất cả chuyến theo giờ, ưu tiên bến trước khi bằng giờ | Không bến hoặc toàn lịch trống trả []. Một bến trả bản sao. Số bến lẻ vẫn trộn đến hết.         |
| merge_schedules_v2 | List lịch bến              | Cùng kết quả V1, không sửa đầu vào                                       | Hai trường hợp rỗng trả []. Một bến trả bản sao. Khi số bến lẻ, nửa phải nhận thêm một bến.      |
| network_board      | List lịch bến              | Chuỗi ghi tổng số chuyến, giờ và bến đầu, cuối                         | [] trả “Không có bến”. [[], []] trả “Không có chuyến”. Khi trùng giờ muộn nhất, lấy chuyến đứng cuối. |

## 2. Giải pháp 1: ý tưởng, minh họa, giải thuật từng bước

Trộn lần lượt từ bến đầu đến bến cuối. Mỗi lượt phải chép lại các chuyến đã gộp ở lượt trước. Với ba bến, trộn MĐ và MT thành 5 chuyến rồi trộn với AS thành 8 chuyến

- B1. Nếu không có bến, trả []
- B2. Sao chép lịch đầu tiên vào result
- B3. Với từng bến từ chỉ số 1, gán result = merge(result, schedules[i])
- B4. Trả result

## 3. Giải pháp 2: ý tưởng, minh họa, giải thuật từng bước

Chia đôi dãy bến thành hai nhóm liên tiếp, gộp từng nhóm bằng đệ quy rồi trộn hai kết quả. Với ba bến, nhóm trái là MĐ, nhóm phải gồm MT và AS. Trộn MT với AS trước rồi trộn kết quả với MĐ ở bên trái

- B1. Không có bến thì trả []. Một bến thì trả bản sao lịch bến đó
- B2. Tính mid = len(schedules) // 2
- B3. Gộp đệ quy các bến trước mid và các bến từ mid đến cuối
- B4. Trả merge(left, right). Bến tại mid luôn thuộc nhóm phải nên không mất bến khi chia lẻ

## 4. Số phần tử được chép và số đo

| k bến | Giải pháp 1 (đếm) | Giải pháp 2 (đếm) | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
| ------ | --------------------- | --------------------- | ------------------ | ------------------ |
| 16     | 27000                 | 12800                 | 2.0                | 0.8                |
| 64     | 415800                | 76800                 | 31.2               | 5.3                |
| 256    | 6579000               | 409600                | 553.2              | 34.9               |
| 512    | 26265400              | 921600                | 2218.5             | 64.0               |

Phiên bản Python, máy đo: Python 3.15.2 - 13th Gen Intel(R) Core(TM) i5-13420H , 15.710807800293 , Microsoft Windows 11 Home Single Language

## 5. Quy định cùng giờ

Điều kiện left[i][0] <= right[j][0] chọn phần tử bên trái khi giờ bằng nhau. V1 luôn đặt các bến đã gộp ở bên trái bến mới. V2 luôn đặt nhóm bến có chỉ số nhỏ hơn bên trái. Do từng nhóm đã giữ đúng thứ tự, phép trộn tiếp tục giữ quy định này

Lúc 05:30, MĐ trước MT. Lúc 22:00, MĐ trước AS. Nếu A, B, C cùng có chuyến 08:00 mà trộn A với C trước, sau đó trộn nhóm AC với B thì được A, C, B. Đặt B ở trái lại cho B, A, C. Cả hai đều sai vì merge chỉ so giờ

## 6. So sánh theo 5 tiêu chí

| Tiêu chí               | Giải pháp 1                               | Giải pháp 2                                                               |
| ------------------------ | ------------------------------------------- | --------------------------------------------------------------------------- |
| Thời gian (Big-O)       | O(mk²)                                     | O(mk log k)                                                                 |
| Bộ nhớ phụ (Big-O)    | O(N) cho các lịch trung gian              | O(N + k) gồm các lịch trung gian và lát cắt, ngăn xếp sâu O(log k) |
| Kết quả đo            | 12.553,2 ms với 512 bến                   | 370,6 ms với 512 bến                                                      |
| Dễ đọc, dễ bảo trì | Một vòng lặp, dễ theo dõi              | Cần hiểu đệ quy, điều kiện dừng và thứ tự hai nửa               |
| Phù hợp bối cảnh     | Ít bến, ví dụ ba bến trong thành phố | Hàng trăm bến, thường xuyên cập nhật bảng                          |

## 7. Lựa chọn và lý do

Chọn V2 cho network_board. Với 512 bến, V2 chép ít hơn V1 khoảng 28,5 lần. Đo riêng network_board trên 102.400 chuyến mất 309,1 ms, dưới giới hạn 2 giây

## 8. Chạy tay ba bến

| Cách | Lần gọi        | Kết quả                                                                           |
| ----- | ---------------- | ----------------------------------------------------------------------------------- |
| V1    | AB = merge(A, B) | [05:30 MĐ, 05:30 MT, 09:15 MĐ, 13:00 MT, 22:00 MĐ]                               |
| V1    | merge(AB, C)     | [05:30 MĐ, 05:30 MT, 07:00 AS, 09:15 MĐ, 13:00 MT, 22:00 MĐ, 22:00 AS, 23:30 AS] |
| V2    | BC = merge(B, C) | [05:30 MT, 07:00 AS, 13:00 MT, 22:00 AS, 23:30 AS]                                  |
| V2    | merge(A, BC)     | [05:30 MĐ, 05:30 MT, 07:00 AS, 09:15 MĐ, 13:00 MT, 22:00 MĐ, 22:00 AS, 23:30 AS] |
