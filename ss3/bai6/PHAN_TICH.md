# Phân tích và thiết kế: sổ quỹ Circle K

## 1. Input / Output

| Chức năng            | Dữ liệu nhập (kiểu)                  | Kết quả in ra khi hợp lệ                        | Thông báo trong các bẫy                                                                          |
| ---------------------- | ---------------------------------------- | --------------------------------------------------- | ---------------------------------------------------------------------------------------------------- |
| 1 (2 cách xem)        | int                                      | ![1796196441336](image/PHAN_TICH/1796196441336.png) | k không phải số nguyên dương "lỗi : số giao dịch phải là số nguyên dương" |
| 2                      | Loại GD : str<br />Số tiền : int | ![1796196513030](image/PHAN_TICH/1796196513030.png) | chi vượt quỹ : "lỗi không đủ tiền trong quỹ"                                       |
| 3 (2 báo cáo)        | int                                      | ![1796196539464](image/PHAN_TICH/1796196539464.png) | "chưa có khoản chi nào"                                                                       |
| 4                      |                                          | ![1796196560132](image/PHAN_TICH/1796196560132.png) | không có bẫy dữ liệu                                                                     |
| Menu chính, menu phụ | str                                      | hiển thi menu sau mỗi thao tác              | "lựa chọn không hợp lệ"                                                                  |

## 2. Luồng chương trình



sổ = make_book()
lặp:
    in menu chính, nhập lựa chọn
    nếu không phải số 1..5 -> báo lỗi menu chính, lặp lại

    1: chọn cách xem
         cách 1: so_du = OPENING
                 mỗi giao dịch: THU thì cộng, CHI thì trừ -> in dòng kèm số dư
         cách 2: nhập k; k không phải số nguyên dương -> báo lỗi
                 ngược lại in k giao dịch cuối, mới nhất trước
    2: nhập loại, số tiền -> gọi add_tx
         dữ liệu sai hoặc chi vượt quỹ -> in lỗi, sổ không đổi
         hợp lệ -> sinh mã mới, thêm vào sổ, in "Đã ghi <mã>. Số dư: ..."
    3: chọn cách xem
         cách 1: cộng tổng thu, tổng chi -> số dư = OPENING + thu - chi
         cách 2: lọc khoản CHI; rỗng -> "Chưa có khoản chi nào"
                 ngược lại sắp xếp bản sao giảm dần theo tiền, lấy 3 đầu
    4: với n = 20000, 40000, 80000: đo timeit + getsizeof -> in bảng
    5: in "Chốt ca với số dư ...", thoát

## 3. Hai cách tính số dư từng dòng

| Cách                               | Số phép cộng với n giao dịch | Big-O  | Ước tính với 40.000     |
| ----------------------------------- | --------------------------------- | ------ | --------------------------- |
| Cộng lại từ đầu cho mỗi dòng | n(n+1)/2                          | O(n^2) | 800 triệu phép cộng |
| Một lượt duyệt                  | n                                 | O(n)   | 40000 phép cộng        |

## 4. Số đo trên máy của bạn

Phiên bản Python, máy đo:

| n      | Tính số dư (ms) | getsizeof list sổ (byte) |
| ------ | ------------------ | ------------------------- |
| 20.000 | 0.36               | 173016                    |
| 40.000 | 0.82(x2.3)         | 351064                    |
| 80.000 | 2.18(x2.6)         | 711960                    |

Nhận xét:

* **Thời gian:** n gấp đôi thì thời gian tăng khoảng 2.3–2.6 lần, gần với 2, đúng với O(n) (nếu O(n²) sẽ khoảng 4 lần). Hệ số hơi lớn hơn 2 do phép đo quá ngắn nên dễ nhiễu.
* **getsizeof:** tăng khoảng 2.03 lần khi n gấp đôi, vì list chỉ lưu con trỏ (khoảng 8 byte mỗi phần tử).
* **Có tính các list con không?** Không. `getsizeof` chỉ tính list ngoài cùng, không tính các list con `[mã, loại, số tiền]`, chuỗi và số bên trong, nên bộ nhớ thật còn lớn hơn nhiều.
