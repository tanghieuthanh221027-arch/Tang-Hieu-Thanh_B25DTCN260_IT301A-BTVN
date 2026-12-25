# Phân tích và thiết kế: hợp nhất đơn flash sale Shopee

## 1. Input / Output

Mỗi máy chủ lưu một list các bộ (thời điểm, mã đơn, số lượng) có kiểu (str, str, int). Các đơn đã được xếp theo thời điểm tăng dần.

| Chức năng            | Dữ liệu nhập (kiểu)                           | Kết quả in ra khi hợp lệ                                                       | Thông báo trong các bẫy                                                                                                  |
| ---------------------- | ------------------------------------------------- | ---------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------- |
| 1. Xem đơn           | Hai list từ make_servers()                       | In riêng từng máy chủ, mỗi dòng gồm số thứ tự, giờ, mã và số lượng | Máy chủ rỗng thì không có dòng đơn nào ở phần đó.                                                              |
| 2. Chọn giải pháp   | Chuỗi "1" hoặc "2"                              | Ví dụ Đang dùng giải pháp 1                                                  | Lỗi: Giải pháp phải là 1 hoặc 2. Giữ nguyên giải pháp đang dùng.                                                 |
| 3. Hợp nhất          | Hai list và giải pháp hiện tại               | In các đơn đã trộn và dòng Giải pháp 2: 8 đơn, 7 phép so sánh        | Trùng giờ thì A trước B. Nếu một bên rỗng, trả bản sao bên còn lại và 0 phép so sánh khi trộn trực tiếp. |
| 4. Phân bổ hàng     | Chuỗi biểu diễn số nguyên từ 1 đến 100000 | In từng dòng như SP10001 nhận 2 sp và tổng số đơn được giao            | Lỗi: Số hàng phải là số nguyên từ 1 đến 100000. Nếu thiếu hàng, đơn cuối nhận phần còn lại.              |
| 5. Đo hai giải pháp | Bộ kích thước (2000, 4000, 8000)              | In n, thời gian tính bằng ms và số phép so sánh của mỗi cách             | Hai cách phải cho cùng thứ tự đơn và giữ nguyên dữ liệu gốc.                                                    |
| 6. Thoát              | Chuỗi "6"                                        | Tạm biệt!                                                                        | Chọn ngoài menu thì in “Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.”                                 |

Nếu cả hai máy chủ rỗng, hai hàm đều trả ([], 0). Kết quả luôn là list mới để việc thay đổi kết quả không làm thay đổi danh sách gốc.

## 2. Luồng chương trình

1. Gọi make_servers() một lần và chọn giải pháp 2 làm mặc định.
2. In menu, đọc lựa chọn và bỏ khoảng trắng hai đầu.
3. Chọn 1 để xem dữ liệu gốc. Khi chọn 2, gọi choose() trước rồi mới cập nhật hàm và số hiệu giải pháp nếu hợp lệ.
4. Chọn 3 hoặc 4 thì hợp nhất bằng hàm hiện tại. Chức năng 3 in kết quả và số phép so sánh. Chức năng 4 đọc số hàng, gọi allocate() rồi in số lượng giao cho từng đơn.
5. Chọn 5 để chạy benchmark(). Chọn 6 để thoát vòng lặp.
6. Nếu nhập sai, in thông báo tương ứng. Với ValueError, in thêm tiền tố “Lỗi: ” rồi quay lại menu.

Ví dụ kho có 6 sản phẩm. SP10001 nhận 2, SP10002 nhận 1, SP10004 nhận 1. Khi đến SP10005, kho chỉ còn 2 trong khi khách đặt 3 nên giao 2 rồi dừng. Chương trình in “Giao cho 4 đơn”.

## 3. Hai giải pháp: ý tưởng, hình, mã giả

Trong hình, 01 là SP10001 và các mã khác được rút gọn tương tự. Tất cả đơn đều đặt trong phút 10:00.

| Máy chủ | Mã theo thứ tự ban đầu | Giây đặt tương ứng |
| --------- | --------------------------- | ------------------------ |
| A         | 01, 04, 05, 08              | 01, 03, 03, 07           |
| B         | 02, 03, 06, 07              | 02, 03, 05, 06           |

### Giải pháp 1. Nối rồi dùng Merge sort

Nối A trước B. Chia đôi danh sách đến khi mỗi phần có tối đa một đơn. Trộn các phần từ nhỏ đến lớn theo thời điểm.

```mermaid
flowchart TD
    N["01 04 05 08 02 03 06 07"] --> A["01 04 05 08"]
    N --> B["02 03 06 07"]
    A --> P["01 + 04"]
    A --> Q["05 + 08"]
    B --> R["02 + 03"]
    B --> S["06 + 07"]
    P --> U["01 04 05 08"]
    Q --> U
    R --> V["02 03 06 07"]
    S --> V
    U --> K["01 02 04 05 03 06 07 08"]
    V --> K
```

```text
merge_v1(A, B)
    trả sort_count(A + B)

sort_count(items)
    nếu số đơn <= 1 thì trả (bản sao items, 0)
    mid = số đơn chia nguyên cho 2
    trái, c1 = sort_count(items[:mid])
    phải, c2 = sort_count(items[mid:])
    kết quả, c3 = merge_count(trái, phải)
    trả (kết quả, c1 + c2 + c3)
```

### Giải pháp 2. Trộn trực tiếp

Đặt hai chỉ số ở đầu hai danh sách. Mỗi lần lấy đơn có giờ sớm hơn rồi tăng chỉ số của bên vừa lấy. Nếu bằng giờ, lấy bên A. Khi một bên hết đơn, chép phần còn lại của bên kia.

| Bước | Đầu A | Đầu B | Đơn đưa vào kết quả | Lý do                           |
| ------ | ------- | ------- | -------------------------- | -------------------------------- |
| 1      | 01      | 02      | 01                         | A sớm hơn                      |
| 2      | 04      | 02      | 02                         | B sớm hơn                      |
| 3      | 04      | 03      | 04                         | Cùng giờ, lấy A               |
| 4      | 05      | 03      | 05                         | Cùng giờ, lấy A               |
| 5      | 08      | 03      | 03                         | B sớm hơn                      |
| 6      | 08      | 06      | 06                         | B sớm hơn                      |
| 7      | 08      | 07      | 07                         | B sớm hơn                      |
| 8      | 08      | Hết    | 08                         | Chép phần dư, không so sánh |

```text
merge_v2(A, B)
    trả merge_count(A, B)

merge_count(trái, phải)
    kết quả = []
    i = j = đếm = 0
    khi i < độ dài trái và j < độ dài phải
        tăng đếm lên 1
        nếu giờ của trái[i] <= giờ của phải[j]
            thêm trái[i] vào kết quả rồi tăng i
        ngược lại
            thêm phải[j] vào kết quả rồi tăng j
    nối phần còn lại của trái và phải vào kết quả
    trả (kết quả, đếm)
```

## 4. Số phép so sánh; tính ổn định của giải pháp 1

Chỉ tính mỗi lần so thời điểm của hai đơn. Gọi n là tổng số đơn.

- Giải pháp 1 có 4 lần trộn hai đơn lẻ, mỗi lần so sánh 1 lần. Hai lần trộn tiếp theo cần 2 phép mỗi lần vì từng máy chủ đã xếp sẵn. Lần cuối cần 7 phép. Tổng cộng 4 × 1 + 2 × 2 + 7 = 15 phép. Với n đơn, mỗi tầng trộn cần O(n) phép và có khoảng log₂(n) tầng nên tổng là O(n log n).
- Giải pháp 2 cần 7 phép trên mẫu. Với n ≥ 1, mỗi lần so sánh đưa một đơn vào kết quả, đơn cuối cùng được chép thẳng nên cần tối đa n − 1 phép. Trường hợp xấu nhất là O(n).

Giải pháp 1 nối A trước B nên mọi đơn của A đứng trước các đơn của B trong đầu vào. Khi trộn, điều kiện <= luôn lấy phần tử bên trái nếu bằng giờ. Mỗi lần trộn đều giữ thứ tự ban đầu giữa các đơn cùng giờ, nên toàn bộ Merge sort ổn định. Lúc 10:00:03, thứ tự là SP10004, SP10005 rồi SP10003. Nếu dùng dấu <, nhánh còn lại sẽ lấy đơn bên phải trước khi bằng giờ và làm sai thứ tự này.

## 5. So sánh 5 tiêu chí và số đo

| Tiêu chí           | Giải pháp 1                                                  | Giải pháp 2                                                             |
| -------------------- | -------------------------------------------------------------- | ------------------------------------------------------------------------- |
| Tốc độ            | O(n log n)                                                     | O(n) kể cả chép phần dư                                              |
| Bộ nhớ             | O(n) cho các list, thêm O(log n) cho ngăn xếp đệ quy     | O(n) cho kết quả, O(1) ngoài kết quả khi chép phần dư từng đơn |
| Dễ đọc            | Cần theo dõi bước chia, trộn và cộng số phép so sánh | Chỉ cần theo dõi hai chỉ số                                          |
| Dễ bảo trì        | Cần kiểm tra cả đệ quy và hàm trộn                     | Dùng trực tiếp hàm trộn, ít bước hơn                             |
| Phù hợp bối cảnh | Dùng được cả khi dữ liệu chưa xếp                     | Tận dụng hai danh sách đã xếp theo giờ                             |

Trong bản dùng extend với lát cắt, phần dư có thể tạo thêm list tạm O(n). Tổng bộ nhớ của giải pháp 2 vẫn là O(n).

Phiên bản Python, máy đo: Python 3.15.2 - 13th Gen Intel(R) Core(TM) i5-13420H , 15.710807800293 , Microsoft Windows 11 Home Single Language

Số đo tham khảo từ bản dựng lại theo các hàm đã trao đổi. Khởi tạo random.Random(18) một lần trước vòng lặp. Với mỗi n, tạo n/2 đơn cho mỗi máy chủ trước khi đo. Dùng cùng dữ liệu cho cả hai cách, đo mỗi cách một lần bằng timeit, đổi giây sang mili giây.

|    n | Giải pháp 1 (ms) | Giải pháp 2 (ms) | So sánh 1 | So sánh 2 |
| ---: | -----------------: | -----------------: | ---------: | ---------: |
| 2000 |                1.7 |                0.1 |      11795 |       1931 |
| 4000 |                3.1 |                0.3 |      25709 |       3981 |
| 8000 |                6.8 |                0.7 |      55445 |       7989 |

## 6. Lựa chọn

Chọn giải pháp 2 vì cả hai máy chủ đã gửi đơn theo thứ tự thời gian. Với 8.000 đơn, trộn trực tiếp cần 7.989 phép so sánh, trong khi nối rồi xếp lại cần 55.445 phép. Khi thử riêng với 200.000 đơn, giải pháp 2 mất khoảng 0,058 giây trên máy đo, dưới giới hạn 2 giây.

Nếu một trong hai máy chủ gửi đơn chưa xếp theo giờ, dùng giải pháp 1. Khi đó đơn ở đầu mỗi danh sách có thể chưa phải đơn sớm nhất nên trộn trực tiếp có thể giao sai thứ tự.
