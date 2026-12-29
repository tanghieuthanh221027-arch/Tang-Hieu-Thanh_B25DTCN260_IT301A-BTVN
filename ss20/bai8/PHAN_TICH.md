# Phân tích và thiết kế: tốc độ bốc dỡ Gemadept

## 1. Input / Output

Hàng chờ là list các tuple (mã tàu, số container), kiểu (str, int). Hai hàm tìm trả về (tốc độ nhỏ nhất, số lần gọi hours_needed). Mỗi lần kiểm tra tính tổng giờ của tất cả tàu.

| Chức năng          | Dữ liệu nhập (kiểu)                      | Kết quả in ra khi hợp lệ                                                                                     | Thông báo trong các bẫy                                                                                                                                                                         |
| -------------------- | -------------------------------------------- | ---------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1. Xem hàng chờ    | Không nhập thêm                           | Mỗi dòng gồm mã tàu và số container theo thứ tự cập bến                                               | Hàng rỗng thì không có dòng tàu nào.                                                                                                                                                        |
| 2. Thêm tàu        | Mã tàu và số container (str)             | Nhập “ gmd06 ” và “200” thì in “Đã thêm GMD06”                                                       | Lỗi: Mã tàu phải có dạng GMD và 2 chữ số. Nếu trùng, ví dụ “Lỗi: Mã tàu đã có: GMD03”. Sai số lượng thì in “Lỗi: Số container phải là số nguyên từ 1 đến 5000”. |
| 3. Chọn giải pháp | “1” hoặc “2” (str)                      | Ví dụ “Đang dùng giải pháp 1”                                                                            | Lỗi: Giải pháp phải là 1 hoặc 2. Giữ lựa chọn cũ.                                                                                                                                         |
| 4. Tìm tốc độ    | Số giờ (str chuyển sang int)              | In giờ từng tàu, tốc độ, tổng giờ và số lần kiểm tra. Với 20 giờ, kết quả là 90 container/giờ. | Lỗi: Số giờ phải là số nguyên từ 1 đến 10000. Nếu không có tàu, in “Lỗi: Chưa có tàu nào”. Nếu thiếu giờ, ví dụ “Lỗi: Không thể xong 5 tàu trong 4 giờ”.           |
| 5. Đo so sánh      | n bằng 100, 200, 400 và thời hạn 3n giờ | In thời gian theo ms và số lần kiểm tra của từng cách                                                    | Dữ liệu đo tách riêng để giữ nguyên hàng chờ. Hai cách phải trả cùng tốc độ.                                                                                                      |
| 6. Thoát            | “6” (str)                                  | Tạm biệt!                                                                                                      | Chọn ngoài menu thì in “Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.”                                                                                                        |

Với 5 tàu mẫu, nếu chỉ có 5 giờ thì mỗi tàu phải hoàn thành trong 1 giờ nên cần tốc độ 610. Nếu có 10.000 giờ thì tốc độ 1 đã đủ.

## 2. Luồng chương trình

1. Tạo hàng chờ bằng make_ships() một lần và chọn giải pháp 2.
2. Hiển thị menu, đọc lựa chọn và bỏ khoảng trắng ở hai đầu.
3. Chọn 1 để xem hàng chờ. Chọn 2 để kiểm tra định dạng mã, trùng mã và số container trước khi thêm tàu.
4. Chọn 3 để đổi hàm tìm tốc độ. Chỉ cập nhật số hiệu giải pháp khi choose() thành công.
5. Chọn 4 để kiểm tra số giờ, tìm tốc độ và in giờ của từng tàu. Cộng các giờ đã làm tròn rồi in kết quả tổng.
6. Chọn 5 để đo cả hai cách. Chọn 6 để kết thúc.
7. Nếu có ValueError, in thông báo kèm tiền tố “Lỗi: ” và quay lại menu.

## 3. Hai giải pháp: ý tưởng, tính đơn điệu, mã giả

Gọi n là số tàu, M là số container của tàu lớn nhất và T là thời hạn. Mỗi tàu có c container cần (c + s − 1) // s giờ ở tốc độ nguyên dương s. Phải làm tròn lên riêng từng tàu vì bến làm lần lượt.

Nếu s tăng, thời gian của từng tàu giảm hoặc giữ nguyên. Tổng giờ vì vậy không tăng. Một khi tốc độ s đã kịp, mọi tốc độ cao hơn cũng kịp.

| Tốc độ (container/giờ) | Tổng giờ | Kịp trong 20 giờ? |
| -------------------------: | ---------: | ------------------- |
|                          1 |       1620 | Không              |
|                         89 |         21 | Không              |
|                         90 |         20 | Có                 |
|                         91 |         19 | Có                 |
|                        100 |         19 | Có                 |
|                        610 |          5 | Có                 |

Đoạn tìm là [1, M]. Tốc độ nhỏ nhất được phép là 1. Ở tốc độ M, mỗi tàu cần đúng một giờ. Nếu T ≥ n thì M chắc chắn kịp. Nếu T < n, tăng tốc độ thêm cũng không thể hoàn thành. Cả hai cách đều kiểm tra hàng rỗng và thời hạn trước khi tìm.

### Giải pháp 1. Thử lần lượt

Thử từ tốc độ 1 rồi tăng từng đơn vị. Tốc độ đầu tiên kịp là nhỏ nhất vì mọi mức thấp hơn đã được kiểm tra.

```text
Kiểm tra tính khả thi
speed = 1
checks = 0
Lặp:
    checks = checks + 1
    Nếu hours_needed(ships, speed) <= T:
        Trả (speed, checks)
    speed = speed + 1
```

### Giải pháp 2. Tìm nhị phân trên tốc độ

Chọn tốc độ ở giữa đoạn đang xét. Nếu kịp thì ghi nhận và thử mức thấp hơn. Nếu trễ thì bỏ tất cả mức nhỏ hơn hoặc bằng tốc độ vừa thử.

```text
Kiểm tra tính khả thi
lo = 1
hi = M
best = M
checks = 0
Trong khi lo <= hi:
    mid = (lo + hi) // 2
    total = hours_needed(ships, mid)
    checks = checks + 1
    Nếu total <= T:
        best = mid
        hi = mid - 1
    Ngược lại:
        lo = mid + 1
Trả (best, checks)
```

## 4. Giải pháp 2: bất biến, chạy tay 20 giờ

Bất biến ở đầu mỗi vòng lặp là best luôn kịp và là tốc độ nhỏ nhất đã biết chắc kịp. Nếu còn tốc độ kịp nhỏ hơn best thì nó phải nằm trong [lo, hi].

1. Khởi tạo best = 610 vì có 5 tàu và 20 giờ. Chưa cần gọi hours_needed để biết mức này kịp.
2. Tính mid và gọi hours_needed đúng một lần.
3. Nếu tổng giờ ≤ 20, lưu mid vào best và xét tiếp bên trái. Dù vừa đủ 20 giờ, vẫn cần kiểm tra xem tốc độ thấp hơn có kịp không.
4. Nếu tổng giờ > 20, mọi mức từ lo đến mid đều trễ nên chuyển lo lên mid + 1.
5. Khi lo > hi, không còn mức nhỏ hơn best có thể kịp. Trả best và số lần kiểm tra.

Bảng ghi lo, hi trước mỗi lần thử và best sau khi cập nhật.

| Lần | lo |  hi | mid | Tổng giờ | Cập nhật | best |
| ---: | -: | --: | --: | ---------: | ---------- | ---: |
|    1 |  1 | 610 | 305 |          8 | hi = 304   |  305 |
|    2 |  1 | 304 | 152 |         13 | hi = 151   |  152 |
|    3 |  1 | 151 |  76 |         24 | lo = 77    |  152 |
|    4 | 77 | 151 | 114 |         16 | hi = 113   |  114 |
|    5 | 77 | 113 |  95 |         19 | hi = 94    |   95 |
|    6 | 77 |  94 |  85 |         22 | lo = 86    |   95 |
|    7 | 86 |  94 |  90 |         20 | hi = 89    |   90 |
|    8 | 86 |  89 |  87 |         22 | lo = 88    |   90 |
|    9 | 88 |  89 |  88 |         21 | lo = 89    |   90 |
|   10 | 89 |  89 |  89 |         21 | lo = 90    |   90 |

Kết thúc với lo = 90 và hi = 89. Ở tốc độ 90, năm tàu lần lượt cần 4, 2, 7, 1 và 6 giờ, tổng 20 giờ. Nếu giảm xuống 89, riêng GMD04 có 90 container phải tăng từ 1 lên 2 giờ, đẩy tổng lên 21 giờ. Vậy 90 là tốc độ nhỏ nhất. Hai hàm lần lượt trả (90, 90) và (90, 10).

## 5. So sánh 5 tiêu chí và số đo

| Tiêu chí           | Giải pháp 1                                     | Giải pháp 2                                                   |
| -------------------- | ------------------------------------------------- | --------------------------------------------------------------- |
| Tốc độ            | O(n × M) xấu nhất                              | O(n log(M + 1)) xấu nhất                                      |
| Bộ nhớ phụ        | O(1)                                              | O(1), dùng vòng lặp                                          |
| Dễ đọc            | Thử mức tiếp theo đến khi kịp               | Cần hiểu lo, hi và best                                      |
| Dễ bảo trì        | Ít điều kiện, dễ dùng để kiểm chứng     | Cần giữ đúng điều kiện đơn điệu và cập nhật biên |
| Phù hợp bối cảnh | Ví dụ nhỏ hoặc tốc độ cần tìm rất thấp | Hàng chờ dài, khoảng tốc độ rộng                        |

Mỗi lần gọi hours_needed duyệt n tàu. Nếu đáp án là s, giải pháp 1 gọi đúng s lần. Giải pháp 2 duyệt một lượt để tìm M rồi kiểm tra tối đa ⌊log₂ M⌋ + 1 lần. Với M ≤ 5.000, số lần kiểm tra không vượt quá 13.

Phiên bản Python, máy đo: Python 3.15.2 trên windows 11

Kết quả chức năng 5 trong môi trường chạy thử. Với mỗi n, khởi tạo lại random.Random(20), tạo một hàng chờ dùng chung và đặt T = 3n. Đo một lần mỗi cách bằng timeit.default_timer(), không tính thời gian sinh dữ liệu. Thời gian có thể thay đổi theo máy và lần chạy.

|   n | Giải pháp 1 (ms) | Giải pháp 2 (ms) | Kiểm tra 1 | Kiểm tra 2 |
| --: | -----------------: | -----------------: | ----------: | ----------: |
| 100 |                7.2 |                0.1 |         894 |          13 |
| 200 |               16.0 |                0.2 |         876 |          13 |
| 400 |               29.9 |                0.5 |         941 |          12 |

Hai cách cho cùng tốc độ trên 300 bộ ngẫu nhiên của đề. Khi đo riêng 100.000 tàu với hạt giống 8 và thời hạn 250.000 giờ, giải pháp 2 mất khoảng 0,11 giây và kiểm tra 13 lần. Tốc độ 1.250 cần 249.878 giờ, còn 1.249 cần 250.059 giờ.

## 6. Lựa chọn

Chọn giải pháp 2 làm mặc định. Với 400 tàu, số lần duyệt để kiểm tra tốc độ giảm từ 941 xuống 12 mà vẫn tìm được cùng đáp án. Giữ giải pháp 1 để đối chiếu khi kiểm thử vì cách thử tuần tự dễ kiểm tra bằng tay.
