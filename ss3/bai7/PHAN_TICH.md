
# Phân tích và thiết kế: đối soát VNPAY

## 1. Input / Output

| Chức năng                   | Dữ liệu nhập (kiểu)                                         | Kết quả in ra khi hợp lệ                                                                                                                                                 | Thông báo trong các bẫy                                                                                                                                                                                                                                                |
| ----------------------------- | --------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Xem tóm tắt 2 sổ      | không                                                          | hệ thống : 5 giao dịch , tổng 4.299.000đ <br />ngân hàng : 5 giao dịch , tổng 3.793.000đ                                                               | số rỗng : 0 giao dịch , 0 đồng                                                                                                                                                                                                                                 |
| Thêm giao dịch             | chọn sổ : str <br />mã : str <br />số tiền : str | đã thêm VP1005 560.000đ . Sổ có 6 giao dịch                                                                                                                      | Mã sai dạng , trùng : "lỗi mã phải gồm VP và 4 chữ số trở lên" / "lỗi : Mã trùng" <br />số tiền : "lỗi : số tiền phải là số nguyên dương"<br />chọn sai lựa chọn : "lựa chọn không hợp lệ" |
| Đối soát                | chọn giải pháp : str                                      | "chỉ có ở hệ thống" : VP1005<br />"chỉ có ở ngân hàng" : VP1004<br />"lệch số tiền : VP1003 hệ thống 89000đ , ngân hàng 98000đ"  | "lựa chọn không hợp lệ"                                                                                                                                                                                                                                        |
| Đo so sánh 2 giải pháp | không                                                          | bảng , kèm hệ số tăng từ dòng thứ 2                                                                                                                       | không có                                                                                                                                                                                                                                                               |

## 2. Luồng chương trình

system, bank = make_books()
lặp:
    in menu chính, nhập lựa chọn
    1: in số giao dịch + tổng tiền của từng sổ
    2: chọn sổ (sai -> "Lựa chọn không hợp lệ.")
       nhập mã, số tiền -> add_tx
         lỗi (ValueError) -> in "Lỗi: ..." , sổ không đổi
         đúng -> in "Đã thêm <mã> <tiền>. Sổ có <n></n> giao dịch."
    3: chọn giải pháp (sai -> "Lựa chọn không hợp lệ.")
       gọi reconcile_v1 hoặc reconcile_v2 -> in ba nhóm
    4: với n = 1000, 2000, 4000: đo timeit hai giải pháp -> in bảng
    5: in "Đã lưu biên bản đối soát. Tạm biệt!", thoát
    khác: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."

## 3. Hai giải pháp đối soát

### Giải pháp 1: với mỗi giao dịch của hệ thống, quét toàn bộ sổ ngân hàng để tìm cùng mã; ngược lại, với mỗi giao dịch của ngân hàng, quét toàn bộ sổ hệ thống. Cuối cùng xếp từng nhóm tăng dần theo mã.

### Giải pháp 2: xếp bản sao mỗi sổ tăng dần theo mã, rồi đặt một con trỏ ở đầu mỗi sổ và duyệt song song. Hai mã bằng nhau thì kiểm tra tiền rồi nhích cả hai con trỏ; mã nào nhỏ hơn thì sổ kia không có mã đó, nhích con trỏ của sổ đó. Mỗi phần tử chỉ xét một lần và kết quả ra sẵn theo thứ tự tăng dần

## 4. So sánh

| Tiêu chí                 | Giải pháp 1                                        | Giải pháp 2                                    |
| -------------------------- | ---------------------------------------------------- | ------------------------------------------------ |
| Tốc độ (Big-O, số đo) | O(n^2)                                               | O(n logn) + O(n)                                 |
| Bộ nhớ phụ              | O(1)                                                 | O(n)                                             |
| Độ dễ đọc             | Rất dễ đọc                                  | khó đọc hơn chút                         |
| Dễ bảo trì              | Ít chỗ sai nhưng chậm dần khi dữ liệu lớn    | Cần cẩn thận điều kiện dừng và phần dư |
| Phù hợp ngày sale       | Không: 100.000 giao dịch ước tính cỡ 150 giây | Có: dưới 0,1 giây, đạt yêu cầu 2 giây   |

Phiên bản Python, máy đo:

| n     | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
| ----- | ------------------ | ------------------ |
| 1.000 | 14.7               | 0.3                |
| 2.000 | 60.0(x4.1)         | 0.6(x2..0)         |
| 4.000 | 237.8(x4.0)        | 1.3(x2.3)          |

Lựa chọn và lý do:chọn giải pháp 2. Khi n gấp đôi, giải pháp 1 chậm khoảng 4 lần (đúng O(n²)) còn giải pháp 2 chỉ khoảng 2 lần (gần O(n)). Ở n = 4.000, giải pháp 2 nhanh hơn khoảng 180 lần, và khoảng cách còn tăng khi n lớn. Ngày sale có hơn 100.000 giao dịch: giải pháp 1 cần cỡ 625 lần thời gian của n = 4.000 (khoảng 150 giây, quá giờ chốt sổ), giải pháp 2 chỉ mất khoảng 65 ms. Cái giá của giải pháp 2 là O(n) bộ nhớ phụ và mã khó đọc hơn một chút, đều chấp nhận được. Giải pháp 1 vẫn hữu ích để kiểm chứng chéo kết quả.
