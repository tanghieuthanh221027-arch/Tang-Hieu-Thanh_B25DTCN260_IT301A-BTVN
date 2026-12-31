# Phân tích và thiết kế: ghép phụ kiện theo ngân sách FPT Shop

## 1. Input / Output

Mỗi phụ kiện là một tuple (giá, mã, tên) có kiểu (int, str, str). Danh mục được xếp tăng dần theo giá, cùng giá thì theo mã. Hai phụ kiện phải nằm ở hai vị trí khác nhau.

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem danh mục | Không nhập thêm | In số thứ tự từ 1, mã, tên và giá từng món. Cuối danh sách in “Có 8 phụ kiện” với dữ liệu mẫu. | Nếu danh mục rỗng, in “Có 0 phụ kiện”. |
| 2. Ghép vừa đúng | Ngân sách (str chuyển thành int) | 800.000đ: FS201 Ốp lưng (150.000đ) + FS202 Sạc dự phòng (650.000đ), 3 bước | 180.000đ: không có hai món nào vừa đúng, 7 bước. Danh mục dưới hai món thì số bước bằng 0. |
| 3. Ghép sát nhất | Ngân sách (str chuyển thành int) | 1.000.000đ: FS204 Dán màn hình (90.000đ) + FS205 Tai nghe không dây (890.000đ), còn dư 20.000đ | 200.000đ: không đủ mua hai món. Danh mục rỗng hoặc chỉ có một món cũng không ghép được. |
| 4. Thêm phụ kiện | Giá, mã, tên (ba chuỗi) | Nhập “250.000”, “ fs208 ” và “ Bút cảm ứng ” thì in “Đã thêm FS208 ở vị trí 4” | Nếu giá, mã hoặc tên sai hoặc mã trùng, in lỗi và giữ nguyên danh mục cùng tập mã. |
| 5. Thoát | Lựa chọn “5” (str) | Sau khi thêm một món vào danh mục mẫu, in “Danh mục có 9 phụ kiện. Tạm biệt!” | Chọn ngoài menu thì in “Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.” và tiếp tục. |

Các thông báo lỗi khi nhập dữ liệu:

- Giá hoặc ngân sách ngoài khoảng cho phép hay sai định dạng ở chức năng 2, 3, 4 → Lỗi: Số tiền phải là số nguyên từ 1000 đến 50000000
- Mã sai định dạng → Lỗi: Mã phụ kiện phải có dạng FS và 3 chữ số
- Mã đã có, ví dụ FS201 → Lỗi: Mã phụ kiện đã có: FS201
- Tên rỗng sau khi bỏ khoảng trắng hoặc dài hơn 40 ký tự → Lỗi: Tên phụ kiện phải có từ 1 đến 40 ký tự

## 2. Luồng chương trình

1. Gọi make_catalog() một lần trước vòng lặp. Tạo tập codes từ mã của các phụ kiện hiện có để kiểm tra trùng.
2. In menu và đọc lựa chọn dưới dạng chuỗi, bỏ khoảng trắng hai đầu.
3. Chọn 1 để duyệt danh mục theo thứ tự có sẵn. Dùng enumerate từ 1 và money để định dạng tiền.
4. Chọn 2 hoặc 3 để nhập ngân sách. Dùng check_amount chuyển dữ liệu như “800.000” thành 800000. Gọi exact_pair hoặc closest_pair. Nếu có cặp thì dùng label để in hai món. Chức năng 2 in số bước, chức năng 3 in số tiền còn dư.
5. Chọn 4 để nhập giá, mã và tên. add_item kiểm tra giá, chuẩn hóa mã, kiểm tra định dạng và trùng mã, sau đó kiểm tra độ dài tên. Khi mọi dữ liệu hợp lệ, dùng bisect_left tìm vị trí theo (giá, mã), chèn vào catalog và thêm mã vào codes.
6. Chọn 5 để in số phụ kiện hiện có và thoát. Nếu gặp ValueError, main in tiền tố “Lỗi: ” kèm thông báo rồi quay lại menu.

Ví dụ FS208 giá 250.000đ được chèn giữa FS207 và FS209. add_item trả chỉ số 3 vì list đếm từ 0. Menu hiển thị vị trí 4 vì số thứ tự bắt đầu từ 1.

## 3. Các bước, lưu đồ của exact_pair; chạy tay

### Các bước thực hiện

- B1. Đặt lo = 0, hi = len(catalog) − 1 và steps = 0.
- B2. Nếu lo ≥ hi, không còn hai món khác nhau để xét. Trả (None, steps).
- B3. Tính total = catalog[lo][0] + catalog[hi][0]. Tăng steps lên 1, kể cả lần tìm thấy cặp.
- B4. Nếu total bằng budget, trả ((catalog[lo], catalog[hi]), steps). Cặp kết quả chứa đầy đủ thông tin hai phụ kiện.
- B5. Nếu total nhỏ hơn budget, tăng lo lên 1. Nếu total lớn hơn budget, giảm hi đi 1. Quay lại B2.

### Lưu đồ

```mermaid
flowchart TD
    A([Bắt đầu]) --> B["lo = 0, hi = n - 1, steps = 0"]
    B --> C{"lo < hi?"}
    C -->|Không| D["Trả (None, steps)"]
    C -->|Có| E["Cộng hai giá và tăng steps lên 1"]
    E --> F{"Tổng bằng ngân sách?"}
    F -->|Có| G["Trả cặp phụ kiện và số bước"]
    F -->|Không| H{"Tổng nhỏ hơn ngân sách?"}
    H -->|Có| I["Tăng lo lên 1"]
    H -->|Không| J["Giảm hi đi 1"]
    I --> C
    J --> C
    D --> K([Kết thúc])
    G --> K
```

### Danh mục dùng để chạy tay

Cả ba bảng chạy tay dùng danh mục mẫu trước khi thêm FS208. Đơn vị giá và tổng trong bảng là nghìn đồng. lo và hi được ghi trước khi dịch.

| Chỉ số | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| Mã | FS204 | FS201 | FS207 | FS209 | FS203 | FS206 | FS202 | FS205 |
| Giá | 90 | 150 | 250 | 250 | 390 | 490 | 650 | 890 |

### Ngân sách 800.000đ

| Bước | lo | hi | Tổng | So với ngân sách | Dịch |
|---|---|---|---|---|---|
| 1 | 0 | 7 | 90 + 890 = 980 | Lớn hơn 800 | hi về 6 |
| 2 | 0 | 6 | 90 + 650 = 740 | Nhỏ hơn 800 | lo lên 1 |
| 3 | 1 | 6 | 150 + 650 = 800 | Bằng 800 | Dừng |

Tìm thấy FS201 và FS202 sau 3 bước. Hàm trả ((catalog[1], catalog[6]), 3).

### Ngân sách 180.000đ

| Bước | lo | hi | Tổng | So với ngân sách | Dịch |
|---|---|---|---|---|---|
| 1 | 0 | 7 | 90 + 890 = 980 | Lớn hơn 180 | hi về 6 |
| 2 | 0 | 6 | 90 + 650 = 740 | Lớn hơn 180 | hi về 5 |
| 3 | 0 | 5 | 90 + 490 = 580 | Lớn hơn 180 | hi về 4 |
| 4 | 0 | 4 | 90 + 390 = 480 | Lớn hơn 180 | hi về 3 |
| 5 | 0 | 3 | 90 + 250 = 340 | Lớn hơn 180 | hi về 2 |
| 6 | 0 | 2 | 90 + 250 = 340 | Lớn hơn 180 | hi về 1 |
| 7 | 0 | 1 | 90 + 150 = 240 | Lớn hơn 180 | hi về 0 |

Khi lo = hi = 0, vòng lặp dừng và hàm trả (None, 7). Chỉ có một món giá 90.000đ nên không thể ghép nó với chính nó. Ngược lại, ở ngân sách 500.000đ, FS207 và FS209 đều có giá 250.000đ nhưng là hai món khác nhau nên ghép được.

## 4. Vì sao bỏ được một món

Trong đoạn từ lo đến hi, danh mục đã xếp tăng dần theo giá nên lo là món rẻ nhất và hi là món đắt nhất còn xét.

- Khi tổng nhỏ hơn ngân sách, món ở lo ghép với món đắt nhất vẫn thiếu. Thay hi bằng bất kỳ món nào khác trong đoạn cũng chỉ cho tổng nhỏ hơn hoặc bằng tổng vừa tính. Vì vậy exact_pair có thể loại lo.
- Khi tổng lớn hơn ngân sách, món ở hi ghép với món rẻ nhất vẫn vượt. Thay lo bằng món khác cũng không thể làm tổng giảm. Vì vậy có thể loại hi.

Nếu danh mục chưa xếp theo giá, hai đầu có thể không phải hai mức giá thấp nhất và cao nhất. Khi đó việc loại một đầu có thể làm mất cặp đúng. Đây là lý do phải chèn phụ kiện mới đúng vị trí.

## 5. Thiết kế closest_pair; chạy tay 1.000.000đ

Khởi tạo lo và hi như exact_pair. Đặt best_pair = None và best_total = 0 vì mọi giá đều dương.

1. Khi lo < hi, tính tổng giá của hai món.
2. Nếu tổng vượt ngân sách, giảm hi vì giữ món này và tăng lo chỉ làm tổng bằng hoặc cao hơn.
3. Nếu tổng không vượt ngân sách, chỉ cập nhật best_pair và best_total khi total > best_total. Dùng dấu > để giữ cặp gặp trước khi hai cặp có cùng tổng.
4. Nếu tổng bằng ngân sách, trả ngay cặp vừa tìm được. Nếu còn dư, tăng lo. Với lo hiện tại, giảm hi không thể cho tổng tốt hơn tổng vừa xét.
5. Khi hai con trỏ gặp nhau, trả best_pair. Nếu chưa có cặp nào hợp lệ, kết quả vẫn là None.

| Bước | lo | hi | Tổng (nghìn đồng) | Xử lý | best_total |
|---|---|---|---|---|---:|
| 1 | 0 | 7 | 90 + 890 = 980 | Lưu FS204 và FS205, tăng lo | 980 |
| 2 | 1 | 7 | 150 + 890 = 1040 | Vượt, giảm hi | 980 |
| 3 | 1 | 6 | 150 + 650 = 800 | Giữ cặp cũ, tăng lo | 980 |
| 4 | 2 | 6 | 250 + 650 = 900 | Giữ cặp cũ, tăng lo | 980 |
| 5 | 3 | 6 | 250 + 650 = 900 | Giữ cặp cũ, tăng lo | 980 |
| 6 | 4 | 6 | 390 + 650 = 1040 | Vượt, giảm hi | 980 |
| 7 | 4 | 5 | 390 + 490 = 880 | Giữ cặp cũ, tăng lo | 980 |

Kết thúc khi lo = hi = 5. Cặp tốt nhất là FS204 Dán màn hình và FS205 Tai nghe không dây. Tổng tiền là 980.000đ, còn dư 20.000đ.

## 6. Big-O

Gọi n là số phụ kiện. Giả sử mã và tên có độ dài giới hạn, danh mục đã xếp và tập mã đã được tạo trước khi gọi các hàm.

| Thao tác | Thời gian | Bộ nhớ phụ | Giải thích |
|---|---|---|---|
| exact_pair | O(n) xấu nhất | O(1) | Mỗi lần chưa tìm thấy loại một món. |
| closest_pair | O(n) xấu nhất | O(1) | Duyệt bằng hai con trỏ và giữ một cặp tốt nhất. |
| Tìm vị trí bằng bisect_left | O(log n) | O(1) | Thu hẹp khoảng tìm kiếm sau mỗi lần so sánh. |
| add_item | O(n) xấu nhất | O(1) cho biến tạm | Kiểm tra và thêm mã vào set trung bình O(1). Chèn đầu list có thể phải dịch n phần tử. |
| Thử mọi cặp | O(n²) xấu nhất | O(1) nếu chỉ lưu một cặp | Xét tới n(n − 1)/2 cặp. |

Hai cấu trúc catalog và codes dùng O(n) bộ nhớ để lưu dữ liệu. Với 300.000 phụ kiện, vét cạn có thể xét 44.999.850.000 cặp. Hai con trỏ cần tối đa 299.999 lần tính tổng.
