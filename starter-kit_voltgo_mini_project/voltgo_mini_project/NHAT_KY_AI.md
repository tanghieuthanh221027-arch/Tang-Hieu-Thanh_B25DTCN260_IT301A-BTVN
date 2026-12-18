# Nhật ký dùng AI – VoltGo Station

## 1. Phiên hỗ trợ

Codex đã đọc SRS, đối chiếu mã hiện có, sửa FR-06, FR-08, FR-09, FR-10, kiểm tra nhóm B và soạn báo cáo. Ở lượt tiếp theo, Codex sửa dòng assert dang dở và bổ sung 7 hàm kiểm thử trong test_cua_toi.py. FR-04 có sử dụng AI, trái với yêu cầu AI-0 của SRS. Hai tệp ctdl.py và lich_sac.py được giữ nguyên. Chưa có liên kết chia sẻ cuộc trò chuyện.

## 2. Đánh giá mã gốc

| Hàm | Quyết định | Dữ liệu đã chạy | Căn cứ |
|---|---|---|---|
| ai_tong_kwh | Giữ | Danh sách rỗng cho 0, các phiên 2, 3, 5 kWh cho 10 | Cộng đúng trong một lượt |
| ai_bo_phien_xong | Sửa bằng bo_phien_xong | Ba phiên 2, 3, 5 kWh có trạng thái xong, xong, cho. Hàm gốc còn 3 và 5, bản sửa chỉ còn 5 và đầu vào vẫn đủ ba phiên | Xoá khi đang duyệt làm bỏ sót phiên xong thứ hai |
| ai_dem_luot | Giữ cho báo cáo nhỏ | A, B, A cho [(A, 2), (B, 1)] | Đúng thứ tự xuất hiện đầu tiên, nhưng chi phí bậc hai khi nhiều biển khác nhau |

## 3. Kiểm chứng nhóm B

- Xếp năm xe pin 0, 19, 1, 2, 3 và hai xe pin 20, 100. Số xe phải là (5, 2). Mã ban đầu trả ngược hai số. Sau sửa, thứ tự gọi là U1, U2, U3, T1, U4, U5, T2 và lịch sử chỉ còn năm xe cuối.
- Kiểm tra 0, 10, 30 và 35 kWh cho 0, 35000, 115000 và 137500 đồng. Với bảng [(2, 1), (3, 2), (None, 5)], 8 kWh cho 23 đồng.
- Chạy menu với lựa chọn x, biển sai, pin -1 và 201 kWh rồi nhập 35 kWh. Chương trình tiếp tục và in 137.500đ. Đã bỏ ký hiệu đ thừa vì dinh_dang_tien tự thêm đơn vị.
- Chức năng 10 đã đo ba kích thước, làm tròn đến một chữ số thập phân. Kết quả nằm trong PHAN_TICH.md.
- Codex chạy 9 test công khai đều đạt. Lần chạy toàn bộ dừng khi thu thập test tại dòng 114 của test_cua_toi.py. Sau khi sửa, pytest chạy thành công 21/21 test (12 cá nhân và 9 công khai) trong 0,17 giây.

