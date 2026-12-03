# Phân tích và thiết kế: bảng xếp hạng Liên Quân

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
| ----------- | ----------------------- | ---------------------------- | --------------------------- |
| 1. Xem top k | `k`: chuỗi nhập từ bàn phím, sau khi kiểm tra phải chuyển được thành số nguyên dương. | Mỗi người chơi: `<hạng>. <tên> - <điểm> điểm`. Nếu `k` lớn hơn số người chơi thì in toàn bộ danh sách. | `Lỗi: Số người phải là số nguyên dương` khi nhập không phải số nguyên hoặc `k <= 0`. Danh sách rỗng thì không có người chơi nào được in. |
| 2. Cập nhật điểm sau trận | `name`: tên người chơi (chuỗi); `delta_text`: điểm trận (chuỗi biểu diễn số nguyên từ -100 đến 100, chấp nhận dạng `+25`, `-40`). | `<Tên> có <điểm mới> điểm, hạng <hạng>/<tổng số người chơi>.` Điểm mới không nhỏ hơn 0. | `Lỗi: Không có người chơi <tên>` nếu không tìm thấy tên. `Lỗi: Điểm trận phải là số nguyên từ -100 đến 100` nếu điểm không phải số nguyên hoặc nằm ngoài khoảng cho phép. |
| 3. Tra cứu hạng | `name`: tên người chơi (chuỗi), không phân biệt chữ hoa/chữ thường. | `Hạng của <tên>: <h>/<n> (<điểm> điểm).` | `Không có người chơi <tên>` nếu tên không tồn tại. |
| 4. Đo so sánh bản cũ và bản mới | Các kích thước `n = 500, 1000, 2000`; dữ liệu giả lập từ `make_big_players(n)`. | In bảng `n | bản cũ (ms) | bản mới (ms)`. Có thêm hệ số so với lần đo trước trong chương trình menu. | Không có dữ liệu nhập trực tiếp. Thời gian đo có thể thay đổi theo máy, phiên bản Python và tải hệ thống. |
| 5. Thoát | Lựa chọn menu là chuỗi `"5"`. | `Đã khóa bảng xếp hạng. GG!` | Nếu lựa chọn không thuộc `"1"` đến `"5"`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` Sau đó chương trình hiển thị lại menu. |

**Các quy tắc dữ liệu cần lưu ý:**
- Tên được so sánh sau khi bỏ khoảng trắng ở hai đầu và chuyển về chữ thường, vì vậy không phân biệt hoa/thường.
- Khi bằng điểm, người có vị trí đứng trước trong danh sách đăng ký được xếp hạng cao hơn.
- Khi trừ điểm khiến điểm mới âm, điểm được đưa về `0`.
- Các hàm nghiệp vụ trong `xep_hang.py` không trực tiếp gọi `input()` hoặc `print()`; phần nhập và hiển thị được xử lý ở `main.py`.

**Luồng chương trình tổng quát:**
1. Gọi `make_players()` để tạo danh sách người chơi mẫu.
2. Hiển thị menu và nhận lựa chọn.
3. Với lựa chọn `1`, nhận `k`, kiểm tra số nguyên dương, gọi `top_fast()` và in kết quả.
4. Với lựa chọn `2`, nhận tên và điểm trận, gọi `apply_match()`. Nếu cập nhật thành công, gọi `rank_fast()` để lấy hạng mới.
5. Với lựa chọn `3`, tìm người chơi bằng `find_player()`. Nếu tồn tại, gọi `rank_fast()` và in hạng.
6. Với lựa chọn `4`, gọi `benchmark()` cho ba kích thước quy định và in kết quả đo.
7. Với lựa chọn `5`, in thông báo thoát và kết thúc vòng lặp. Nếu lựa chọn không hợp lệ, thông báo lỗi rồi quay lại menu.

## 2. Phân tích bản cũ

| Hàm      | Việc làm | Số bước theo n | Big-O |
| --------- | ---------- | ----------------- | ----- |
| `top_slow`  | Tạo bản sao danh sách, mỗi lượt tìm người có điểm cao nhất trong phần còn lại, đưa người đó vào kết quả rồi loại khỏi danh sách tạm. | Nếu lấy đủ n người: xét lần lượt n, n-1, ..., 1 phần tử; tổng số lượt xét là `n(n+1)/2`. Nếu lấy k người thì xấp xỉ `kn - k(k-1)/2`. | `O(kn)`; trường hợp lấy toàn bộ bảng (`k = n`) là `O(n²)`. |
| `rank_slow` | Gọi `top_slow(players, len(players))` để dựng toàn bộ bảng xếp hạng, sau đó duyệt bảng đã sắp xếp để tìm tên người chơi. | Dựng bảng cần khoảng `n(n+1)/2` lượt xét, sau đó tìm tên tối đa n bước. | `O(n²)`. |

**Vì sao `rank_slow()` chậm?**

Mặc dù người dùng chỉ yêu cầu hạng của một người, `rank_slow()` vẫn gọi `top_slow()` để sắp xếp toàn bộ n người chơi trước. Chi phí dựng bảng là `O(n²)`, lớn hơn nhiều so với lượt tìm tên `O(n)`. Vì vậy, thao tác tra cứu một người có chi phí gần tương đương việc xây dựng toàn bộ bảng xếp hạng.

## 3. Thiết kế bản mới; bằng điểm

### Hàm `top_fast(players, k)`

- Nếu `k <= 0` hoặc danh sách rỗng thì trả về danh sách rỗng.
- Dùng `sorted(players, key=lambda player: player[1], reverse=True)` để tạo danh sách mới, sắp xếp theo điểm giảm dần.
- Trả về `ranked_players[:k]`, tức tối đa k người đứng đầu.
- `sorted()` tạo danh sách mới nên không làm thay đổi thứ tự của danh sách đăng ký ban đầu.
- Không gọi `top_slow()`.

**Xử lý trường hợp bằng điểm:** Python sử dụng phép sắp xếp ổn định. Khi hai phần tử có cùng khóa (ở đây là điểm), thứ tự tương đối ban đầu của chúng được giữ nguyên. Do đó, người đăng ký trước vẫn đứng trước người đăng ký sau khi bằng điểm. Ví dụ, `ShadowFox` xuất hiện trước `KiraVN` trong danh sách ban đầu và cả hai có 2350 điểm, nên `ShadowFox` vẫn xếp trên `KiraVN`, kể cả khi dùng `reverse=True`.

### Hàm `rank_fast(players, name)`

Hàm không sắp xếp danh sách và không gọi `rank_slow()`.

1. Chuẩn hóa tên cần tìm bằng cách bỏ khoảng trắng hai đầu và chuyển về chữ thường.
2. Duyệt danh sách lần thứ nhất để tìm người chơi, đồng thời lưu điểm và chỉ số đăng ký của người đó. Nếu không tìm thấy thì trả về `None`.
3. Duyệt danh sách lần thứ hai, đếm số người có điểm cao hơn người cần tìm; nếu bằng điểm thì chỉ đếm người có chỉ số nhỏ hơn.
4. Hạng của người chơi bằng số người đứng trước cộng 1.

Điều kiện xác định một người đứng trước người cần tra cứu:

```python
score > target_score or (score == target_score and index < target_index)
```

Điều kiện này bảo đảm đúng cả hai quy tắc: điểm cao hơn xếp trước; bằng điểm thì người đăng ký trước xếp trước.

## 4. Big-O và số đo

### Độ phức tạp của bản mới

| Hàm | Phân tích số bước | Big-O thời gian | Bộ nhớ phụ |
|---|---|---|---|
| `top_fast` | Sắp xếp n người bằng `sorted()`, sau đó lấy tối đa k phần tử đầu. | `O(n log n)` trong trường hợp tổng quát. | `O(n)` do `sorted()` tạo danh sách mới. |
| `rank_fast` | Một lượt tìm người chơi và một lượt đếm người đứng trước; mỗi lượt tối đa n phần tử. | `O(n) + O(n) = O(n)`. | `O(1)` vì chỉ dùng một số biến lưu tên, điểm, chỉ số và bộ đếm. |

### Đo thời gian tra cứu hạng

Phiên bản Python, máy đo: **Cần điền phiên bản Python và cấu hình máy đang sử dụng sau khi chạy chương trình chức năng 4.**

| n     | Bản cũ (ms) | Bản mới (ms) |
| ----- | ------------- | -------------- |
| 500   | Chạy `python main.py`, chọn 4 để lấy số đo thực tế. | Chạy `python main.py`, chọn 4 để lấy số đo thực tế. |
| 1.000 | Chạy `python main.py`, chọn 4 để lấy số đo thực tế. | Chạy `python main.py`, chọn 4 để lấy số đo thực tế. |
| 2.000 | Chạy `python main.py`, chọn 4 để lấy số đo thực tế. | Chạy `python main.py`, chọn 4 để lấy số đo thực tế. |

**Nhận xét về xu hướng:** `rank_slow()` có độ phức tạp `O(n²)`, nên khi n tăng gấp đôi, thời gian thường tăng xấp xỉ 4 lần. `rank_fast()` có độ phức tạp `O(n)`, nên khi n tăng gấp đôi, thời gian thường tăng xấp xỉ 2 lần. Đây là xu hướng lý thuyết; số đo thực tế cần được lấy trên máy chạy bài và có thể dao động do môi trường thực thi.

## Nghiên cứu mở rộng

### Thực nghiệm `sorted()` trên 200.000 số

Tạo bốn bộ dữ liệu, mỗi bộ có 200.000 số:
- **Ngẫu nhiên:** các số được xáo trộn ngẫu nhiên.
- **Đã xếp:** dãy số tăng dần.
- **Xếp ngược:** dãy số giảm dần.
- **Đã xếp, đảo 1%:** tạo dãy tăng dần rồi đảo vị trí khoảng 1% số phần tử.

Dùng `timeit` để đo riêng thời gian gọi `sorted()` trên từng bộ dữ liệu. Nên tạo dữ liệu trước khi đo và sắp xếp bản sao của dữ liệu để các lần đo không ảnh hưởng lẫn nhau.

| Dữ liệu 200.000 số | Thời gian sorted (ms) |
| --------------------- | ---------------------- |
| Ngẫu nhiên          | Điền kết quả chạy `nghien_cuu.py`. |
| Đã xếp             | Điền kết quả chạy `nghien_cuu.py`. |
| Xếp ngược          | Điền kết quả chạy `nghien_cuu.py`. |
| Đã xếp, đảo 1%   | Điền kết quả chạy `nghien_cuu.py`. |

### Tính ổn định và Timsort:

**Tính ổn định (stable sort)** là tính chất của thuật toán sắp xếp trong đó các phần tử có cùng khóa vẫn giữ nguyên thứ tự tương đối như trong danh sách ban đầu. Với bảng xếp hạng, khóa sắp xếp là điểm. Vì vậy, khi hai người bằng điểm, người đăng ký trước vẫn được đặt trước. Đây là lý do `top_fast()` có thể chỉ sắp xếp theo điểm mà vẫn đúng yêu cầu nghiệp vụ.

Python dùng Timsort cho `list.sort()` và `sorted()`. Đây là thuật toán sắp xếp ổn định, có tính thích nghi, kết hợp ý tưởng của insertion sort và merge sort. Timsort tìm các đoạn dữ liệu vốn đã có thứ tự (gọi là *run*), xử lý các đoạn ngắn và ghép các đoạn đã sắp xếp lại với nhau.

Timsort thường chạy nhanh trên dữ liệu gần như đã xếp vì có thể tận dụng các đoạn có thứ tự sẵn, thay vì xử lý toàn bộ dữ liệu như một dãy hoàn toàn ngẫu nhiên. Dữ liệu đã xếp có thể tạo thành một run dài; dữ liệu xếp ngược cũng có cấu trúc đơn giản để nhận diện; dữ liệu chỉ bị đảo một tỷ lệ nhỏ vẫn có thể giữ nhiều đoạn đã có thứ tự. Vì vậy thời gian chạy có thể thấp hơn đáng kể so với dữ liệu ngẫu nhiên. Cần dùng `nghien_cuu.py` để đo và kiểm chứng trên máy thực tế.

**Ví dụ minh họa tính ổn định:**

```python
players = [
    ["ShadowFox", 2350],
    ["Bông", 1980],
    ["KiraVN", 2350]
]

result = sorted(players, key=lambda player: player[1], reverse=True)
```

Kết quả vẫn giữ `ShadowFox` trước `KiraVN` vì hai người bằng điểm và `ShadowFox` đứng trước trong danh sách ban đầu.

### Nguồn đã đọc:

1. Python Software Foundation, *Sorting Techniques – Python 3.10 Documentation*: https://docs.python.org/3.10/howto/sorting.html
   - Tham khảo cách dùng `sorted()`, khóa sắp xếp và tính ổn định của phép sắp xếp.
2. Python Software Foundation, *Sorting Techniques – Python Documentation*: https://docs.python.org/3/howto/sorting.html
   - Tham khảo stable sort, `reverse=True` và việc sắp xếp tận dụng thứ tự có sẵn trong dữ liệu.
3. Python Software Foundation, *CPython – listsort.txt*: https://github.com/python/cpython/blob/main/Objects/listsort.txt
   - Tham khảo mô tả kỹ thuật về Timsort, run và cách ghép các đoạn đã có thứ tự.

**Ghi chú:** Các ô thời gian trong hai bảng thực nghiệm được để chờ điền vì chưa có kết quả chạy `main.py` và `nghien_cuu.py` trên máy của người nộp bài. Không nên sử dụng số liệu ước lượng thay cho kết quả đo thực tế.
