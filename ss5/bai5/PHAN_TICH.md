# Phân tích và thiết kế: lịch sử ví ZaloPay

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
| --- | --- | --- | --- |
| 1. Xem số dư và khoản chi lớn nhất | Lựa chọn 1 (chuỗi), lịch sử giao dịch (list) | Số dư: 411.000đ (tính bằng đệ quy, 6 giao dịch); Khoản chi lớn nhất: ZP003 120.000đ | Không có khoản chi thì in Không có khoản chi. Nếu các khoản chi bằng nhau thì lấy khoản đứng trước. Trên 500 giao dịch thì dùng vòng lặp và không in khoản chi lớn nhất. Lịch sử rỗng có số dư 0đ. |
| 2. Nạp hoặc chi | Loại giao dịch (chuỗi), số tiền (chuỗi chuyển thành số nguyên) | Ví dụ chi 150000: Đã ghi ZP007. Số dư: 261.000đ | Lỗi: Loại phải là NAP hoặc CHI; Lỗi: Số tiền phải là số nguyên dương; Lỗi: Số dư không đủ: còn 261.000đ. Chi đúng bằng số dư vẫn được phép. |
| 3. Nạp lịch sử dài | Lựa chọn 3 (chuỗi), không cần nhập thêm dữ liệu | Đã nạp lịch sử 20006 giao dịch. | Lịch sử dài sử dụng vòng lặp để tính số dư, tránh RecursionError. |
| 4. Đo đệ quy và vòng lặp | Lựa chọn 4 (chuỗi), n = 200, 400, 800 (số nguyên) | Bảng n, thời gian đệ quy và vòng lặp (ms); Đệ quy với 5000 giao dịch: gặp RecursionError | Bắt RecursionError khi thử 5000 giao dịch, chương trình vẫn tiếp tục chạy. |
| 5. Thoát | Lựa chọn 5 (chuỗi) | Đã đăng xuất ví. Tạm biệt! | Không có. |
| Menu sai | Chuỗi rỗng, chữ hoặc giá trị ngoài 1-5 | Không thực hiện chức năng | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

## 2. Luồng chương trình

1. Khởi tạo danh sách giao dịch bằng make_txs().
2. Hiển thị menu và nhập lựa chọn từ người dùng.
3. Nếu chọn 1, gọi balance để lấy số dư và cách tính. Nếu lịch sử không quá 500 giao dịch thì gọi thêm largest_spend.
4. Nếu chọn 2, nhập loại và số tiền. Chuẩn hóa loại bằng strip và upper, kiểm tra loại NAP hoặc CHI, chuyển số tiền thành số nguyên dương. Nếu chi vượt số dư thì báo lỗi. Nếu hợp lệ thì tạo mã theo số thứ tự, thêm giao dịch và in số dư mới. Khi dữ liệu sai, lịch sử giữ nguyên.
5. Nếu chọn 3, nạp lại 6 giao dịch mẫu và nối thêm 20000 giao dịch giả lập theo kịch bản của kiem_tra.py.
6. Nếu chọn 4, dùng benchmark để đo hai cách tính với 200, 400, 800 giao dịch. Gọi recursion_fails(5000) để kiểm tra lỗi đệ quy.
7. Nếu chọn 5, in lời chào và kết thúc chương trình. Nếu lựa chọn sai thì thông báo và quay lại menu.
8. Khi gặp ValueError hoặc RecursionError, in Lỗi: kèm thông báo rồi tiếp tục vòng lặp menu.

Mã giả các hàm chính:

```
net_rec(txs, i):
    nếu i >= độ dài txs: trả về 0
    lấy loại và số tiền của giao dịch tại i
    nếu loại là CHI: đổi số tiền thành số âm
    trả về số tiền + net_rec(txs, i + 1)

net_loop(txs):
    total = 0
    duyệt từng giao dịch:
        nếu NAP: cộng số tiền vào total
        nếu CHI: trừ số tiền khỏi total
    trả về total

balance(txs):
    nếu độ dài txs <= 500:
        trả về (net_rec(txs), "đệ quy")
    trả về (net_loop(txs), "vòng lặp")

largest_spend(txs, i):
    nếu i >= độ dài txs: trả về None
    current = txs[i]
    best = largest_spend(txs, i + 1)
    nếu current là CHI và (best là None hoặc current có số tiền >= best):
        trả về current
    trả về best
```

Hai hàm đệ quy dùng chỉ số i, không cắt list và không dùng vòng lặp. Hàm net_loop không gọi đệ quy. Với 100000 giao dịch, balance chọn vòng lặp, chỉ duyệt danh sách một lần.

Lưu ý: đề mô tả thêm 20000 giao dịch, nhưng bộ kiểm tra yêu cầu 20006 giao dịch dù trước đó đã ghi thêm một giao dịch. Code hiện tại nạp lại dữ liệu mẫu để khớp bộ kiểm tra; giao dịch vừa ghi sẽ không được giữ lại ở chức năng 3. Nếu nối vào lịch sử hiện tại thì kết quả trong kịch bản kiểm tra sẽ là 20007.

## 3. Call stack của net_rec

Hình call stack với 3 giao dịch:

Lấy ba giao dịch đầu tiên: ZP001 NAP 500000, ZP002 CHI 45000, ZP003 CHI 120000.

```
Đỉnh stack
+---------------------------------------+
| net_rec(txs, 3): return 0             |
+---------------------------------------+
| net_rec(txs, 2): -120000 + kết quả    |
+---------------------------------------+
| net_rec(txs, 1): -45000 + kết quả     |
+---------------------------------------+
| net_rec(txs, 0): 500000 + kết quả     |
+---------------------------------------+
Đáy stack
```

Khi gặp điều kiện dừng, các lời gọi lần lượt trả kết quả:

```
net_rec(txs, 3) = 0
net_rec(txs, 2) = -120000 + 0 = -120000
net_rec(txs, 1) = -45000 - 120000 = -165000
net_rec(txs, 0) = 500000 - 165000 = 335000
```

Số dư của ba giao dịch là 335.000đ.

Số khung cùng lúc với n giao dịch, bộ nhớ phụ:

Với n giao dịch và i bắt đầu từ 0, có tối đa n + 1 khung của net_rec cùng lúc, bao gồm khung điều kiện dừng. Mỗi khung giữ các biến cục bộ và thông tin để tiếp tục tính khi lời gọi con trả về. Danh sách txs được truyền bằng tham chiếu, không tạo bản sao ở mỗi lần gọi. Bộ nhớ phụ là O(n), thời gian là O(n).

sys.getrecursionlimit() trên máy của bạn:

Giá trị đo trong môi trường chạy bài là 1000. Với 5000 giao dịch, thuật toán cần 5001 khung net_rec nếu chạy đến điều kiện dừng. Số này vượt giới hạn 1000 (còn có các khung gọi hàm bên ngoài), nên Python phát sinh RecursionError trước khi xử lý hết danh sách. Hàm recursion_fails bắt lỗi và trả True. Có thể kiểm tra trên máy cá nhân bằng lệnh python -c "import sys; print(sys.getrecursionlimit())".

## 4. Đệ quy và vòng lặp

Phiên bản Python, máy đo: Python 3.13.5, môi trường Linux x86_64 của ChatGPT. Dùng timeit, mỗi thuật toán chạy 20 lần trên cùng một bộ dữ liệu cho từng n, lấy thời gian trung bình và đổi sang ms. Không tính thời gian tạo dữ liệu.

| n | Đệ quy (ms) | Vòng lặp (ms) |
| --- | --- | --- |
| 200 | 0.056337 | 0.007312 |
| 400 | 0.085417 | 0.017840 |
| 800 | 0.212641 | 0.031737 |

Vòng lặp nhanh hơn trong cả ba lần đo vì không phải tạo và quản lý khung gọi hàm cho từng giao dịch. Hai cách đều duyệt n giao dịch nên cùng có độ phức tạp thời gian O(n).

| Tiêu chí | Đệ quy | Vòng lặp |
| --- | --- | --- |
| Thời gian | O(n), chi phí gọi hàm cao hơn | O(n), nhanh hơn trong bảng đo |
| Bộ nhớ phụ | O(n), lưu các khung đệ quy | O(1), chỉ lưu biến tổng và các biến duyệt |
| An toàn với lịch sử dài | Có thể gặp RecursionError khi vượt giới hạn | Không phụ thuộc vào độ sâu đệ quy, phù hợp với 100000 giao dịch |

Vì sao không tăng giới hạn đệ quy:

Tăng giới hạn chỉ làm cho chương trình có thể gọi đệ quy sâu hơn, không làm giảm độ phức tạp thời gian hoặc bộ nhớ. Khi lịch sử tiếp tục tăng, chương trình vẫn có thể gặp RecursionError hoặc tiêu tốn nhiều bộ nhớ; đặt giới hạn quá cao còn có thể gây lỗi nghiêm trọng tùy môi trường Python. Vì vậy, giữ đệ quy cho lịch sử không quá 500 giao dịch và chuyển sang vòng lặp khi vượt ngưỡng là lựa chọn phù hợp hơn.

Số đo trên là kết quả thực tế của môi trường chạy bài, chưa phải máy cá nhân. Khi nộp bài, có thể chạy chức năng 4 và cập nhật lại bảng số liệu cùng phiên bản Python và giới hạn đệ quy của máy mình.
