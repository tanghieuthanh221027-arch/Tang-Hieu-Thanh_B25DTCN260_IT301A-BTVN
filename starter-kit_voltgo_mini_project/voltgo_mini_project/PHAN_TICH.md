# Phân tích và thiết kế VoltGo Station

Lớp dự kiến IT301A (theo tên thư mục học phần). Chưa có họ tên và liên kết GitHub.

Máy đo dùng Intel Core i5-13420H, Windows build 26300 và Python 3.15.2 (64 bit).

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc                                 | Thao tác                               | Lý do                                                                                     | Phương án đã loại                                          |
| ----------- | ------------------------------------------ | --------------------------------------- | ------------------------------------------------------------------------------------------ | ---------------------------------------------------------------- |
| Xe đến    | Hai LinkedQueue                            | Kiểm tra trùng O(n), thêm cuối O(1) | Giữ thứ tự đến trong từng nhóm pin                                                  | list.pop(0) phải dịch các xe còn lại                        |
| Gọi xe     | Hai hàng FIFO và bộ đếm               | O(1)                                    | Sau ít nhất ba lượt ưu tiên, xe thường có mặt được gọi ngay                  | Ưu tiên tuyệt đối có thể khiến xe thường chờ vô hạn |
| Rời hàng  | Danh sách liên kết đơn                | Tìm O(n), tháo nút O(1)              | Giữ thứ tự các xe còn lại                                                            | Sao chép hàng cần thêm O(n) bộ nhớ                         |
| Lịch sạc  | list và hai LinkedStack                   | Đặt, huỷ O(n), chuyển bản ghi O(1) | Lưu vị trí huỷ để chèn lại đúng chỗ, thao tác gần nhất được đảo trước | Sao lưu toàn bộ lịch tốn O(n) cho mỗi phiên bản          |
| Vừa gọi   | deque(maxlen=5)                            | append O(1)                             | Tự bỏ xe cũ nhất khi đầy                                                             | list cần kiểm tra giới hạn và xoá đầu thủ công         |
| Tính tiền | Danh sách cặp và đệ quy theo chỉ số | O(b)                                    | Mỗi lần xử lý một bậc, dừng ở bậc đủ hoặc vô hạn                             | Cắt danh sách mỗi bước có thể sao chép O(b²) phần tử  |

## b 2. Độ phức tạp

n là số xe trong hai hàng hoặc số lịch đang xét. b là số bậc đã dùng. Bảng tính theo mô hình thao tác con trỏ của đề, bỏ qua chi phí thu hồi bộ nhớ.

| Phương thức                                     | Thời gian xấu nhất | Lý do                                                                    |
| -------------------------------------------------- | --------------------- | ------------------------------------------------------------------------- |
| LinkedQueue.enqueue, dequeue, peek, size, is_empty | O(1)                  | Truy cập trực tiếp đầu, cuối hoặc bộ đếm                        |
| LinkedQueue.roi_hang, to_list                      | O(n)                  | Có thể đi qua mọi nút                                                |
| LinkedStack.push, pop, peek, size, clear, is_empty | O(1)                  | Chỉ cập nhật hoặc đọc đỉnh và kích thước                      |
| LichSac.dat_lich, huy_lich                         | O(n)                  | Tìm biển số tuyến tính, xoá giữa còn phải dịch phần đuôi     |
| LichSac.hoan_tac, lam_lai                          | O(n)                  | Đảo hoặc lặp thao tác huỷ có thể chèn hoặc xoá tại đầu list |
| TramSac.xe_den, roi_hang                           | O(n)                  | Có thể phải tìm qua cả hai hàng                                     |
| TramSac.goi_xe, so_xe_cho                          | O(1)                  | Đọc bộ đếm, lấy tối đa một xe và cập nhật deque               |
| tien_sac                                           | O(b)                  | Mỗi bậc dùng một khung gọi hàm, tổng bộ nhớ phụ O(b)            |

## 3. Kết quả chức năng 10

```text
n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)
20000 | 25.8 | 1.7 | 0.4
40000 | 104.5 | 6.1 | 1.5
80000 | 481.4 | 6.5 | 1.8
```

Khi n tăng gấp đôi, thời gian của list tăng 4,05 rồi 4,61 lần vì mỗi lần xoá đầu phải dịch phần đuôi, tổng cộng O(n²). LinkedQueue tăng 3,59 rồi 1,07 lần và deque tăng 3,75 rồi 1,20 lần. Cả hai lấy đầu trong O(1) nên tổng thời gian lý thuyết là O(n), nhưng mỗi cỡ chỉ đo một lần nên tỉ lệ dao động. VoltGo dùng LinkedQueue cho hai hàng xe theo đề và deque cho lịch sử giới hạn, cũng là cấu trúc nhanh nhất trong cả ba lần đo.

## 4. Phản biện báo cáo cuối ngày

| Hàm             | Kết quả                      | Thời gian xấu nhất | Giải thích                                                                                                                                                     |
| ---------------- | ------------------------------ | --------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| ai_tong_kwh      | Đúng                         | O(n)                  | Cộng mỗi phiên một lần, kể cả phiên chưa xong, bộ nhớ phụ O(1)                                                                                       |
| ai_bo_phien_xong | Sai                            | O(n²)                | remove sửa đầu vào, dịch phần tử kế tiếp vào vị trí vừa duyệt nên có thể bỏ sót. bo_phien_xong duyệt một lần và tạo danh sách mới O(n) |
| ai_dem_luot      | Đúng thứ tự và số lượt | O(n²)                | Với n biển khác nhau, count quét n lần và danh sách biển đã thấy được dựng lại mỗi lượt. Bộ nhớ O(n)                                        |
