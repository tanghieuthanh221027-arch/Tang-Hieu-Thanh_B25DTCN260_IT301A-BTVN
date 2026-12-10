# Phân tích và thiết kế: chế độ "Phát ngược"

## 1. Input / Output

| Hàm                       | Đầu vào (kiểu dữ liệu) | Trả về      | Danh sách gốc sau khi gọi | Trong các bẫy                                                                                                   |
| -------------------------- | ---------------------------- | ------------- | ---------------------------- | ----------------------------------------------------------------------------------------------------------------- |
| reversed_copy(playlist)    | Playlist                     | Playlist mới | Giữ nguyên                 | Không dùng chung node; danh sách rỗng trả về Playlist rỗng; danh sách một bài tạo một node mới       |
| reverse_in_place(playlist) | Playlist                     | None          | Đảo ngược thứ tự       | Không tạo node mới, cập nhật đúng head và tail, giữ nguyên size, xử lý danh sách rỗng và một bài |

## 2. Giải pháp 1

Ý tưởng: Duyệt danh sách gốc từ đầu đến cuối. Tạo node mới chứa giá trị của node đang xét và chèn vào đầu danh sách mới. Sau khi duyệt hết, danh sách mới có thứ tự ngược lại và độc lập với danh sách gốc

Hình minh họa:

Mã giả:

Khởi tạo result là Playlist mới
current = playlist.head

Trong khi current khác None:
    Tạo new_node chứa current.value
    new_node.next = result.head
    result.head = new_node

    Nếu result.tail là None:
        result.tail = new_node

    Tăng result.size lên 1
    current = current.next

Trả về result

## 3. Giải pháp 2

Ý tưởng: Sử dụng prev, current và next_node để duyệt danh sách. Tại mỗi node, lưu node tiếp theo rồi đảo chiều liên kết next về node trước đó. Sau khi duyệt hết, cập nhật head và tail để hoàn thành việc đảo tại chỗ.

Hình minh họa:

Mã giả:

prev = None
current = playlist.head
playlist.tail = playlist.head

Trong khi current khác None:
    next_node = current.next
    current.next = prev
    prev = current
    current = next_node

playlist.head = prev

## 4. So sánh

| Tiêu chí                    | Giải pháp 1                     | Giải pháp 2                             |
| ----------------------------- | --------------------------------- | ----------------------------------------- |
| Thời gian (Big-O)            | O(n)                              | O(n)                                      |
| Bộ nhớ dùng thêm (Big-O)  | O(n)                              | O(1)                                      |
| Giữ nguyên danh sách gốc? | Có                               | Không                                    |
| Dễ đọc, dễ bảo trì      | Dễ hiểu, thao tác đơn giản  | Cần chú ý thứ tự cập nhật con trỏ |
| Phù hợp với bối cảnh     | Phù hợp chức năng xem trước | Phù hợp chức năng áp dụn            |

Giải pháp cho nút "Xem trước" và lý do: Chọn giải pháp 1 vì tạo danh sách đảo ngược độc lập, không làm thay đổi danh sách phát gốc

Giải pháp cho nút "Áp dụng" và lý do: Chọn giải pháp 2 vì đảo trực tiếp trên danh sách hiện tại, không tạo node mới và tiết kiệm bộ nhớ

Với 10.000 bài, số node tạo thêm của từng giải pháp: 

- Giải pháp 1: 10.000 node.
- Giải pháp 2: 0 node.

## 5. Chạy tay: đảo tại chỗ ZM001 -> ZM002 -> ZM003

| Sau vòng lặp     | Các biến con trỏ                                | Các liên kết lúc này             |
| ------------------ | -------------------------------------------------- | ------------------------------------- |
| Trước vòng lặp | prev = None, current = ZM001, next_node chưa gán | ZM001 → ZM002 → ZM003 → None       |
| 1                  | prev = ZM001, current = ZM002, next_node = ZM002   | ZM001 → None; ZM002 → ZM003 → None |
| 2                  | prev = ZM002, current = ZM003, next_node = ZM003   | ZM002 → ZM001 → None; ZM003 → None |
| 3                  | prev = ZM003, current = None, next_node = None     | ZM003 → ZM002 → ZM001 → None       |
