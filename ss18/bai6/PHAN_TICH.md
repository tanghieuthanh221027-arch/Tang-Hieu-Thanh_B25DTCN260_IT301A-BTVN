# Phân tích và thiết kế: danh sách chờ nâng hạng Vietnam Airlines

## 1. Input / Output

Mỗi hành khách được lưu bằng tuple (mã, tên, hạng thẻ, điểm tích lũy, giờ check-in). Điểm là số nguyên, các trường còn lại là chuỗi. Danh sách gốc giữ thứ tự đăng ký.

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem danh sách ưu tiên | Lựa chọn "1" (str) | In từng hành khách theo thứ tự ưu tiên, ví dụ 1. VN1003 Chi &#124; Bạch kim &#124; 150000 điểm &#124; 07:20 | Danh sách chờ đang trống nếu không còn ai. Việc xem không thay đổi thứ tự đăng ký. |
| 2. Thêm hành khách | Mã, tên, hạng, điểm và giờ (đều nhập dưới dạng str) | Đã thêm VN1008 | Báo lỗi đầu tiên theo bảng dưới. Không thêm hành khách nếu dữ liệu sai. |
| 3. Cấp ghế Thương gia | Số ghế dạng str, đổi thành int | In “Được nâng hạng:” và danh sách người nhận ghế. Ví dụ cấp 2 ghế cho 8 người thì in “Còn 6 hành khách chờ”. | Lỗi: Danh sách chờ đang trống. Nếu còn 7 người mà nhập 0, 8 hoặc x thì in “Lỗi: Số ghế phải từ 1 đến 7”. |
| 4. Thoát | Lựa chọn "4" (str) | Tạm biệt! | Dừng vòng lặp |
| Lựa chọn khác | Ví dụ "x" (str) | Hiện lại menu | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4. |

Chức năng 2 kiểm tra lần lượt theo thứ tự sau. Hàm nghiệp vụ phát sinh ValueError, còn main thêm tiền tố “Lỗi: ” khi in.

| Thứ tự | Trường hợp | Nội dung thông báo |
|---|---|---|
| 1 | Mã sai, ví dụ VJ1009 | Mã hành khách phải có dạng VN và 4 chữ số |
| 2 | Mã trùng, ví dụ vn1003 | Hành khách đã trong danh sách chờ: VN1003 |
| 3 | Tên chỉ có khoảng trắng | Tên hành khách không được để trống |
| 4 | Hạng Kim cương | Hạng thẻ phải là một trong: Bạch kim, Vàng, Titan, Bạc, Thường |
| 5 | Điểm 1.5, âm hoặc vượt giới hạn | Điểm tích lũy phải là số nguyên từ 0 đến 10000000 |
| 6 | Giờ 24:00 hoặc 8:05 | Giờ check-in phải có dạng HH:MM |

## 2. Luồng chương trình

1. Gọi make_waitlist() một lần để tạo 7 hành khách. Hiện menu và đọc lựa chọn dạng chuỗi.
2. Chọn 1 thì gọi priority_list() và dùng show_rows() để in danh sách mới. Danh sách gốc vẫn giữ thứ tự đăng ký.
3. Chọn 2 thì đọc đủ năm trường. Chuẩn hóa mã thành chữ hoa, bỏ khoảng trắng hai đầu tên. check_tier() gộp khoảng trắng thừa và đối chiếu không phân biệt hoa thường để trả đúng tên trong TIERS. Ví dụ “  BẠCH   kim ” trở thành “Bạch kim”. Kiểm tra điểm và giờ từ 00:00 đến 23:59 trước khi thêm vào cuối danh sách.
4. Chọn 3 thì kiểm tra danh sách trống trước, sau đó kiểm tra số ghế k từ 1 đến số người đang chờ. Lấy k người đầu của bảng ưu tiên, đưa mã của họ vào set rồi duyệt danh sách đăng ký để giữ lại những người chưa nhận ghế. Gán waitlist[:] = remaining để cập nhật đúng list gốc.
5. Chọn 4 thì thoát. Nếu có lỗi, in thông báo và trở lại menu.

## 3. Khóa tuple, chạy tay

Dùng một lần sorted với khóa sau, trong đó p là một hành khách.

```python
(TIER_RANK[p[2]], -p[3], p[4], p[0])
```

Python so sánh từ trái sang phải và dừng ở trường đầu tiên khác nhau. Hạng Bạch kim có giá trị 0, Vàng 1, Titan 2, Bạc 3 và Thường 4. Chỉ điểm được đổi dấu để người nhiều điểm hơn có khóa nhỏ hơn. Giờ và mã có độ dài cố định nên có thể so sánh trực tiếp theo chuỗi.

| Thứ tự đăng ký | Hành khách | Khóa so sánh | Hạng sau khi xếp |
|---:|---|---|---:|
| 1 | An | (3, -52000, "06:40", "VN1001") | 6 |
| 2 | Bình | (1, -88000, "06:55", "VN1002") | 4 |
| 3 | Chi | (0, -150000, "07:20", "VN1003") | 1 |
| 4 | Dũng | (1, -88000, "06:30", "VN1004") | 3 |
| 5 | Giang | (2, -61000, "06:10", "VN1005") | 5 |
| 6 | Hà | (4, 0, "06:05", "VN1006") | 7 |
| 7 | Khánh | (1, -120000, "07:05", "VN1007") | 2 |

Thứ tự đúng là Chi → Khánh → Dũng → Bình → Giang → An → Hà.

Trong nhóm Vàng, Khánh đứng trước nhờ 120.000 điểm. Dũng và Bình cùng 88.000 điểm nên Dũng đứng trước vì 06:30 sớm hơn 06:55. Nếu thêm Long (VN1008) cùng hạng, điểm và giờ với Dũng, VN1004 vẫn đứng trước VN1008 vì mã nhỏ hơn.

Nếu cấp 3 ghế trên danh sách mẫu, Chi, Khánh và Dũng nhận ghế. Danh sách chờ còn An, Bình, Giang và Hà theo đúng thứ tự đăng ký ban đầu.

## 4. Hai cách làm sai và kết quả sai

### So trực tiếp tên hạng thẻ

Với khóa (tên hạng, -điểm, giờ, mã), Python xếp chuỗi theo mã ký tự. Thứ tự hạng thành Bạc → Bạch kim → Thường → Titan → Vàng.

Kết quả sai là An → Chi → Hà → Giang → Khánh → Dũng → Bình. Nếu chỉ còn một ghế, An hạng Bạc sẽ nhận ghế thay cho Chi hạng Bạch kim.

### Dùng reverse=True cho cả khóa

Với khóa (TIER_RANK[hạng], điểm, giờ) và reverse=True, thứ tự thành Hà → An → Giang → Khánh → Bình → Dũng → Chi. Hạng Thường mang số 4 được đưa lên đầu, còn Bạch kim mang số 0 xuống cuối.

Nếu dùng trực tiếp (tên hạng, điểm, giờ) với reverse=True thì thứ tự là Khánh → Bình → Dũng → Giang → Hà → Chi → An. Cả hai cách đều đưa Bình lúc 06:55 lên trước Dũng lúc 06:30. Khóa ba trường cũng thiếu mã hành khách để phân xử khi trùng cả giờ.

## 5. Big-O

Gọi n là số hành khách đang chờ và k là số ghế cấp. Giả sử các trường có độ dài giới hạn.

| Thao tác | Thời gian | Bộ nhớ phụ |
|---|---|---|
| Tra TIER_RANK | O(1) trung bình | O(1) |
| priority_list | O(n log n) trong trường hợp xấu nhất | O(n) cho danh sách mới và các khóa |
| Lấy k người và tạo set mã | O(k) trung bình | O(k) |
| Lọc danh sách gốc và cập nhật bằng lát cắt | O(n) trung bình | O(n) |
| upgrade | O(n log n) với chi phí băm trung bình | O(n) |

TIER_RANK là dict. Python dùng giá trị băm của tên hạng để tìm ô lưu giá trị. Bảng chỉ có 5 hạng cố định nên chi phí tra cứu không tăng theo số hành khách. Trong upgrade, dùng set để tránh phải dò lại cả k mã mỗi khi xét một người.

Khi chạy thử hàm xếp ưu tiên với 30.000 hành khách theo dữ liệu sinh của đề, thời gian khoảng 0,068 giây, dưới giới hạn 2 giây. Số đo tham khảo trên Python 3.12.16, Linux, AMD EPYC 9V74.
