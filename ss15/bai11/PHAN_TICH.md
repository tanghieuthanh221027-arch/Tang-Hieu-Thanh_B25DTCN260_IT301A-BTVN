
# Phân tích và thiết kế: thiết bị dùng chung

## 1. Input / Output

Mỗi lượt đăng nhập gồm một cặp (mã tài khoản, mã thiết bị). Cả hai mã đều được bỏ khoảng trắng hai đầu và chuyển thành chữ hoa trước khi so sánh.

| Hàm / phương thức   | Đầu vào (kiểu dữ liệu)                      | Trả về khi hợp lệ                                                                                                                                                                       | Trả về trong các bẫy                                                                                                                                      |
| ----------------------- | ------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `shared_devices`      | `logins: list[tuple[str, str]]`, `limit: int` | Dict ánh xạ mỗi thiết bị có ít nhất limit tài khoản khác nhau tới danh sách tài khoản. Cả thiết bị và tài khoản trong từng nhóm đều giữ thứ tự gặp lần đầu. | Cặp trùng sau chuẩn hóa chỉ tính một lần. Một tài khoản có thể thuộc nhiều thiết bị. Nhật ký rỗng hoặc không đủ ngưỡng trả `{}`. |
| `suspicious_accounts` | `logins: list[tuple[str, str]]`, `limit: int` | List mã tài khoản theo thứ tự duyệt từng nhóm trong kết quả của `shared_devices`.                                                                                              | Tài khoản thuộc nhiều nhóm chỉ được thêm lần đầu. Không có nhóm đạt ngưỡng trả `[]`.                                                   |
| `alert_lines`         | `logins: list[tuple[str, str]]`, `limit: int` | List chuỗi, mỗi dòng gồm mã thiết bị, số tài khoản khác nhau và danh sách mã tài khoản.                                                                                     | Không có thiết bị đạt ngưỡng trả `["Không có thiết bị đáng ngờ"]`.                                                                          |

Cả ba hàm đều báo `ValueError("Ngưỡng phải từ 2 trở lên")` khi limit < 2. Hai hàm sau gọi lại `shared_devices` nên dùng chung bước kiểm tra này.

## 2. Chạy tay shared_devices(logins, 3)

Bảng dùng A, B, C cho DEV-A1, DEV-B7, DEV-C3 và dùng 1 đến 6 cho KH001 đến KH006. Ví dụ, 1A là cặp (KH001, DEV-A1). Các cặp trong tập được ghi theo thứ tự thêm để dễ theo dõi. Mỗi dòng thể hiện toàn bộ trạng thái sau một lượt.

| Lượt                              | Cặp đã gặp                   | Tài khoản theo thiết bị                     |
| ----------------------------------- | -------------------------------- | ----------------------------------------------- |
| 1. `('KH001', 'dev-a1')`          | {1A}                             | A → [1]                                        |
| 2. `('KH002', 'DEV-B7')`          | {1A, 2B}                         | A → [1] · B → [2]                            |
| 3. `('KH003', 'DEV-A1')`          | {1A, 2B, 3A}                     | A → [1, 3] · B → [2]                         |
| 4. `('KH001', 'DEV-A1')` (trùng) | {1A, 2B, 3A}                     | A → [1, 3] · B → [2]                         |
| 5. `('KH004', 'DEV-A1 ')`         | {1A, 2B, 3A, 4A}                 | A → [1, 3, 4] · B → [2]                      |
| 6. `('KH005', 'DEV-C3')`          | {1A, 2B, 3A, 4A, 5C}             | A → [1, 3, 4] · B → [2] · C → [5]          |
| 7. `('KH002', 'DEV-C3')`          | {1A, 2B, 3A, 4A, 5C, 2C}         | A → [1, 3, 4] · B → [2] · C → [5, 2]       |
| 8. `('kh006', 'DEV-B7')`          | {1A, 2B, 3A, 4A, 5C, 2C, 6B}     | A → [1, 3, 4] · B → [2, 6] · C → [5, 2]    |
| 9. `('KH005', 'DEV-B7')`          | {1A, 2B, 3A, 4A, 5C, 2C, 6B, 5B} | A → [1, 3, 4] · B → [2, 6, 5] · C → [5, 2] |

Lượt 4 trùng lượt 1 nên không làm thay đổi dữ liệu. Sau lượt 9, DEV-A1 và DEV-B7 đều có 3 tài khoản. DEV-C3 có 2 tài khoản nên bị loại.

```python
{'DEV-A1': ['KH001', 'KH003', 'KH004'],
 'DEV-B7': ['KH002', 'KH006', 'KH005']}
```

## 3. Khóa tuple và kiểm tra đăng nhập lại

Dùng set `seen` lưu các cặp `(account, device)` đã chuẩn hóa. Nếu cặp chưa có trong set thì thêm cặp vào set và thêm tài khoản vào cuối danh sách của thiết bị trong `accounts_of`. Chẳng hạn, KH002 đăng nhập trên DEV-B7 rồi trên DEV-C3 nên được tính một lần cho mỗi thiết bị.

Tuple chứa hai chuỗi có thể băm được nên dùng làm phần tử của set. List có thể thay đổi nội dung và không có giá trị băm trong Python. Để giữ thứ tự, kết quả được lấy từ dict và các list bên trong, không duyệt set để xuất dữ liệu.

## 4. So sánh list và set các cặp

Với m tài khoản khác nhau trên một thiết bị, giả sử độ dài mã có giới hạn.

| Cách kiểm tra                    | Một lần tra cứu            | Thêm lần lượt m tài khoản khác nhau           |
| ---------------------------------- | ----------------------------- | ---------------------------------------------------- |
| `account in accounts_of[device]` | O(m) nếu phải dò hết list | O(m²) vì phải so sánh 0 + 1 + … + (m − 1) lần |
| `(account, device) in seen`      | Trung bình O(1)              | Trung bình O(m)                                     |

Set cần thêm bộ nhớ để lưu các cặp đã gặp nhưng giúp giảm thời gian kiểm tra trùng khi số tài khoản lớn.

## 5. Vị trí kiểm tra limit

Kiểm tra ngay đầu hàm để báo lỗi kể cả khi nhật ký rỗng và tránh xử lý dữ liệu khi ngưỡng sai. Nếu đặt trong vòng lặp thì `shared_devices([], 1)` sẽ bỏ qua bước kiểm tra.

## 6. Bộ dữ liệu thử

L là nhật ký 9 lượt ở mục 2. S, T, C lần lượt là `shared_devices`, `suspicious_accounts` và `alert_lines`.

| Đầu vào                                                  | Kết quả mong đợi                                                         | Kết quả chạy thật                                                                     |
| ----------------------------------------------------------- | ---------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------- |
| S([("KH1","D"), ("KH1","D"), ("KH1","d "), ("KH2","D")], 3) | `{}` vì chỉ có 2 tài khoản                                            | `{}`                                                                                    |
| S([(" kh1 ","dev-a "), ("KH2"," DEV-A")], 2)                | `{'DEV-A': ['KH1', 'KH2']}`                                                | `{'DEV-A': ['KH1', 'KH2']}`                                                             |
| T(L, 2)                                                     | KH001, KH003, KH004, KH002, KH006, KH005, mỗi mã một lần                 | `['KH001', 'KH003', 'KH004', 'KH002', 'KH006', 'KH005']`                                |
| S(L, 3)                                                     | DEV-A1 và DEV-B7, mỗi thiết bị 3 tài khoản                             | `{'DEV-A1': ['KH001', 'KH003', 'KH004'], 'DEV-B7': ['KH002', 'KH006', 'KH005']}`        |
| S([], 1)                                                    | Báo lỗi ngưỡng ngay cả khi không có dữ liệu                         | `ValueError: Ngưỡng phải từ 2 trở lên`                                            |
| S([], 2), T([], 2), C([], 2)                                | Dict rỗng, list rỗng và một dòng thông báo                            | `{}`, `[]`, `['Không có thiết bị đáng ngờ']`                                 |
| C(L, 3), dòng đầu                                        | Thiết bị DEV-A1: 3 tài khoản (KH001, KH003, KH004)                       | Thiết bị DEV-A1: 3 tài khoản (KH001, KH003, KH004)                                    |
| S với 400.000 lượt, 50.000 thiết bị, limit = 4         | 50.000 thiết bị, mỗi thiết bị 4 tài khoản, hoàn thành trong 3 giây | 50.000 thiết bị trong 0,368 giây. DEV00007 có KH000007, KH050007, KH100007, KH150007. |

Dữ liệu lớn gồm 200.000 tài khoản có chỉ số i từ 0 đến 199.999, phân vào thiết bị theo i % 50.000. Lặp lại toàn bộ danh sách một lần để tạo lượt trùng. Thời gian chỉ tính lần gọi hàm, không tính tạo dữ liệu. Bản đã sửa vị trí khởi tạo `result` đạt 6/6 kiểm thử trên Python 3.12.16, Linux x86_64, AMD EPYC 9V74.

## 7. Độ phức tạp

Gọi n là số lượt đăng nhập, p là số cặp khác nhau sau chuẩn hóa (p ≤ n). Xét chi phí trung bình của bảng băm, mã có độ dài giới hạn và bộ nhớ phụ không gồm đầu ra.

| Hàm                    | Thời gian                                               | Bộ nhớ phụ                                            |
| ----------------------- | -------------------------------------------------------- | -------------------------------------------------------- |
| `shared_devices`      | O(n) vì duyệt n lượt rồi lọc tối đa n thiết bị | O(p) để lưu tập cặp và các nhóm tài khoản      |
| `suspicious_accounts` | O(n) vì gọi hàm nhóm rồi duyệt tối đa p cặp     | O(p) cho dữ liệu nhóm và tập tài khoản đã thêm |
| `alert_lines`         | O(n) vì tổng số mã cần ghép không vượt quá p   | O(p) cho dữ liệu nhóm và chuỗi tạm khi ghép       |

Trong trường hợp mọi cặp đều khác nhau, p = n nên bộ nhớ phụ của cả ba hàm là O(n).
