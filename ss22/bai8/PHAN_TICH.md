# Phân tích và thiết kế: kỳ dòng tiền thấp nhất Techcombank

## 1. Input / Output

Dòng tiền ròng mỗi ngày bằng tiền thu trừ tiền chi, tính theo triệu đồng. Ngày đầu tiên ứng với chỉ số 0 trong danh sách.

| Chức năng             | Dữ liệu nhập (kiểu)                                  | Kết quả in ra khi hợp lệ                                                                           | Thông báo trong các bẫy                                                                                                                    |
| ----------------------- | -------------------------------------------------------- | ------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------- |
| 1. Xem dòng tiền      | Danh sách số nguyên có sẵn                          | In số tiền từng ngày kèm dấu và dòng “Có 15 ngày”                                          | Không cần nhập thêm dữ liệu                                                                                                              |
| 2. Chọn giải pháp    | Chuỗi "1" hoặc "2", cho phép khoảng trắng hai đầu | Đang dùng giải pháp 1 hoặc Đang dùng giải pháp 2                                              | Lỗi: Giải pháp phải là 1 hoặc 2. Giữ lựa chọn cũ khi nhập sai                                                                       |
| 3. Tìm kỳ thấp nhất | Chuỗi biểu diễn số nguyên k từ 1 đến 15          | Với k = 3, in “Kỳ 3 ngày: ngày 6 đến 8, dòng tiền ròng -41 triệu”                          | Lỗi: Số ngày phải là số nguyên từ 1 đến 15                                                                                           |
| 4. Tìm nhiều kỳ      | Chuỗi các số ngày cách nhau bằng dấu chấm phẩy  | Với “3; 5; 7”, in lần lượt các kỳ ngày 6–8, 4–8 và 2–8 với tổng -41, -24 và -37 triệu | Với “; ;”, in “Lỗi: Chưa nhập số ngày nào”. Với “3; 16”, in “Lỗi: Số thứ 2: Số ngày phải là số nguyên từ 1 đến 15” |
| 5. Đo thời gian       | Ba kích thước có sẵn, k = n // 4                    | In n và thời gian chạy của hai giải pháp theo mili giây                                         | Không cần nhập thêm dữ liệu                                                                                                              |
| 6. Thoát               | Chuỗi "6"                                               | Tạm biệt!                                                                                            | Kết thúc vòng lặp                                                                                                                          |

Nếu nhập lựa chọn ngoài menu, chương trình in “Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.”

Hai hàm tìm kỳ trả về cặp (ngày bắt đầu, tổng nhỏ nhất). Khi gọi trực tiếp, hai hàm trả về None nếu danh sách rỗng, k ≤ 0 hoặc k > n. Khi nhập qua menu, check_days kiểm tra dữ liệu trước khi gọi hàm tìm kỳ.

| Trường hợp                           | Dữ liệu                  | Kết quả mong đợi                        |
| --------------------------------------- | -------------------------- | ------------------------------------------- |
| Mọi tổng đều dương                | [4, 9, 6], k = 2           | (1, 13)                                     |
| Hai kỳ có tổng nhỏ nhất bằng nhau | [2, -5, 2], k = 2          | (1, -3), giữ kỳ đầu                     |
| Kỳ một ngày                          | Dữ liệu mẫu, k = 1      | (15, -20)                                   |
| Kỳ bằng cả danh sách                | Dữ liệu mẫu, k = 15     | (1, -13)                                    |
| Lịch sử dài                          | 300.000 ngày, k = 100.000 | Giải pháp 2 tìm đúng kỳ trong 2 giây |

## 2. Luồng chương trình

1. Tạo danh sách dòng tiền bằng make_flows() và chọn giải pháp 2 làm mặc định.
2. Hiển thị menu, đọc lựa chọn và bỏ khoảng trắng hai đầu.
3. Nếu chọn 1, in dòng tiền từng ngày và tổng số ngày.
4. Nếu chọn 2, gọi choose() để lấy hàm tìm kỳ. Chỉ cập nhật lựa chọn khi dữ liệu hợp lệ.
5. Nếu chọn 3, gọi check_days() để kiểm tra k, tìm kỳ rồi dùng show_period() để in kết quả.
6. Nếu chọn 4, gọi scan_many() để tách chuỗi, bỏ mục rỗng và kiểm tra từng số theo thứ tự. Khi tất cả đều hợp lệ, in lần lượt các kết quả.
7. Nếu chọn 5, gọi benchmark() và in bảng thời gian. Nếu chọn 6, in lời chào và thoát.
8. Nếu gặp ValueError, in “Lỗi: ” kèm thông báo. Sau mỗi lượt chưa thoát, quay lại menu.

## 3. Hai giải pháp: ý tưởng, hình, mã giả

Gọi n là số ngày và k là độ dài mỗi kỳ. Có n - k + 1 kỳ hợp lệ. Cả hai cách duyệt từ trái sang phải và chỉ cập nhật khi tổng mới nhỏ hơn kỷ lục nên giữ được kỳ sớm nhất khi bằng nhau.

### Giải pháp 1. Cộng lại từng kỳ

Với mỗi vị trí bắt đầu, đặt tổng về 0 rồi cộng đủ k ngày liên tiếp. Ví dụ với k = 3, hai kỳ đầu đều phải cộng lại ngày 2 và ngày 3.

| Kỳ  | Ngày 1 | Ngày 2 | Ngày 3 | Ngày 4 | Ngày 5 | Phép tính     |
| ---- | ------: | ------: | ------: | ------: | ------: | --------------- |
| 1–3 |      12 |      -5 |      -8 |         |         | 12 - 5 - 8 = -1 |
| 2–4 |         |      -5 |      -8 |      20 |         | -5 - 8 + 20 = 7 |
| 3–5 |         |         |      -8 |      20 |      -3 | -8 + 20 - 3 = 9 |

Mã giả

    n ← độ dài của flows
    Nếu k ≤ 0 hoặc k > n thì trả về None
    best_total ← None
    best_start ← 1
    Với i từ 0 đến n - k:
        total ← 0
        Với j từ i đến i + k - 1:
            total ← total + flows[j]
        Nếu best_total là None hoặc total < best_total:
            best_total ← total
            best_start ← i + 1
    Trả về (best_start, best_total)

### Giải pháp 2. Cửa sổ trượt

Tính tổng k ngày đầu một lần. Mỗi khi dịch sang phải một ngày, trừ giá trị của ngày rời cửa sổ rồi cộng giá trị của ngày mới.

| Lần dịch             | Ngày bỏ     | Hai ngày giữ lại | Ngày thêm   | Tổng mới          |
| ---------------------- | ------------- | ------------------- | ------------- | ------------------- |
| Từ kỳ 1–3 sang 2–4 | Ngày 1 (+12) | Ngày 2, 3          | Ngày 4 (+20) | -1 - 12 + 20 = 7    |
| Từ kỳ 2–4 sang 3–5 | Ngày 2 (-5)  | Ngày 3, 4          | Ngày 5 (-3)  | 7 - (-5) + (-3) = 9 |

Kỷ lục ban đầu là tổng k ngày đầu, ngày bắt đầu là 1. Nếu đặt kỷ lục bằng 0, với [4, 9, 6] và k = 2, cả 13 và 15 đều lớn hơn 0. Khi đó chương trình giữ giá trị 0 dù không có kỳ nào đạt tổng này.

Khi right là chỉ số cuối của cửa sổ, chỉ số đầu là right - k + 1. Vì ngày được đếm từ 1 nên ngày bắt đầu là right - k + 2. Ví dụ right = 7 và k = 3 thì cửa sổ bắt đầu từ ngày 6.

Mã giả

    n ← độ dài của flows
    Nếu k ≤ 0 hoặc k > n thì trả về None
    total ← tổng k phần tử đầu
    best_total ← total
    best_start ← 1
    Với right từ k đến n - 1:
        total ← total - flows[right - k] + flows[right]
        Nếu total < best_total:
            best_total ← total
            best_start ← right - k + 2
    Trả về (best_start, best_total)

## 4. Chạy tay giải pháp 2 với kỳ 3 ngày

Tám ngày đầu có dòng tiền lần lượt là +12, -5, -8, +20, -3, -15, -9, -17 triệu đồng. Cột kỷ lục ghi (ngày bắt đầu, tổng nhỏ nhất) sau mỗi lần xét.

| Kỳ  | Ngày thêm vào | Ngày bỏ ra | Tổng                 | Kỷ lục |
| ---- | ---------------- | ------------ | --------------------- | -------- |
| 1–3 | 1, 2, 3          | Không có   | 12 - 5 - 8 = -1       | (1, -1)  |
| 2–4 | 4 (+20)          | 1 (+12)      | -1 - 12 + 20 = 7      | (1, -1)  |
| 3–5 | 5 (-3)           | 2 (-5)       | 7 - (-5) - 3 = 9      | (1, -1)  |
| 4–6 | 6 (-15)          | 3 (-8)       | 9 - (-8) - 15 = 2     | (1, -1)  |
| 5–7 | 7 (-9)           | 4 (+20)      | 2 - 20 - 9 = -27      | (5, -27) |
| 6–8 | 8 (-17)          | 5 (-3)       | -27 - (-3) - 17 = -41 | (6, -41) |

Bảy kỳ còn lại có tổng lần lượt là 4, 11, 22, -19, -21, 10 và 1. Vậy kỳ thấp nhất kéo dài từ ngày 6 đến ngày 8, với dòng tiền ròng -41 triệu đồng.

## 5. Số âm và cửa sổ trượt

Cửa sổ trượt vẫn đúng khi có số âm vì hai kỳ liên tiếp luôn có chung k - 1 ngày. Chỉ cần loại giá trị của ngày cũ và thêm giá trị của ngày mới. Khi bỏ ngày có dòng tiền -5 triệu, tổng tăng 5 triệu vì trừ một số âm. Thuật toán xét đủ mọi kỳ nên không cần giả định tổng sẽ tăng hay giảm khi dịch cửa sổ.

## 6. So sánh 5 tiêu chí và số đo

| Tiêu chí           | Giải pháp 1                                                       | Giải pháp 2                                               |
| -------------------- | ------------------------------------------------------------------- | ----------------------------------------------------------- |
| Tốc độ            | O((n - k + 1) × k). Khi k = n // 4, thời gian tăng theo bậc hai | O(n). Tính tổng ban đầu rồi trượt n - k lần         |
| Bộ nhớ phụ        | O(1), dùng biến tính tổng và lưu kỷ lục                     | O(1), cập nhật tổng tại chỗ                            |
| Dễ đọc            | Hai vòng lặp bám sát cách cộng từng kỳ                      | Cần hiểu chỉ số ngày thêm và ngày bỏ               |
| Dễ bảo trì        | Dễ kiểm tra từng kỳ, thuận tiện làm bản đối chiếu        | Cần kiểm thử kỹ công thức đổi chỉ số sang ngày   |
| Phù hợp bối cảnh | Dữ liệu ít hoặc cần kiểm tra kết quả                        | Lịch sử dài, kỳ nhiều ngày hoặc có nhiều truy vấn |

Phiên bản Python, máy đo: Python 3.15.2 , windows 11

Chức năng 5 dùng hạt giống 22, sinh dòng tiền từ -50 đến 50 triệu đồng. Mỗi giải pháp chạy một lần trên cùng dữ liệu của từng kích thước, không tính thời gian sinh dữ liệu.

| Số ngày n | Độ dài kỳ k | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
| ----------: | --------------: | -----------------: | -----------------: |
|       2.000 |             500 |               23.6 |               0.13 |
|       4.000 |           1.000 |              106.2 |               0.26 |
|       8.000 |           2.000 |              402.7 |               0.53 |

Khi n tăng từ 2.000 lên 8.000, thời gian của giải pháp 1 tăng khoảng 17 lần, còn giải pháp 2 tăng khoảng 4 lần. Kết quả phù hợp với độ phức tạp của hai cách khi k tăng cùng n.

## 7. Lựa chọn

Chọn giải pháp 2 làm mặc định. Với 8.000 ngày và kỳ 2.000 ngày, giải pháp 1 phải cộng lại 2.000 giá trị ở từng kỳ trong số 6.001 kỳ. Giải pháp 2 chỉ tính tổng ban đầu một lần rồi cập nhật 6.000 lần. Cách này giữ nguyên kết quả, dùng O(1) bộ nhớ phụ và phù hợp với lịch sử giao dịch dài.
