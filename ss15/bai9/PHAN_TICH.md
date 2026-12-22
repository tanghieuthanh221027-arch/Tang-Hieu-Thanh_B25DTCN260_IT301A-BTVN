# Phân tích và thiết kế: bảng xếp hạng shop

## 1. Input / Output

Bảng ban đầu rỗng. Mã shop được bỏ khoảng trắng hai đầu và chuyển thành chữ hoa bằng `normalize`. Mã hợp lệ gồm SL và đúng 3 chữ số. Điểm hợp lệ nằm trong đoạn [0, 5]. Các phương thức trả về thông báo khi có lỗi và giữ nguyên bảng.

| Phương thức | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `add` | `code: str`, `rating: int` hoặc `float` | Chuỗi như `Đã thêm SL101: 4.6 sao`. Shop được đặt đúng hạng. | Kiểm tra lần lượt mã, điểm, trùng. Ví dụ `Mã không hợp lệ: SL1A4`, `Điểm không hợp lệ: 5.3`, `Shop đã có: SL101`. |
| `update` | `code: str`, `rating: int` hoặc `float` | Chuỗi như `Đã cập nhật SL105: 3.8 -> 4.95 sao`. Số shop giữ nguyên. | Điểm sai trả `Điểm không hợp lệ: 7` trước khi tra mã. Điểm đúng nhưng thiếu shop trả `Không có shop SL999`. |
| `top` | `k: int` | `list[str]` gồm tối đa k dòng theo thứ hạng, ví dụ `1. SL102 4.9 sao`. | Nếu k ≤ 0 hoặc bảng rỗng thì trả `[]`. Nếu k lớn hơn số shop thì trả cả bảng. |
| `rank_of` | `code: str` | Chuỗi gồm mã chuẩn hóa, hạng tính từ 1 và tổng số shop, ví dụ `SL103 đứng thứ 4/4`. | Mã chưa có trả `Không có shop SL777`. Chữ thường và khoảng trắng hai đầu không làm thay đổi kết quả tra cứu. |

## 2. Thiết kế dữ liệu và hàm so sánh

- `self._ranking` là list các tuple `(code, rating)` đã xếp theo thứ hạng. Shop tại chỉ số i đứng thứ i + 1.
- `self._ratings` là dict ánh xạ mã shop sang điểm hiện tại. Kiểm tra mã trùng và lấy điểm cũ mất trung bình O(1). Để tìm thứ hạng vẫn phải dò list vì dict chỉ lưu điểm.
- Mỗi mã xuất hiện đúng một lần trong list và có cùng điểm ở cả hai cấu trúc. Hai cấu trúc cùng lưu n shop nên tổng bộ nhớ lưu trữ là O(n).

Shop A đứng trước B khi A có điểm cao hơn. Nếu điểm bằng nhau, so sánh hai mã theo thứ tự chuỗi tăng dần. Ví dụ, SL101 và SL103 cùng 4.6 sao thì SL101 đứng trước, dù được thêm sau.

Mã giả của phép so sánh dùng trong cả `add` và `update`

```text
Đứng_trước(A, B):
    Nếu điểm_A khác điểm_B:
        Trả về điểm_A > điểm_B
    Trả về mã_A < mã_B
```

Trong code, điều kiện này được viết trực tiếp trong vòng lặp. Khi thêm shop, lưu cặp mới vào biến tạm rồi dùng append để tạo một ô ở cuối list. Dịch từng shop phải đứng sau cặp mới sang phải một ô. Khi dừng, đặt cặp mới vào vị trí j + 1.

## 3. Giải thuật update từng bước và lưu đồ

- B1. Chuẩn hóa mã shop.
- B2. Nếu điểm mới nằm ngoài đoạn [0, 5], trả thông báo điểm không hợp lệ.
- B3. Nếu mã chưa có trong `_ratings`, trả thông báo không có shop.
- B4. Lưu điểm cũ vào `old_rating` để dùng trong thông báo cuối.
- B5. Dò `_ranking[i][0]` theo mã. Khi tìm thấy, gọi `_ranking.pop(i)` rồi dừng tìm.
- B6. Tạo `new_shop = (code, rating)`, thêm vào cuối list và đặt `j = len(self._ranking) - 2`.
- B7. Khi j ≥ 0 và shop mới phải đứng trước shop tại j, dịch phần tử ở j sang j + 1 rồi giảm j đi 1. Dừng khi đến đầu bảng hoặc gặp shop đã đứng đúng phía trước.
- B8. Ghi `new_shop` vào ô j + 1, cập nhật `_ratings[code]` và trả thông báo gồm điểm cũ và điểm mới.

Phải bỏ cặp cũ trước khi chèn lại vì nếu giữ cả hai, cùng một mã sẽ chiếm hai hạng và tổng số shop tăng sai. Sau khi bỏ cặp cũ, các shop còn lại vẫn đúng thứ tự nên chỉ cần chèn lại một shop.

```mermaid
flowchart TD
    A([Bắt đầu]) --> B[Chuẩn hóa mã shop]
    B --> C{Điểm từ 0 đến 5?}
    C -- Không --> D([Trả lỗi điểm không hợp lệ])
    C -- Có --> E{Mã đã có trong bảng?}
    E -- Không --> F([Trả thông báo không có shop])
    E -- Có --> G[Lưu điểm cũ và tìm vị trí theo mã]
    G --> H[Xóa cặp cũ khỏi danh sách]
    H --> I["Thêm cặp mới vào cuối và đặt j = n - 2"]
    I --> J{"j còn trong bảng?"}
    J -- Có --> K{"Shop mới đứng trước shop tại j?"}
    K -- Có --> L["Dịch phần tử sang phải và giảm j"]
    L --> J
    J -- Không --> M["Đặt cặp mới ở vị trí j + 1"]
    K -- Không --> M
    M --> N[Cập nhật điểm trong dictionary]
    N --> O([Trả thông báo thành công])
```

Ví dụ, khi SL105 tăng từ 3.8 lên 4.95, lần lượt dịch SL103, SL101 và SL102 sang phải. Khi j = −1, đặt SL105 ở chỉ số 0. Bảng vẫn có 4 shop và SL103 chuyển xuống hạng 4.

## 4. Chạy tay bảy lệnh add

Các shop trong cột cuối được ghi từ hạng cao xuống hạng thấp, kèm điểm trong ngoặc.

| Lệnh | Thông báo | Bảng sau lệnh |
|---|---|---|
| `add("SL101", 4.6)` | Đã thêm SL101: 4.6 sao | SL101 (4.6) |
| `add("SL102", 4.9)` | Đã thêm SL102: 4.9 sao | SL102 (4.9) → SL101 (4.6) |
| `add(" sl103 ", 4.6)` | Đã thêm SL103: 4.6 sao | SL102 (4.9) → SL101 (4.6) → SL103 (4.6) |
| `add("SL1A4", 4.0)` | Mã không hợp lệ: SL1A4 | SL102 (4.9) → SL101 (4.6) → SL103 (4.6) |
| `add("SL104", 5.3)` | Điểm không hợp lệ: 5.3 | SL102 (4.9) → SL101 (4.6) → SL103 (4.6) |
| `add("SL101", 3.0)` | Shop đã có: SL101 | SL102 (4.9) → SL101 (4.6) → SL103 (4.6) |
| `add("SL105", 3.8)` | Đã thêm SL105: 3.8 sao | SL102 (4.9) → SL101 (4.6) → SL103 (4.6) → SL105 (3.8) |

Có 4 lần thêm thành công. Lệnh thứ 6 bị từ chối nên điểm của SL101 vẫn là 4.6.

## 5. Bộ dữ liệu thử

Mỗi dòng là một trường hợp độc lập, trừ hai lần cập nhật SL105 được thực hiện liên tiếp trên bảng cuối mục 4.

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| Đã có SL101, gọi `add(" sl101 ", 3.0)` | Không thêm trùng sau chuẩn hóa | `Shop đã có: SL101`, điểm vẫn là 4.6 |
| `add("SL1A4", 4.0)` | Từ chối mã chứa chữ trong phần số | `Mã không hợp lệ: SL1A4` |
| Thêm SL109, SL101, SL105 cùng 4.6 sao vào bảng rỗng | SL101 → SL105 → SL109 | `top(3)` trả đúng thứ tự SL101 → SL105 → SL109 |
| `add("SL104", 5.3)` | Báo điểm sai, không thêm SL104 | `Điểm không hợp lệ: 5.3` |
| `update("SL999", 7)` khi chưa có SL999 | Ưu tiên báo điểm sai | `Điểm không hợp lệ: 7` |
| `update("SL999", 4.0)` khi chưa có SL999 | Báo thiếu shop | `Không có shop SL999` |
| `update("SL105", 4.95)`, sau đó `rank_of("sl105")` | Shop cuối lên đầu, vẫn có 4 shop | `Đã cập nhật SL105: 3.8 -> 4.95 sao`, `SL105 đứng thứ 1/4` |
| Tiếp tục `update("SL105", 0)` | Điểm 0 hợp lệ, shop đầu xuống cuối | `SL105 đứng thứ 4/4`, chỉ xuất hiện một lần |
| Trên bảng 4 shop, gọi `top(0)` và `top(10)` | List rỗng và toàn bộ 4 shop | `[]` và 4 dòng |
| `rank_of("SL777")` khi chưa có SL777 | Báo không tìm thấy | `Không có shop SL777` |
| Thêm 1.000 mã SL000–SL999 rồi cập nhật 2.000 lần với hạt giống 9 | Dưới 3 giây, đủ 1.000 mã, đúng điểm và thứ tự | Khoảng 0,210 giây. Cả 1.000 vị trí và điểm đều khớp với kết quả đối chiếu. SL065 đứng đầu với 5.0 sao. |

Bản dựng lại từ các phương thức đã sửa đạt 6/6 kiểm thử của đề trên CPython 3.12.16, Linux x86_64, Intel Xeon Platinum 8573C. Thời gian ở dòng cuối được đo riêng từ lúc bắt đầu thêm shop đến khi cập nhật xong, chưa tính thời gian đối chiếu kết quả.

## 6. Độ phức tạp

Gọi n là số shop và m = max(0, min(k, n)). Xét mã shop có độ dài cố định, thao tác trên dict có chi phí trung bình O(1). Bộ nhớ phụ dưới đây không tính bảng lưu sẵn và phần kết quả trả về.

| Phương thức | Thời gian | Bộ nhớ phụ |
|---|---|---|
| `add` | O(n) khi phải dịch toàn bộ bảng. Nếu thêm cuối, chi phí trung bình khấu hao O(1). | O(1) cho cặp mới và các biến chỉ số |
| `update` | O(n) vì tìm vị trí, xóa và chèn lại đều mất tối đa O(n), các bước thực hiện nối tiếp. | O(1) cho điểm cũ, cặp mới và chỉ số |
| `top` | O(m) nếu m > 0 vì chỉ tạo m dòng. O(1) khi kết quả rỗng. | O(1) ngoài list kết quả có m dòng, kích thước O(m) |
| `rank_of` | Mã không có mất trung bình O(1) nhờ dict. Mã có trong bảng cần dò tối đa n vị trí, tức O(n). | O(1) cho tổng số shop và chỉ số |

### So với việc chạy lại Insertion Sort sau mỗi lần cập nhật

Insertion Sort trên một bảng bất kỳ có thể mất O(n²). Riêng bài này, nếu bảng vốn đã xếp và chỉ một shop đổi điểm tại chỗ, mọi cặp sai thứ tự đều liên quan tới shop đó. Có tối đa n − 1 cặp như vậy nên chạy lại Insertion Sort chuẩn trên bảng gần xếp này cũng chỉ mất O(n).

Cách bỏ rồi chèn lại tập trung vào shop vừa thay đổi, tránh thực hiện một lượt chèn cho từng shop còn lại. Tuy vậy, việc dò vị trí và xóa ở giữa list vẫn tốn thời gian tuyến tính. Lợi ích ở đây là đơn giản hóa việc duy trì thứ tự, không phải giảm bậc thời gian trong trường hợp chỉ một shop đổi điểm.
