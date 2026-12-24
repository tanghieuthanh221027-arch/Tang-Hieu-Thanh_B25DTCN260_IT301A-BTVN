
# Phân tích và thiết kế: bộ sắp xếp kết quả tìm chuyến

## 1. Input / Output

| Hàm              | Đầu vào (kiểu dữ liệu)                                              | Trả về khi hợp lệ                                                                                    | Trả về trong các bẫy                                                                                                                                                                                   |
| ----------------- | ------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `merge_sort_by` | items là list, key là hàm nhận một phần tử và trả khóa so sánh | List mới xếp tăng theo khóa, giữ nguyên thứ tự giữa các phần tử bằng khóa                  | Với 0 hoặc 1 phần tử, trả bản sao. Không thay đổi items                                                                                                                                           |
| `sort_trips`    | trips là list các tuple (str, str, int, float), criterion là str       | List mới theo giá tăng, giờ sớm hoặc điểm giảm                                                  | Bỏ khoảng trắng hai đầu và chuyển tiêu chí sang chữ thường. Nếu sai, trả chuỗi “Tiêu chí không hợp lệ: rẻ” với đầu vào “ Rẻ ”. Tiêu chí đúng và list rỗng thì trả [] |
| `summary`       | trips là list chuyến, criterion là str                                 | Chuỗi gồm tiêu chí đã chuẩn hóa và các mã cách nhau bằng dấu phẩy và một khoảng trắng | Trả nguyên thông báo khi sai tiêu chí. Với tiêu chí hợp lệ và list rỗng, trả “Không có chuyến”. Một chuyến thì chỉ in một mã                                                      |

## 2. Giải thuật merge_sort_by và lưu đồ

B1: Nếu có tối đa là 1 phần từ thì -> return bản copy của items

B2: Tính mid = len(items) // 2 , left gồm các phần tử từ đầu -> trước mid và nửa phải là từ mid -> hết

B3: Gọi đệ quy sắp xếp 2 nửa

B4: Làm hàm merge : tạo result = [] và i = j = 0

B5: Khi cả 2 nửa đều còn phần tử -> so sánh 2 khóa -> lấy phần tử có khóa nhỏ hơn -> bằng nhau thì lấy bên trái -> thêm phần tử vào result rồi tăng chỉ số bên vừa lấy

B6:  gọi lại hàm merge để gộp và sắp xếp và trả về kết quả 

## 3. Chiều giảm mà vẫn ổn định

| Bước                        | Thứ tự mã chuyến                     |
| ----------------------------- | ---------------------------------------- |
| Mở bán                      | FT105, FT101, FT108, FT103, FT102, FT110 |
| Xếp tăng theo điểm thật  | FT105, FT103, FT110, FT101, FT102, FT108 |
| Đảo ngược kết quả trên | FT108, FT102, FT101, FT110, FT103, FT105 |
| Xếp tăng theo khóa âm     | FT108, FT101, FT102, FT105, FT103, FT110 |

## 4. Cây chia và các lần trộn (giá tăng)

| Lần | Nửa trái          | Nửa phải          | Kết quả trộn                          |
| ---- | ------------------- | ------------------- | ---------------------------------------- |
| 1    | FT101               | FT108               | FT101, FT108                             |
| 2    | FT105               | FT101, FT108        | FT101, FT105, FT108                      |
| 3    | FT102               | FT110               | FT110, FT102                             |
| 4    | FT103               | FT110, FT102        | FT103, FT110, FT102                      |
| 5    | FT101, FT105, FT108 | FT103, FT110, FT102 | FT101, FT103, FT110, FT105, FT108, FT102 |

## 5. Bộ dữ liệu thử

| Đầu vào                                                       | Kết quả mong đợi                                       | Kết quả chạy thật                                                                 |
| ---------------------------------------------------------------- | ---------------------------------------------------------- | ------------------------------------------------------------------------------------- |
| summary(T, "giá tăng")                                         | FT101 trước FT103, FT105 trước FT108                   | giá tăng: FT101, FT103, FT110, FT105, FT108, FT102                                  |
| summary(T, "  Giờ Sớm ")                                       | Chuẩn hóa thành giờ sớm, xếp từ 05:30 đến 13:00   | giờ sớm: FT101, FT108, FT102, FT103, FT110, FT105                                   |
| summary(T, "đánh giá cao")                                    | FT108 đầu tiên, nhóm 4,6 giữ thứ tự mở bán        | đánh giá cao: FT108, FT101, FT102, FT105, FT103, FT110                             |
| sort_trips(T, " Rẻ ")                                           | Tiêu chí không hợp lệ: rẻ                            | Tiêu chí không hợp lệ: rẻ                                                       |
| summary([], "giá tăng")                                        | Không có chuyến                                         | Không có chuyến                                                                    |
| sort_trips với riêng FT105 theo giá                           | List mới chứa duy nhất FT105                            | [("FT105", "13:00", 290, 4.6)], khác đối tượng đầu vào                        |
| Kiểm tra T sau khi xếp theo giá                               | List gốc giữ thứ tự mở bán, kết quả là list khác | T vẫn là FT105, FT101, FT108, FT103, FT102, FT110. Kết quả khác đối tượng T. |
| merge_sort_by với (B, 2), (A, 2), (C, 1) theo trường thứ hai | C, B, A                                                    | (C, 1), (B, 2), (A, 2)                                                                |
| 20.000 chuyến, hạt giống 17, giá tăng                       | Dưới 2 giây và đúng thứ tự ổn định              | Khoảng 0,074 giây trong lần đo riêng, khớp toàn bộ kết quả đối chiếu     |

## 6. Độ phức tạp

Với n chuyến và khóa có chi phí tính, so sánh O(1), mỗi tầng chia và trộn xử lý O(n) phần tử. Cây có khoảng log₂n tầng nên sort_trips với tiêu chí hợp lệ mất O(n log n) thời gian. Bộ nhớ phụ cực đại là O(n) cho các list tạm và O(log n) cho ngăn xếp đệ quy, tổng cộng O(n)
