# Đề xuất và phân tích giải pháp: đối soát giỏ hàng

## 1. Input / Output

Hai giỏ khớp khi mỗi mã SKU xuất hiện cùng số lần trong cả hai giỏ. Thứ tự thêm hàng có thể khác nhau. Mỗi lần xuất hiện của một mã được tính là một món.

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `same_items_v1` | `cart_a`, `cart_b` đều là `list[str]` | `True` nếu ghép được từng món của A với một vị trí riêng trong B | Hai giỏ rỗng hoặc chỉ khác thứ tự trả `True`. Lệch độ dài, mã hoặc số lần xuất hiện trả `False`. Chỉ sửa mảng đánh dấu. |
| `same_items_v2` | Hai `list[str]` | `True` nếu hai bản sao sau khi xếp giống nhau ở mọi vị trí | Khác độ dài trả `False` ngay. Hai giỏ rỗng trả `True`. Khác số lần hoặc khác mã trả `False`. Giữ nguyên hai giỏ gốc. |
| `compare_carts` | Hai `list[str]` theo thứ tự ứng dụng, web | Trả chuỗi `Khớp n món` nếu trùng cả mã và số lần | Hai giỏ rỗng trả `Khớp 0 món`. Khác độ dài trả `Lệch số món: ứng dụng n, web m`. Cùng độ dài nhưng khác nội dung trả `Lệch món: cần đồng bộ lại`. |

Trong ví dụ dưới đây, mỗi mã được viết gọn bằng cách bỏ tiền tố SKU. Giỏ ứng dụng A là [203, 101, 101, 450, 377] và giỏ web B là [101, 377, 203, 450, 101]. Hai giỏ đều có hai món 101 và một món cho mỗi mã 203, 377, 450.

## 2. Giải pháp 1: ý tưởng, minh họa, giải thuật từng bước, lưu đồ

### Ý tưởng

Dùng một danh sách `used` để ghi lại vị trí bên B đã ghép với một món bên A. Mỗi vị trí chỉ được dùng một lần nên hai món cùng mã trong A phải tìm được hai vị trí khác nhau trong B.

### Minh họa

Chỉ số trong B bắt đầu từ 0. Mỗi dòng ghi trạng thái sau khi ghép thành công một món. Ký hiệu 1 nghĩa là vị trí đã được dùng.

| Món trong A | Vị trí ghép trong B | used sau khi ghép |
|---|---:|---|
| 203 | 2 | 0 0 1 0 0 |
| 101 thứ nhất | 0 | 1 0 1 0 0 |
| 101 thứ hai | 4 | 1 0 1 0 1 |
| 450 | 3 | 1 0 1 1 1 |
| 377 | 1 | 1 1 1 1 1 |

Hai giỏ có cùng độ dài và cả 5 món đều ghép được nên hàm trả `True`.

### Giải thuật từng bước

- B1. Nếu hai độ dài khác nhau, trả `False`.
- B2. Tạo danh sách đánh dấu gồm n giá trị `False`.
- B3. Lấy món tiếp theo trong A. Nếu đã duyệt hết A, trả `True`.
- B4. Duyệt B từ đầu, bỏ qua các vị trí đã dùng. Với mỗi vị trí còn trống, so sánh mã ở đó với món đang xét.
- B5. Nếu trùng mã, đánh dấu vị trí, dừng tìm và quay lại B3. Nếu duyệt hết B mà chưa ghép được, trả `False`.

### Lưu đồ

```mermaid
flowchart TD
    A([Bắt đầu]) --> B{Hai giỏ dài bằng nhau?}
    B -- Không --> F([Trả False])
    B -- Có --> C["Khởi tạo used, i = 0"]
    C --> D{"i còn trong giỏ A?"}
    D -- Không --> T([Trả True])
    D -- Có --> E["j = 0"]
    E --> G{"j còn trong giỏ B?"}
    G -- Không --> F
    G -- Có --> H{"Vị trí j chưa dùng?"}
    H -- Không --> J["j = j + 1"]
    H -- Có --> I{"Hai mã ở i và j giống nhau?"}
    I -- Không --> J
    J --> G
    I -- Có --> K["Đánh dấu j, tăng i lên 1"]
    K --> D
```

## 3. Giải pháp 2: ý tưởng, minh họa, giải thuật từng bước, lưu đồ

### Ý tưởng

Sao chép hai giỏ rồi dùng Insertion Sort để xếp từng bản theo mã tăng dần. Sau khi xếp, các mã giống nhau đứng cạnh nhau, nên chỉ cần so sánh từng vị trí để phát hiện mã bị thiếu hoặc thừa. Các phần tử đã đúng thứ tự không cần dịch chuyển.

### Minh họa

| Sau khi chèn phần tử tại chỉ số i | Bản sao A | Bản sao B |
|---|---|---|
| Ban đầu | 203, 101, 101, 450, 377 | 101, 377, 203, 450, 101 |
| 1 | 101, 203, 101, 450, 377 | 101, 377, 203, 450, 101 |
| 2 | 101, 101, 203, 450, 377 | 101, 203, 377, 450, 101 |
| 3 | 101, 101, 203, 450, 377 | 101, 203, 377, 450, 101 |
| 4 | 101, 101, 203, 377, 450 | 101, 101, 203, 377, 450 |

Cả 5 vị trí đều khớp nên hàm trả `True`. Hai giỏ gốc vẫn giữ thứ tự khách đã thêm.

### Giải thuật từng bước

- B1. Nếu hai độ dài khác nhau, trả `False`.
- B2. Tạo hai bản sao bằng `copy()`. Việc sao chép danh sách là đủ vì các mã là chuỗi và thuật toán chỉ đổi vị trí các phần tử.
- B3. Với từng bản sao, duyệt i từ 1 đến n − 1. Lưu mã đang xét vào `item` và đặt j = i − 1.
- B4. Khi j còn hợp lệ và mã tại j lớn hơn item, dịch mã đó sang phải một ô rồi giảm j. Đặt item vào ô j + 1. Lặp lại cho tới khi xếp xong cả hai bản.
- B5. So sánh hai bản từ đầu. Gặp vị trí khác nhau thì trả `False`. Duyệt hết mà không có khác biệt thì trả `True`.

### Lưu đồ

```mermaid
flowchart TD
    A([Bắt đầu]) --> B{Hai giỏ dài bằng nhau?}
    B -- Không --> F([Trả False])
    B -- Có --> C[Sao chép A và B]
    C --> D{Còn bản sao chưa xếp?}
    D -- Có --> E["Chọn bản tiếp theo, i = 1"]
    E --> G{"i nhỏ hơn n?"}
    G -- Có --> H["Lưu item tại i, j = i - 1"]
    H --> I{"j hợp lệ và mã tại j lớn hơn item?"}
    I -- Có --> J[Dịch sang phải và giảm j]
    J --> I
    I -- Không --> K["Đặt item vào ô j + 1, tăng i"]
    K --> G
    G -- Không --> D
    D -- Không --> L["Đặt p = 0"]
    L --> M{"p nhỏ hơn n?"}
    M -- Không --> T([Trả True])
    M -- Có --> N{Hai mã tại p giống nhau?}
    N -- Không --> F
    N -- Có --> O[Tăng p lên 1]
    O --> M
```

## 4. Số phép so sánh và số đo

Mỗi ô kết quả ghi số lần so sánh mã SKU và thời gian cho một lần đối soát, tính bằng mili giây. Hai giải pháp nhận cùng dữ liệu.

| Loại giỏ | n | Giải pháp 1 | Giải pháp 2 |
|---|---:|---:|---:|
| Gần xếp | 500 | 501 / 1,457 ms | 1.499 / 0,076 ms |
| Gần xếp | 1.000 | 1.001 / 7,696 ms | 2.999 / 0,160 ms |
| Gần xếp | 2.000 | 2.001 / 31,733 ms | 5.999 / 0,330 ms |
| Xáo trộn | 500 | 61.589 / 3,696 ms | 129.818 / 7,258 ms |
| Xáo trộn | 1.000 | 251.210 / 11,209 ms | 507.028 / 30,528 ms |
| Xáo trộn | 2.000 | 980.629 / 62,723 ms | 2.044.906 / 131,658 ms |

Phiên bản Python, máy đo: CPython 3.12.16, Linux x86_64, Intel Xeon Platinum 8573C. Đây là số đo trên môi trường thực thi tham khảo.

### Cách đo

- Tạo n mã khác nhau từ `SKU00000` đến mã có chỉ số n − 1. B là bản sao của A nên hai giỏ luôn khớp về số lượng từng mã.
- Với giỏ gần xếp, giữ A tăng dần và đổi hai phần tử ở chỉ số 10 và 11 của B.
- Với giỏ xáo trộn, khởi tạo lại `random.Random(16)` cho mỗi n rồi dùng cùng bộ sinh đó để xáo A và B lần lượt.
- Đếm riêng phép so sánh giữa hai mã. GP1 đếm phép bằng ở vị trí chưa dùng. GP2 đếm phép lớn hơn trong cả hai lượt xếp và phép khác nhau khi đối chiếu. Không tính kiểm tra chỉ số, độ dài hay cờ đánh dấu.
- Khi đo thời gian, dùng chuỗi thông thường, bỏ phần đếm. Lấy thời gian nhỏ nhất của 3 lượt `timeit.repeat`, mỗi lượt gọi hàm một lần. Dữ liệu được tạo trước khi đo. Thời gian GP2 bao gồm bước sao chép hai giỏ.

Với 2.000 món gần xếp, GP1 chỉ so sánh mã 2.001 lần nhưng phải kiểm tra 2.001.000 vị trí trong B vì luôn tìm từ đầu. GP2 cần 1.999 phép so sánh khi xếp A, 2.000 khi xếp B và 2.000 khi đối chiếu. Điều này giải thích vì sao GP2 so sánh mã nhiều hơn nhưng chạy nhanh hơn.

## 5. So sánh theo 5 tiêu chí

Gọi n là số món của mỗi giỏ khi hai giỏ dài bằng nhau. Giả sử độ dài mã SKU có giới hạn. Nếu độ dài hai giỏ khác nhau, cả hai hàm trả về ngay trong O(1) thời gian và bộ nhớ.

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | Tốt nhất O(n) khi món đầu không ghép được. Xấu nhất O(n²). Khi ghép được mọi món, số vị trí duyệt là n(n + 1)/2. | Tốt nhất O(n) khi đã xếp hoặc chỉ có một cặp kề nhau bị đảo. Xấu nhất O(n²) khi phải dịch nhiều phần tử. |
| Bộ nhớ phụ (Big-O) | O(n) cho danh sách đánh dấu | O(n) cho hai bản sao, bước xếp mỗi bản dùng O(1) bộ nhớ phụ |
| Kết quả đo | Với 2.000 món, gần xếp mất 31,733 ms và xáo trộn mất 62,723 ms | Với 2.000 món, gần xếp mất 0,330 ms và xáo trộn mất 131,658 ms |
| Dễ đọc, dễ bảo trì | Dễ hiểu cách ghép từng món, cần chú ý không dùng lại một vị trí | Tách riêng hàm xếp để dùng cho cả hai bản, cần kiểm tra đúng chỉ số khi dịch |
| Phù hợp bối cảnh | Hợp với giỏ nhỏ hoặc dữ liệu xáo trộn trong phép đo | Hợp với giỏ sỉ đã được gom gần đúng thứ tự mã và cần đối soát nhiều lần |

## 6. Lựa chọn và lý do

Chọn `same_items_v2` cho `compare_carts`. Hàm kiểm tra số món trước, sau đó mới gọi GP2 nếu hai giỏ dài bằng nhau. Với 3.000 món và một cặp kề nhau bị đảo, 20 lần gọi GP1 mất 2,079 giây, GP2 mất 0,0131 giây. Đo riêng 20 lần gọi `compare_carts` mất 0,0127 giây, đạt giới hạn 1 giây. Các thời gian được đo độc lập nên có thể chênh lệch nhẹ.

Nếu các giỏ luôn xáo trộn như bộ dữ liệu đã đo, chọn GP1 trong hai cách trên. GP1 nhanh hơn ở cả ba kích thước, còn GP2 phải dịch nhiều mã trong cả hai bản sao. Cả hai vẫn có trường hợp xấu nhất O(n²), vì vậy nên đo lại nếu số lượt trùng mã hoặc tỷ lệ giỏ lệch thay đổi đáng kể.

## 7. Chạy tay

Dùng cặp giỏ của dòng kết quả thứ hai. A = [SKU101, SKU101, SKU203], B = [SKU101, SKU203, SKU203]. Hai giỏ cùng có 3 món nhưng số lần xuất hiện của từng mã khác nhau.

### Giải pháp 1

| Bước | Thao tác | used | Số so sánh mã lũy kế |
|---|---|---|---:|
| 0 | Chưa ghép món nào | 0 0 0 | 0 |
| 1 | SKU101 đầu tiên bằng B[0], đánh dấu vị trí 0 | 1 0 0 | 1 |
| 2 | SKU101 thứ hai bỏ qua B[0] vì vị trí đã dùng | 1 0 0 | 1 |
| 3 | SKU101 khác SKU203 ở B[1] | 1 0 0 | 2 |
| 4 | SKU101 khác SKU203 ở B[2], hết vị trí để ghép | 1 0 0 | 3 |

Kết quả là `False` sau 3 phép so sánh mã. Không cần xét món cuối của A.

### Giải pháp 2

| Bước | Thao tác | Trạng thái hoặc kết quả | Số so sánh mã lũy kế |
|---|---|---|---:|
| 1 | Xếp A, i = 1 | 101 không lớn hơn 101, A = [101, 101, 203] | 1 |
| 2 | Xếp A, i = 2 | 101 không lớn hơn 203, A = [101, 101, 203] | 2 |
| 3 | Xếp B, i = 1 | 101 không lớn hơn 203, B = [101, 203, 203] | 3 |
| 4 | Xếp B, i = 2 | 203 không lớn hơn 203, B = [101, 203, 203] | 4 |
| 5 | Đối chiếu vị trí 0 | 101 bằng 101, tiếp tục | 5 |
| 6 | Đối chiếu vị trí 1 | 101 khác 203, dừng | 6 |

Kết quả là `False` sau 6 phép so sánh mã. Hàm `compare_carts` trả về `Lệch món: cần đồng bộ lại`. Hai giỏ gốc giữ nguyên.
