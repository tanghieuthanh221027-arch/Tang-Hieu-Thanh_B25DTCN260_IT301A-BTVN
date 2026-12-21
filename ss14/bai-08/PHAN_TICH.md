# Phân tích và thiết kế: tồn kho Coolmate

## 1. Input / Output

Sổ kho lưu số lượng nguyên cho từng SKU. Mã đã hết hàng vẫn có trong sổ. Giới hạn 1–10.000 áp dụng cho số lượng mỗi lần nhập hoặc xuất.

| Chức năng          | Dữ liệu nhập (kiểu)                            | Kết quả in ra khi hợp lệ                                                               | Thông báo trong các bẫy                                                                                             |
| -------------------- | -------------------------------------------------- | ------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------- |
| 1. Tra tồn          | Mã SKU (str), ví dụ `at-basic-m`              | `AT-BASIC-M: tồn 120`. Mã hết hàng vẫn tra được, ví dụ `QL-JOG-L: tồn 0`.   | `Lỗi: Không có mã AT-BASIC-S` nếu mã chưa được tạo.                                                        |
| 2. Nhập kho         | Chuỗi `at-basic-s x30`                          | `Đã nhập 30 AT-BASIC-S. Tồn: 30`. Mã mới được tạo, mã cũ được cộng dồn. | `Lỗi: Dòng hàng sai dạng: AT x5`. Kho không đổi.                                                               |
| 3. Xuất kho         | Chuỗi `AK-GIO-XL x12`                           | `Đã xuất 12 AK-GIO-XL. Tồn: 0`                                                       | Nếu xuất thêm 1, in `Lỗi: Không đủ hàng AK-GIO-XL (còn 0)`. Mã chưa có báo `Lỗi: Không có mã XYZ`. |
| 4. Chọn giải pháp | `"1"` hoặc `"2"` (str) trong menu phụ        | Sau khi thêm AT-BASIC-S, chọn 2 in `Đang dùng giải pháp 2, giữ 7 mã.`            | `Lựa chọn không hợp lệ.` nếu chọn sai. Sổ cũ vẫn được giữ.                                              |
| 5. Đo so sánh      | Chọn `"5"` (str), dùng n = 2.000, 4.000, 8.000 | In thời gian của hai giải pháp theo mili giây                                         | Chạy trên sổ tạm, không thay đổi kho đang dùng.                                                                |
| 6. Thoát            | Chọn `"6"` (str)                                | Sau kịch bản mẫu, in `Sổ tồn có 7 mã. Tạm biệt!`                                | Số mã bao gồm cả mã có tồn bằng 0.                                                                              |
| Lựa chọn khác     | Chuỗi ngoài 1–6                                 | Quay lại menu chính                                                                      | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.`                                                      |

Hàm `parse` bỏ khoảng trắng ở hai đầu, tách dòng thành SKU và số lượng, trả về cặp (SKU in hoa, số nguyên). SKU dài 3–15 ký tự, chỉ gồm chữ, số hoặc dấu gạch ngang. Mã có khoảng trắng hay gạch dưới, thiếu x, số lượng 0 hoặc 10.001 đều gây lỗi `Dòng hàng sai dạng: <dòng>`.

## 2. Luồng chương trình

1. Gọi `make_store()` một lần để tạo kho mẫu với StockV1 và 6 mã.
2. In menu, nhận lựa chọn và bỏ khoảng trắng hai đầu.
3. Khi tra tồn, chuẩn hóa mã rồi gọi `qty`. Khi nhập hoặc xuất, gọi `parse` trước khi gọi `add` hoặc `take`. Kiểm tra đủ hàng trước khi trừ.
4. Khi đổi giải pháp, tạo sổ mới, duyệt `pairs()` của sổ cũ và thêm từng cặp vào sổ mới, kể cả số lượng 0. Chỉ thay `store.stock` sau khi chép xong.
5. Khi đo, gọi `benchmark` cho ba kích thước rồi in bảng. Khi thoát, gọi `size()` để in số mã còn quản lý.
6. Nếu dữ liệu gây ValueError, in lỗi và quay lại menu. Lựa chọn sai ở menu phụ không làm thay đổi sổ hiện tại.

## 3. Số đo trên máy của bạn

Đo tham khảo bằng chức năng 5 trên Python 3.15.2 - 13th Gen Intel(R) Core(TM) i5-13420H , 15.710807800293 , Microsoft Windows 11 Home Single Language. Mỗi lần gọi `workload` tạo sổ mới, nhập n mã, xuất n lần và tra n lần. Dùng `timeit` với `number=1`, nhân số giây với 1.000 và hiển thị một chữ số thập phân.

|     n | giải pháp 1 (ms) | giải pháp 2 (ms) |
| ----: | -----------------: | -----------------: |
| 2.000 |              149,3 |               10,9 |
| 4.000 |              547,2 |               25,3 |
| 8.000 |            2.235,4 |               63,2 |

Ở 8.000 mã, giải pháp 1 mất khoảng 35,4 lần thời gian của giải pháp 2. Mỗi trường hợp chỉ đo một lần nên số đo có thể thay đổi giữa các lần chạy.

## 4. Giải pháp 1

StockV1 lưu từng cặp [SKU, tồn] trong một list. Mỗi lần tra, nhập hoặc xuất, hàm tìm kiếm duyệt từ đầu và dừng khi gặp đúng SKU.

Dữ liệu ngay sau khi tạo kho mẫu

```text
Chỉ số     0                 1                2
        [AT-BASIC-M,120]  [AT-BASIC-L,80]  [QJ-SHORT-M,45]
Chỉ số     3                 4                5
        [TAT-COTTON,300]  [AK-GIO-XL,12]   [QL-JOG-L,0]
```

Mã giả

```text
Tìm(sku):
    Duyệt từng cặp trong list
        Nếu mã trùng: trả cặp đó
    Trả None

Nhập(sku, q):
    Tìm cặp theo mã
    Nếu chưa có: thêm [sku, q] cuối list
    Nếu đã có: tăng tồn thêm q
    Trả tồn mới

Tra hoặc xuất:
    Tìm cặp theo mã, nếu thiếu thì báo lỗi
    Nếu tra: trả tồn hiện tại
    Nếu xuất quá tồn: báo lỗi và giữ nguyên
    Trừ q rồi trả tồn còn lại
```

Với n mã, tra hoặc cập nhật mã ở vị trí thứ i cần xét i cặp, tính từ 1. Nếu các vị trí có xác suất như nhau thì tìm thành công xét trung bình (n + 1)/2 cặp. Mã chưa có cần xét đủ n cặp. Trong kho mẫu, tra AT-BASIC-M xét 1 cặp, QL-JOG-L xét 6 cặp. `size()` lấy độ dài list trong O(1), còn `pairs()` duyệt n cặp.

## 5. Giải pháp 2 (các ô của bảng băm)

StockV2 khởi tạo 8 ô, mỗi ô chứa một list riêng. Bắt đầu với h = 0. Với mỗi ký tự c của SKU, cập nhật `h = (h * 131 + ord(c)) % capacity`. Các mã trùng chỉ số nằm trong cùng một ô và được phân biệt bằng cách so sánh toàn bộ SKU.

Bảng sau khi thêm 6 mã mẫu có hệ số tải 6/8 = 0,75.

| Ô | Các cặp theo thứ tự trong ô  | Số cặp |
| -: | --------------------------------- | -------: |
|  0 | [AT-BASIC-M, 120]                 |        1 |
|  1 | [TAT-COTTON, 300]                 |        1 |
|  2 | Rỗng                             |        0 |
|  3 | [AK-GIO-XL, 12]                   |        1 |
|  4 | [QJ-SHORT-M, 45]                  |        1 |
|  5 | Rỗng                             |        0 |
|  6 | Rỗng                             |        0 |
|  7 | [AT-BASIC-L, 80] → [QL-JOG-L, 0] |        2 |

Tra QL-JOG-L chỉ xét 2 cặp ở ô 7. Giá trị 0 cho biết mã này đã hết hàng. Nếu thêm mã thứ 7, hệ số tải dự kiến là 7/8 nên bảng tăng lên 16 ô. Sau khi phân bố lại các mã và thêm mã mới, hệ số tải là 7/16 = 0,4375. Nhập thêm một mã đã có không làm tăng số mã.

Mã giả

```text
Tìm(sku):
    Tính chỉ số ô bằng hàm băm
    Duyệt các cặp trong ô, trả cặp khớp hoặc None

Nhập(sku, q):
    Nếu tìm thấy: cộng q và trả tồn mới
    Nếu (số mã + 1) / số ô > 0,75:
        Gấp đôi số ô, tạo các ô rỗng
        Tính lại chỉ số và chuyển từng cặp cũ vào ô mới
    Tính chỉ số của sku, thêm [sku, q] vào ô đó
    Tăng số mã và trả q

Tra hoặc xuất:
    Tìm trong ô tương ứng, báo lỗi nếu thiếu mã
    Nếu tra: trả tồn
    Nếu xuất: kiểm tra đủ hàng trước khi trừ q và trả tồn mới
```

Nếu ô có b cặp, tìm thất bại sẽ xét b cặp, tìm thành công xét từ 1 đến b cặp. Khi mã phân bố đều và hệ số tải được giới hạn, số cặp cần xét trung bình là O(1). Nếu tất cả mã dồn vào một ô thì có thể xét n cặp. Mỗi lần mở rộng phải chuyển n cặp. `size()` đọc biến đếm trong O(1), còn `pairs()` duyệt toàn bộ số ô và n cặp.

## 6. So sánh 5 tiêu chí và lựa chọn

Gọi n là số mã, m là số ô. Độ dài SKU được giới hạn.

| Tiêu chí                   | StockV1                                                                                   | StockV2                                                                                                              |
| ---------------------------- | ----------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------- |
| Thời gian                   | Tra, xuất, nhập O(n) trong trường hợp xấu nhất. Tạo n mã khác nhau tốn O(n²). | Tra và xuất trung bình O(1). Nhập trung bình khấu hao O(1), có thể O(n) khi mở rộng hoặc va chạm nhiều. |
| Bộ nhớ                     | O(n) cho list và các cặp                                                               | O(n + m) cho bảng và các cặp. Tốn thêm bộ nhớ cho ô trống.                                                 |
| Kết quả đo với 8.000 mã | 2.235,4 ms                                                                                | 63,2 ms                                                                                                              |
| Dễ đọc và bảo trì      | Ít bước, dễ kiểm tra                                                                 | Cần kiểm tra hàm băm, va chạm và phân bố lại sau khi tăng số ô.                                          |
| Phù hợp với kho           | Kho nhỏ, ít thao tác                                                                   | Kho nhiều mã, thường xuyên nhập, xuất và tra tồn.                                                           |

Chọn StockV2 cho kho lớn vì mỗi lần tra chỉ cần duyệt một ô. Kết quả đo ở 8.000 mã và kiểm thử 100.000 mã trong giới hạn 3 giây đều phù hợp với lựa chọn này. Hai cách cho kết quả giống nhau trên 200 bộ thao tác ngẫu nhiên.

Nếu được phép dùng dict, có thể lưu trực tiếp SKU làm khóa và số lượng làm giá trị. Cách này vẫn hỗ trợ tra cứu trung bình O(1), giảm phần mã xử lý va chạm và mở rộng bảng. Khi tra cần kiểm tra sự tồn tại của khóa để phân biệt mã chưa nhập với mã có tồn bằng 0.
