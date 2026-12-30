# Phân tích và thiết kế: ghép hai phòng vừa đúng ngân sách cho đoàn

## 1. Input / Output

Mỗi phòng là tuple (mã phòng, giá) kiểu (str, int). Giá và ngân sách tính theo nghìn đồng mỗi đêm. Hai phòng phải nằm ở hai vị trí khác nhau.

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| sort_rooms | rooms là list các tuple | List mới tăng dần theo giá, cùng giá thì theo mã | List rỗng trả []. Thứ tự list gốc giữ nguyên. |
| find_pair | sorted_rooms là list đã xếp, budget là int | ((lo, hi), steps), trong đó lo và hi là chỉ số trên list đã xếp | Không tìm thấy trả (None, steps). Dưới hai phòng trả (None, 0). |
| pair_rooms | rooms là list, budget là int | Chuỗi ghi ngân sách, hai mã phòng, giá và số bước | Ví dụ “Ngân sách 1040: không ghép được, 6 bước”. Hai phòng cùng giá vẫn ghép được. |
| pair_many | rooms là list, budgets là list số nguyên | List các dòng kết quả theo thứ tự ngân sách | Không có ngân sách trả []. Ngân sách không ghép được vẫn có một dòng riêng. |

## 2. Giải thuật find_pair và lưu đồ

1. Đặt lo = 0, hi = len(sorted_rooms) − 1 và steps = 0.
2. Nếu lo ≥ hi thì không còn hai phòng khác nhau. Trả (None, steps).
3. Tính tổng hai giá ở lo và hi, tăng steps một lần kể cả khi tìm thấy.
4. Nếu tổng bằng ngân sách, trả ((lo, hi), steps).
5. Nếu tổng nhỏ hơn ngân sách, tăng lo. Nếu lớn hơn, giảm hi. Quay lại bước 2.

```mermaid
flowchart TD
    A["lo = 0, hi = n - 1, steps = 0"] --> B{"lo < hi?"}
    B -->|Không| C["Trả (None, steps)"]
    B -->|Có| D["Cộng hai giá và tăng steps"]
    D --> E{"Tổng bằng ngân sách?"}
    E -->|Có| F["Trả ((lo, hi), steps)"]
    E -->|Không| G{"Tổng nhỏ hơn ngân sách?"}
    G -->|Có| H["Tăng lo lên 1"]
    G -->|Không| I["Giảm hi đi 1"]
    H --> B
    I --> B
```

## 3. Chạy tay ngân sách 1310

| Chỉ số | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| Mã | P102 | P305 | P204 | P101 | P407 | P306 | P203 |
| Giá | 450 | 520 | 610 | 700 | 780 | 890 | 950 |

| Bước | lo | hi | Tổng | So với ngân sách | Dịch |
|---|---|---|---|---|---|
| 1 | 0 | 6 | 450 + 950 = 1400 | Lớn hơn | hi về 5 |
| 2 | 0 | 5 | 450 + 890 = 1340 | Lớn hơn | hi về 4 |
| 3 | 0 | 4 | 450 + 780 = 1230 | Nhỏ hơn | lo lên 1 |
| 4 | 1 | 4 | 520 + 780 = 1300 | Nhỏ hơn | lo lên 2 |
| 5 | 2 | 4 | 610 + 780 = 1390 | Lớn hơn | hi về 3 |
| 6 | 2 | 3 | 610 + 700 = 1310 | Bằng | Dừng |

find_pair trả ((2, 3), 6). Dòng hiển thị là “Ngân sách 1310: P204 (610) + P101 (700), 6 bước”.

## 4. Vì sao bỏ được một đầu; ví dụ chưa xếp cho kết quả sai

Điều kiện cần là trong đoạn còn xét, phòng lo rẻ nhất và phòng hi đắt nhất. Ta biết được điều này vì danh sách đã xếp tăng dần theo giá.

- Nếu ngay cả phòng rẻ nhất ghép với hi cũng vượt ngân sách, mọi phòng khác ghép với hi đều vượt. Có thể loại hi.
- Nếu ngay cả phòng đắt nhất ghép với lo vẫn thiếu tiền, mọi phòng khác ghép với lo đều thiếu. Có thể loại lo.

Ví dụ danh sách chưa xếp gồm A giá 700, B giá 450 và C giá 610. Ngân sách là 1060. Lần đầu A + C = 1310 nên thuật toán loại C. Lần sau A + B = 1150, hai con trỏ gặp nhau. Thuật toán bỏ sót B + C = 1060 vì đã coi A là phòng rẻ nhất. Sau khi xếp thành B, C, A, thuật toán loại A rồi tìm đúng B và C.

## 5. Bộ dữ liệu thử

Dùng bảy phòng mẫu ở mục 3 cho các dòng ghi “mẫu”. Bảng ghi gọn mã phòng và số bước. Kết quả chạy trên bản dựng lại từ các hàm đã trao đổi và sửa, Python 3.12.16 trên Linux.

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| Mẫu theo thứ tự tầng, 1310 | P204 + P101, 6 bước | P204 + P101, 6 bước |
| Kiểm tra đầu và cuối list gốc sau khi ghép | P101 và P407 | P101 và P407 |
| List rỗng, 1400 | Không ghép được, 0 bước | Không ghép được, 0 bước |
| Một phòng P501 giá 700, 1400 | Không ghép được, 0 bước | Không ghép được, 0 bước |
| P502 rồi P501 cùng giá 700, 1400 | P501 + P502, 1 bước | P501 + P502, 1 bước |
| Mẫu, 1040 | Không ghép được, 6 bước | Không ghép được, 6 bước |
| Mẫu, 1400 | P102 + P203, 1 bước | P102 + P203, 1 bước |
| Gọi find_pair trực tiếp với A, B, C chưa xếp ở mục 4 | Cặp đúng là B + C | (None, 2) do đầu vào chưa xếp. Qua pair_rooms tìm đúng sau 2 bước. |
| 5 ngân sách, đếm số lần gọi sort_rooms | Đúng 1 lần | 1 lần |
| 20.000 phòng và 100 ngân sách theo test, hạt giống 21 | 100 dòng trong 2 giây, 99 lượt đầu không ghép được, lượt cuối có cặp | Khoảng 0,87 giây. Mỗi lượt đầu cần 19.999 bước, lượt cuối tìm được sau 6.605 bước. |

Cả 6 kiểm thử đều đạt, bao gồm đối chiếu với vét cạn trên 300 bộ ngẫu nhiên.

## 6. Độ phức tạp

Gọi n là số phòng, q là số ngân sách. Với n ≥ 2, mỗi lần chưa tìm thấy đều loại một phòng nên có tối đa n − 1 lần cộng. Khi có dưới hai phòng, số lần cộng bằng 0.

| Hàm hoặc cách làm | Thời gian xấu nhất | Bộ nhớ tính cả kết quả |
|---|---|---|
| sort_rooms | O(n log n) | O(n) |
| find_pair | O(n) | O(1) |
| pair_rooms | O(n log n) | O(n) |
| pair_many xếp một lần | O(n log n + qn) | O(n + q) |
| Xếp lại cho mỗi ngân sách | O(qn log n) | O(n + q) |
| Vét cạn từng cặp cho mỗi ngân sách | O(qn²) | O(q) nếu chỉ lưu kết quả |

Với 20.000 phòng, vét cạn có thể xét 199.990.000 cặp cho một ngân sách. Hai con trỏ chỉ cần tối đa 19.999 lần cộng sau khi xếp. Đặt sort_rooms bên ngoài vòng lặp giúp dùng lại cùng danh sách cho cả 100 ngân sách.
