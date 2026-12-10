
# Phân tích và thiết kế: bỏ mọi bài của một ca sĩ

## 1. Input / Output

| Chức năng                   | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ                       | Trả về trong các bẫy                                                                 |
| ----------------------------- | ---------------------------- | ------------------------------------------- | ---------------------------------------------------------------------------------------- |
| add_song(code, title, artist) | code, title, artist (str)    | Thông báo thêm bài thành công         | Chuẩn hóa mã bài và tên ca sĩ trước khi thêm                                   |
| count_by_artist(artist)       | artist (str)                 | Số bài hát của ca sĩ (int)             | Trả về 0 nếu không tìm thấy hoặc danh sách rỗng                                 |
| remove_by_artist(artist)      | artist (str)                 | Thông báo số bài đã bỏ               | Thông báo không có bài nếu không tìm thấy; cập nhật head, tail, size khi xóa |
| to_lines()                    | Không có                   | Danh sách các dòng bài hát (list[str]) | Danh sách chứa thông báo danh sách phát đang trống                               |

## 2. Giải pháp cho remove_by_artist

- Node cần giữ khi duyệt: sử dụng current để lưu node đang xét và prev để lưu node đứng trước.
- Sau khi gỡ một node, con trỏ duyệt có bước tiếp không? Vì sao? Current di chuyển sang node tiếp theo, còn prev giữ nguyên để không bỏ sót các node cần xóa liên tiếp.
- Cách xử lý các bài ở đầu danh sách: nếu prev là None thì cập nhật head bằng current.next.
- Nơi xác định lại tail: khi current là tail và cần xóa, cập nhật tail bằng prev. Nếu xóa hết danh sách thì head và tail đều là None.

## 3. Chạy tay: bỏ các bài của Hoàng Lan trên ví dụ sáu bài

| Bước | Con trỏ duyệt đang ở | Node đang xét | Gỡ hay giữ | Danh sách sau bước này                |
| ------ | ------------------------ | --------------- | ------------ | ----------------------------------------- |
| 1      | ZM001                    | Hoàng Lan      | Gỡ          | ZM002 → ZM003 → ZM004 → ZM005 → ZM006 |
| 2      | ZM002                    | Hoàng Lan      | Gỡ          | ZM003 → ZM004 → ZM005 → ZM006          |
| 3      | ZM003                    | Minh Khôi      | Giữ         | ZM003 → ZM004 → ZM005 → ZM006          |
| 4      | ZM004                    | Hoàng Lan      | Gỡ          | ZM003 → ZM005 → ZM006                   |
| 5      | ZM005                    | Thu An          | Giữ         | ZM003 → ZM005 → ZM006                   |
| 6      | ZM006                    | Thu An          | Giữ         | ZM003 → ZM005 → ZM006                   |

## 4. Mã giả của remove_by_artist

1. Chuẩn hóa tên ca sĩ.
2. Khởi tạo removed = 0, prev = None và current = head.
3. Lặp khi current khác None.
   - Lấy tên ca sĩ từ node hiện tại.
   - Nếu tên ca sĩ trùng khớp:
     - Nếu prev là None, cập nhật head bằng current.next.
     - Ngược lại, gán prev.next bằng current.next.
     - Nếu current là tail, cập nhật tail bằng prev.
     - Giảm size và tăng removed lên 1.
   - Nếu tên ca sĩ không trùng khớp, gán prev bằng current.
   - Di chuyển current sang node tiếp theo.
4. Nếu removed bằng 0, trả về thông báo không tìm thấy bài hát.
5. Ngược lại, trả về thông báo số bài đã bỏ.

## 5. Big-O thời gian (n là số bài)

| Chức năng      | Big-O | Lý do                                                            |
| ---------------- | ----- | ----------------------------------------------------------------- |
| add_song         | O(1)  | Sử dụng tail để thêm node trực tiếp vào cuối             |
| count_by_artist  | O(n)  | Duyệt toàn bộ danh sách để đếm                            |
| remove_by_artist | O(n)  | Duyệt danh sách một lần và cập nhật liên kết trực tiếp |
| to_lines         | O(n)  | Duyệt toàn bộ danh sách để tạo các dòng hiển thị       |

Cách "tìm và bỏ một bài" lặp lại nhiều lần tốn O(n^2) , vì mỗi lần tìm và xóa có thể phải duyệt lại danh sách.
