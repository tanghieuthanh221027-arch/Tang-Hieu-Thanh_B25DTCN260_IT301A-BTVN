# Phân tích và thiết kế: giỏ hàng Hasaki

## 1. Input / Output

Giỏ hàng là một `dict[str, int]` với khóa là mã SKU viết hoa và giá trị là số lượng. Giỏ ban đầu gồm SRM0101 x2 và TONER22 x1. Các ví dụ dưới đây dùng trạng thái ban đầu, trừ khi có ghi chú khác.

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem giỏ | Chọn `"1"` (str) | `SRM0101 x2, TONER22 x1` theo thứ tự thêm lần đầu | Nếu đã bỏ hết sản phẩm, in `Giỏ hàng trống.` |
| 2. Thêm sản phẩm | Một chuỗi, ví dụ `srm0101 x3` | `Giỏ có SRM0101 x5.` Mã cũ giữ nguyên vị trí. | `Lỗi: Dòng sản phẩm sai dạng: KEM x2`. Nếu đã có 5 cái và thêm 46, in `Lỗi: Mỗi sản phẩm tối đa 50 cái: SRM0101` và giữ lại 5 cái. |
| 3. Bỏ sản phẩm | Mã SKU (str), ví dụ ` toner22 ` | `Đã bỏ 1 sản phẩm.` Số in ra là số lượng vừa xóa. | Nếu bỏ lại cùng mã, in `Lỗi: Giỏ không có TONER22`. |
| 4. Dán nhiều dòng | Chuỗi gồm các dòng cách nhau bằng dấu chấm phẩy, ví dụ `KEM001 x2;kem001 x3; MASK01 x1` | `Đã gộp 3 dòng. Giỏ có 4 sản phẩm.` Hai dòng KEM001 tạo thành một mã có số lượng 5. | Với `KEM001 x2; TONER22 x0; x`, in `Lỗi: Dòng sản phẩm sai dạng: TONER22 x0`. Nếu sai dạng hoặc cộng dồn vượt 50, giỏ giữ nguyên. |
| 5. Đo bộ nhớ | Chọn `"5"` (str), chương trình dùng ba kích thước có sẵn | In bảng số byte của list, set và dict ở mục 3 | Không cần nhập n. Số byte có thể khác giữa các môi trường Python. |
| 6. Thoát | Chọn `"6"` (str) | `Đã lưu giỏ hàng. Tạm biệt!` rồi kết thúc | Đây là thông báo theo mẫu. Giỏ chỉ tồn tại trong phiên chạy. |
| Lựa chọn khác | Chuỗi rỗng, `0` hoặc lựa chọn ngoài 1–6 | Quay lại menu | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` |

Dòng hợp lệ gồm SKU dài 4–10 ký tự chữ hoặc số và phần số lượng dạng `xSỐ`. Dòng rỗng, thiếu x, mã có dấu gạch ngang, số thập phân, 0 và 51 đều sai dạng. Nếu số lượng riêng lẻ hợp lệ nhưng cộng với giỏ vượt 50 thì báo lỗi giới hạn. Tổng đúng 50 được chấp nhận.

## 2. Luồng chương trình

1. Tạo giỏ một lần trước vòng lặp. In menu và đọc lựa chọn.
2. Khi xem giỏ, duyệt từng cặp trong `cart.items()`, định dạng từng sản phẩm rồi ghép bằng dấu phẩy và khoảng trắng.
3. Khi thêm, gọi `parse_line` để kiểm tra dòng và chuẩn hóa mã. Lấy số lượng cũ bằng `cart.get(sku, 0)`. Chỉ ghi tổng mới vào giỏ nếu tổng không vượt 50.
4. Khi bỏ, chuẩn hóa mã rồi kiểm tra mã có trong giỏ. Dùng `pop` để xóa và lấy số lượng vừa bỏ.
5. Khi dán, tách chuỗi theo dấu chấm phẩy và tạo bản sao bằng `cart.copy()`. Gọi `add_item` lần lượt trên bản sao. Chỉ khi tất cả dòng đều hợp lệ mới gọi `cart.update(temp_cart)`. Trả về số dòng đã xử lý, kể cả những dòng trùng SKU.
6. Khi đo bộ nhớ, tạo ba cấu trúc chứa cùng n mã và in kết quả. Chức năng này không thay đổi giỏ.
7. Nếu có ValueError, in thông báo kèm tiền tố `Lỗi: ` rồi quay lại menu. Kết thúc khi người dùng chọn 6.

Ví dụ, nếu giỏ đã có 2 SRM0101 và người dùng dán `SRM0101 x40; SRM0101 x9`, bản sao đạt 42 sau dòng đầu và vượt giới hạn ở dòng sau. Giỏ thật vẫn còn 2.

## 3. Số đo bộ nhớ trên máy của bạn

Số đo tham khảo từ chức năng 5 trên CPython 3.12.16, Linux x86_64, Intel Xeon Platinum 8573C. Mỗi cấu trúc chứa cùng n mã SKU khác nhau. Hàm `sys.getsizeof` đo riêng vùng chứa, không cộng kích thước các chuỗi và số nguyên được tham chiếu.

| n | list (byte) | set (byte) | dict (byte) |
|---:|---:|---:|---:|
| 1.000 | 8.856 | 32.984 | 26.032 |
| 10.000 | 85.176 | 524.504 | 207.616 |
| 100.000 | 800.984 | 4.194.520 | 3.844.864 |

## 4. Dict so với list các cặp

Gọi n là số mã khác nhau trong giỏ. Vì độ dài SKU có giới hạn, có thể xem chi phí băm và so sánh một mã là hằng số.

| Thao tác | List các cặp | Dict |
|---|---|---|
| Tìm và cộng dồn một SKU | O(n) nếu mã ở cuối hoặc chưa có | Trung bình O(1) |
| Bỏ một SKU | O(n) để tìm và có thể phải dịch phần tử | Trung bình O(1) |
| Hiển thị toàn bộ giỏ | O(n) | O(n) |

Dict dùng giá trị băm của SKU để xác định nơi tra cứu. Khi gán lại số lượng cho khóa cũ, thứ tự khóa không thay đổi. Khi thêm khóa mới, khóa được đặt ở cuối thứ tự duyệt. Nếu xóa rồi thêm lại, mã đó sẽ đứng cuối.

Khi gộp m dòng, việc sao chép và cập nhật giỏ cùng bước xử lý từng dòng tốn trung bình O(n + m) thời gian và O(n + m) bộ nhớ phụ với độ dài dòng có giới hạn.

## 5. Đánh đổi bộ nhớ và tốc độ

Lấy số byte của từng cấu trúc chia cho số byte của list ở cùng kích thước, làm tròn hai chữ số.

| n | Set so với list | Dict so với list |
|---:|---:|---:|
| 1.000 | 3,72 lần | 2,94 lần |
| 10.000 | 6,16 lần | 2,44 lần |
| 100.000 | 5,24 lần | 4,80 lần |

Ở 100.000 mã, dict dùng thêm 3.043.880 byte so với list SKU. Phép đo chỉ so sánh vùng chứa. List trong phép đo chỉ lưu mã, còn giỏ kiểu list các cặp sẽ cần thêm chỗ lưu từng cặp và số lượng.

Chọn dict vì giỏ thường xuyên cần tìm mã và cộng dồn số lượng. Set giúp kiểm tra mã đã có nhưng không lưu trực tiếp số lượng theo mã. Với dict, chương trình đã vượt qua kiểm thử 100.000 lần thêm vào giỏ 20.000 mã trong giới hạn 2 giây và vẫn giữ đúng thứ tự hiển thị.
