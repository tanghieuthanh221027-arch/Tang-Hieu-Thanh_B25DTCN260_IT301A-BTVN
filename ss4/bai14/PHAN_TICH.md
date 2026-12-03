# Phân tích và thiết kế: mã xác thực theo bộ đếm

## 1. Input / Output

| Hàm                                 | Đầu vào (kiểu dữ liệu)                 | Trả về khi hợp lệ                  | Trả về trong các bẫy                                                                                             |
| ------------------------------------ | -------------------------------------------- | -------------------------------------- | -------------------------------------------------------------------------------------------------------------------- |
| `otp_value_v1(seed, counter, mod)` | seed : int<br />counter : int<br />mod : int | int trong 0 -> mod -1                  | counter = 0→ 1 ,  mod = 1→ 0 , seed > mod vẫn đúng , counter lớn: đúng nhưng chậm                         |
| `otp_value_v2(seed, counter, mod)` | như v1                                      | như v1                                | giống v1 , counter lớn : đúng và nhanh , không báo RecursionError                                      |
| `otp_message(seed, counter, mod)`  | seed : int<br />counter: int<br />mod : int  | "Mã xác thực lần 3 : 000343" | mod ngoài 1 -> 1000000 -> "Cấu hình không hợp lệ"; counter < 0 -> "Bộ đếm không hợp lệ" , |

## 2. Giải pháp 1

Ý tưởng: bắt đầu result = 1 % mod , lặp counter lần và tính result = result * base % mod

Minh họa trên ví dụ ở mục 1:1 -> 7 -> 49 -> 343 , mã 000343

Mã giả:

base = seed mod mod; result = 1 mod mod
lặp counter lần: result = (result * base) mod mod
trả về result

Ba câu hỏi kiểm tra (nếu là đệ quy); độ sâu call stack lớn nhất:không áp dụng (vòng lặp). Call stack lớn nhất: 1 khung.

## 3. Giải pháp 2

Ý tưởng: a^n = (a^(n//2))^2, nếu n lẻ thì nhân thêm a. Số mũ giảm một nửa mỗi lần nên chỉ cần khoảng log₂(n) lời gọi.

Minh họa trên ví dụ ở mục 1: counter 3 → 1 → 0; trả về 1 → 7 (1×1×7) → 343 (7×7×7), mã 000343

Mã giả:

v2(seed, counter, mod):
    nếu counter == 0: trả về 1 mod mod
    half = v2(seed, counter // 2, mod)
    result = (half * half) mod mod
    nếu counter lẻ: result = (result * (seed mod mod)) mod mod
    trả về result

Ba câu hỏi kiểm tra (nếu là đệ quy); độ sâu call stack lớn nhất:

1. Dừng khi nào: counter == 0, trả về 1% mod.
2. Bài toán nhỏ hơn: cùng seed,  mod, số mũ counter //2.
3. Tin kết quả con: half đúng thì half^2 đúng với số mũ chẵn; lẻ thì nhân thêm seed

## 4. Đo thời gian và số lời gọi

| Kích thước | Giải pháp 1 (giây) | Giải pháp 2 (giây) | Số lời gọi GP1 | Số lời gọi GP2 |
| ------------- | --------------------- | --------------------- | ----------------- | ----------------- |
| 100           | 7,0e-6                | 1,8e-6                | 1                 | 8                 |
| 200           | 9,3e-6                | 1,3e-6                | 1                 | 9                 |
| 400           | 2,5e-5                | 1,6e-6                | 1                 | 10                |
| 800           | 4,6e-5                | 1,5e-6                | 1                 | 11                |
| 10^6          | 0,059                 | 3,4e-6                | 1                 | 21                |
| 10^9          | 58                    | 5,3e-6                | 1                 | 31                |

 Phiên bản Python và máy đo: Python 3.15.2 , 

## 5. So sánh

| Tiêu chí                                | Giải pháp 1                | Giải pháp 2                                                                             |
| ----------------------------------------- | ---------------------------- | ----------------------------------------------------------------------------------------- |
| Thời gian (Big-O)                        | O(n)                         | O(logn)                                                                                   |
| Bộ nhớ phụ, kể cả call stack (Big-O) | O(1)                         | O(logn)                                                                                   |
| Kết quả đo                             | 10^9 ước tính 58 giây | 10^9 ước tính 5,3e-6s                                                               |
| Dễ đọc, dễ bảo trì                  | Dễ đọc                 | Ngắn , cần hiểu về đệ quy và dễ sai ở trường hợp cơ sở |
| Phù hợp với bối cảnh                 | không                       | có                                                                                      |

Giải pháp được chọn và lý do: giải pháp 2 vì giải pháp này đạt giới hạn 2s với counter = 10^9 và call stack chỉ khoảng 31 khung nên không bị báo RecursionError

## 6. Chạy tay

| Lời gọi / vòng | Giải pháp 1                                | Giải pháp 2 |
| ----------------- | -------------------------------------------- | ------------- |
| 1                 | 3                                            | 323           |
| 2                 | 9                                            | 729           |
| 3                 | 27                                           | 27            |
| 4                 | 81                                           | 3             |
| 5                 | 243                                          | 1             |
| 6 - 13            | 729 , 187 , 561 , 683 , 49 , 147 , 441 , 323 |               |

Tổng số phép nhân: giải pháp 1 là 13, giải pháp 2 là 7
