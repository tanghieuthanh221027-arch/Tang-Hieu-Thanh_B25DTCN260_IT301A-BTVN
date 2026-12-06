# Phân tích và thiết kế: thưởng chuỗi ngày mua Bách Hóa Xanh

## 1. Input / Output

| Chức năng                             | Dữ liệu nhập (kiểu)                                                     | Kết quả in ra khi hợp lệ                                                                            | Thông báo trong các bẫy                                                                                                                                                           |
| --------------------------------------- | --------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1. Xem các ngày mua gần nhất        | k (số nguyên dương)                                                     | In k ngày mua gần nhất theo thứ tự mới nhất trước. Ví dụ: 2026-11-13, 2026-11-12, 2026-11-11 | Lỗi: Số ngày phải là số nguyên dương nếu k không hợp lệ. Nếu k lớn hơn số ngày hiện có thì in toàn bộ lịch sử.                                               |
| 2. Ghi ngày mua                        | Chuỗi ngày dạng YYYY-MM-DD                                               | Đã ghi 2026-11-14. Chuỗi hiện tại: 5 ngày.                                                        | Lỗi: Ngày phải có dạng YYYY-MM-DD; Lỗi: Ngày mua phải sau ngày mua gần nhất (2026-11-14), ví dụ khi nhập trùng ngày này. Lịch sử không thay đổi khi có lỗi.   |
| 3. Báo cáo chuỗi và điểm thưởng | Danh sách ngày mua hiện tại (list số nguyên), không cần nhập thêm | Chuỗi dài nhất: 4 ngày \| Chuỗi hiện tại: 4 ngày \| Điểm thưởng: 19                         | Lịch sử rỗng trả (0, 0, 0); một ngày trả (1, 1, 1); 10 ngày liên tiếp trả (10, 10, 49). Lịch sử 100.000 ngày phải xử lý trong 1 giây, không thay đổi danh sách. |
| 4. Đo bản cũ và bản mới           | Các kích thước 200, 400, 800 (tuple số nguyên)                        | Bảng thời gian trung bình tính bằng ms và kết quả kiểm tra bản cũ với 3000 ngày            | Bản cũ với 3000 ngày: gặp RecursionError. Lỗi được xử lý để chương trình tiếp tục.                                                                                  |
| 5. Thoát                               | Lựa chọn 5 (chuỗi)                                                       | Cảm ơn quý khách. Hẹn gặp lại!                                                                   | Kết thúc vòng lặp menu.                                                                                                                                                           |
| Menu sai                                | Chuỗi khác 1, 2, 3, 4, 5                                                  | Không thực hiện chức năng                                                                          | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.                                                                                                                        |

Luồng chương trình:

1. Khởi tạo lịch sử bằng make_days(), gồm 9 ngày mua trong tháng 11/2026.
2. In menu và đọc lựa chọn của người dùng.
3. Nếu chọn 1, chuyển dữ liệu nhập thành số nguyên dương, lấy k ngày cuối danh sách, đảo thứ tự rồi chuyển từng ngày sang dạng YYYY-MM-DD để in.
4. Nếu chọn 2, kiểm tra định dạng và tính hợp lệ của ngày. Chuyển ngày thành số thứ tự bằng toordinal(). Nếu ngày mới lớn hơn ngày cuối hoặc lịch sử đang rỗng thì thêm vào cuối danh sách. Gọi report_fast để lấy chuỗi hiện tại.
5. Nếu chọn 3, gọi report_fast và in chuỗi dài nhất, chuỗi hiện tại và tổng điểm.
6. Nếu chọn 4, gọi benchmark với các kích thước 200, 400, 800 và slow_fails(3000) để kiểm tra lỗi đệ quy.
7. Nếu chọn 5, kết thúc chương trình. Nếu lựa chọn sai hoặc dữ liệu sai thì in thông báo và quay lại menu.

## 2. Phân tích report_slow

| Nội dung                             | Kết quả theo n                   | Lý do                                                                                                                                                                                  |
| ------------------------------------- | ---------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Độ sâu đệ quy                    | n + 1 khung hàm report_slow, O(n) | Mỗi lần gọi bỏ một ngày cuối cho đến khi danh sách rỗng.                                                                                                                     |
| Số phần tử bị chép khi cắt list | n(n - 1)/2                         | Các list mới lần lượt có n - 1, n - 2, ..., 1, 0 phần tử.                                                                                                                       |
| Big-O thời gian                      | O(n²)                             | Cắt list ở mỗi tầng có tổng chi phí bậc hai. Hàm _streak_end còn duyệt ngược để tính chuỗi cuối ở từng tầng, trường hợp xấu nhất cũng có chi phí bậc hai. |
| Big-O bộ nhớ                        | O(n²) bộ nhớ phụ               | Các list con vẫn được giữ trong các khung hàm đang chờ trả kết quả; riêng các khung đệ quy cần O(n).                                                                  |

Ví dụ với 4 ngày mua, các list con có độ dài 3, 2, 1, 0. Tổng số phần tử được sao chép là 6. Python sao chép các tham chiếu phần tử sang list mới, không sao chép sâu từng số nguyên.

Với 800 ngày, nếu chạy hết các tầng thì có 319.600 tham chiếu phần tử được sao chép. Với n ngày, tổng số phần tử được chép là (n - 1) + (n - 2) + ... + 1 = n(n - 1)/2.

Hàm report_slow gọi chính nó với days[:-1], sau khi lời gọi con trả về mới tính chuỗi hiện tại bằng _streak_end, cập nhật chuỗi dài nhất và cộng min(current, 7) vào tổng điểm. Vì vậy các khung hàm trước phải được giữ lại trong lúc xử lý các lời gọi sâu hơn.

Trên môi trường đo, sys.getrecursionlimit() trả về 1000. Với 3000 ngày, thuật toán cần 3001 khung report_slow nếu chạy đầy đủ, vượt giới hạn cho phép. Python phát sinh RecursionError trước khi đến điều kiện dừng. Khung của chương trình gọi hàm cũng chiếm một phần giới hạn này.

## 3. Thiết kế report_fast và số đo

Thay vì cắt list và gọi đệ quy, report_fast duyệt danh sách ngày mua đúng một lần từ đầu đến cuối. Sử dụng ba biến current, longest và points để lưu chuỗi hiện tại, chuỗi dài nhất và tổng điểm.

Mã giả:

```text
report_fast(days):
    nếu days rỗng:
        trả về (0, 0, 0)
    current = 0
    longest = 0
    points = 0
    với i từ 0 đến len(days) - 1:
        nếu i == 0:
            current = 1
        ngược lại nếu days[i] == days[i - 1] + 1:
            current = current + 1
        ngược lại:
            current = 1
        longest = max(longest, current)
        points = points + min(current, 7)
    trả về (longest, current, points)
```

Ví dụ với dữ liệu mẫu:

| Ngày mua tháng 11/2026 | Chuỗi hiện tại | Chuỗi dài nhất | Tổng điểm |
| ------------------------ | ----------------: | ----------------: | -----------: |
| 01                       |                 1 |                 1 |            1 |
| 02                       |                 2 |                 2 |            3 |
| 03                       |                 3 |                 3 |            6 |
| 05                       |                 1 |                 3 |            7 |
| 06                       |                 2 |                 3 |            9 |
| 10                       |                 1 |                 3 |           10 |
| 11                       |                 2 |                 3 |           12 |
| 12                       |                 3 |                 3 |           15 |
| 13                       |                 4 |                 4 |           19 |

Kết quả là (4, 4, 19). Nếu thêm ngày 14 thì kết quả là (5, 5, 24). Nếu tiếp tục thêm ngày 20 thì kết quả là (5, 1, 25).

Sau mỗi lượt duyệt, current là độ dài chuỗi kết thúc ở ngày vừa xét, longest là chuỗi dài nhất đã gặp và points là tổng điểm của tất cả ngày đã xét. Đây cũng là ba giá trị bản cũ tính cho cùng phần lịch sử, nên hai bản cho kết quả giống nhau.

Độ phức tạp thời gian của report_fast là O(n) vì chỉ duyệt n ngày một lần. Bộ nhớ phụ là O(1) vì chỉ sử dụng một số biến, không tạo list con và không sử dụng đệ quy. Không tính bộ nhớ của danh sách đầu vào.

Phiên bản Python, máy đo: CPython 3.13.5, Linux x86_64, môi trường chạy của ChatGPT. Số đo lấy trực tiếp từ hàm benchmark trong chuoi_ngay.py, trung bình 3 lần gọi mỗi hàm, không tính thời gian tạo dữ liệu.

| n   | Bản cũ (ms) | Bản mới (ms) |
| --- | ------------: | -------------: |
| 200 |         0.295 |          0.025 |
| 400 |         0.875 |          0.046 |
| 800 |         3.781 |          0.094 |

Ở 800 ngày, bản mới nhanh hơn khoảng 40 lần dựa trên số đo chưa làm tròn. Khi n tăng gấp đôi, thời gian bản mới tăng gần gấp đôi, trong khi bản cũ tăng nhanh hơn do chi phí cắt list. Số đo có thể thay đổi theo máy và tải hệ thống.

Bản cũ với 3000 ngày: gặp RecursionError.

Bản mới với 100.000 ngày: trả về (9, 1, 466663), thời gian trung bình khoảng 0,0132 giây, đáp ứng yêu cầu dưới 1 giây.

Kết luận: sử dụng report_fast cho chương trình chính vì có thời gian O(n), bộ nhớ phụ O(1), không thay đổi lịch sử và không phụ thuộc vào giới hạn đệ quy.

Kết quả kiểm tra code hiện tại: 6/8 mục đạt. Hai mục chưa đạt liên quan đến add_day và menu CLI. Hàm add_day chưa loại bỏ khoảng trắng khi được gọi trực tiếp; một số thông báo lỗi dùng dấu Unicode tổ hợp khác chuỗi mà bộ kiểm tra yêu cầu. Menu đang in thông báo số ngày không hợp lệ khác đề và chưa in lời chào khi thoát. Đây là các điểm cần chỉnh trong code để đạt 8/8; phần phân tích mô tả yêu cầu nghiệp vụ, không thay đổi các file Python.

## Nghiên cứu mở rộng

Đệ quy đuôi và CPython:

Đệ quy đuôi (tail recursion) là dạng đệ quy mà lời gọi chính hàm đó là thao tác cuối cùng trước khi trả về. Các kết quả trung gian được truyền qua tham số tích lũy, chẳng hạn chỉ số i và độ dài chuỗi current. Khi i bằng số ngày, hàm trả về current. Nếu ngày đang xét nối tiếp ngày trước thì tăng current, ngược lại đặt current bằng 1, sau đó gọi lại hàm với i + 1.

Nếu một ngôn ngữ tối ưu đệ quy đuôi, khung hàm hiện tại có thể được tái sử dụng thay vì tạo thêm khung mới. Tuy nhiên, CPython không thực hiện tối ưu đệ quy đuôi đối với các hàm Python. Một lý do là giữ thông tin traceback để dễ tìm lỗi. Ngoài ra, tên hàm có thể được gán lại trong lúc chạy, nên không thể luôn thay lời gọi có cùng tên bằng bước nhảy về đầu hàm mà vẫn giữ đúng hành vi. Python ưu tiên sử dụng vòng lặp cho dạng bài toán duyệt danh sách này (nguồn 1).

Vì sao không tăng giới hạn đệ quy:

sys.setrecursionlimit chỉ thay đổi giới hạn độ sâu đệ quy, không tối ưu thời gian hay bộ nhớ. Đặt giới hạn quá cao có thể làm chương trình tiêu thụ nhiều bộ nhớ và trong một số trường hợp gây tràn stack hoặc làm trình thông dịch bị sập. Tài liệu Python cũng cảnh báo giới hạn an toàn phụ thuộc nền tảng (nguồn 2). Với report_slow, tăng giới hạn còn không loại bỏ chi phí sao chép list O(n²). Vì vậy nên thay bằng vòng lặp.

Kết quả nghien_cuu.py:

Không tạo và không chạy file nghien_cuu.py theo phạm vi bài làm hiện tại. Về lý thuyết, bản đệ quy đuôi theo chỉ số cần 5001 khung hàm để xử lý đủ 5000 ngày, có thời gian O(n), bộ nhớ phụ O(n) và dự kiến gặp RecursionError với giới hạn 1000. Đây là dự đoán, không phải kết quả chạy file nghiên cứu.

Đối chiếu thực tế: report_fast(make_big_days(5000)) trả về (9, 5, 23325), tức chuỗi hiện tại là 5 ngày, không gặp RecursionError.

Nguồn đã đọc:

1. Python Documentation, sys.getrecursionlimit và sys.setrecursionlimit: https://docs.python.org/3.13/library/sys.html#sys.setrecursionlimit
2. ChatGPT (OpenAI): hỗ trợ giải thích đệ quy đuôi, phân tích độ phức tạp và đối chiếu với code bài tập
