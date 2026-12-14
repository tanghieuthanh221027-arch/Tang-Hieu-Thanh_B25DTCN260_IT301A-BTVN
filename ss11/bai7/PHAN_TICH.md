
# Phân tích và thiết kế: cáp treo Vinpearl

## 1. Input / Output

| Chức năng                  | Dữ liệu nhập (kiểu)                  | Kết quả in ra khi hợp lệ                                                           | Thông báo trong các bẫy                                              |
| ---------------------------- | ---------------------------------------- | -------------------------------------------------------------------------------------- | ------------------------------------------------------------------------ |
| Xem hàng chờ               | Không có                               | Danh sách mã vé theo thứ tự FIFO và số khách đang chờ trên tổng sức chứa | Nếu đầy thì thêm`<span>(đầy)</span>`vào thông báo            |
| Khách xếp hàng            | n_text (str), số nguyên từ 1 đến 10 | Mã vé của nhóm khách vừa được cấp                                            | Lỗi: Số khách phải từ 1 đến 10; Lỗi: Hàng chờ chỉ còn r chỗ |
| Cabin rời ga                | Không có                               | Danh sách tối đa 6 mã vé của khách đầu hàng                                  | Lỗi: Không có khách đang chờ                                       |
| Chọn giải pháp hàng chờ | Lựa chọn 1 hoặc 2 (str)               | Giải pháp đang sử dụng và số khách được giữ lại                           | Lựa chọn không hợp lệ.                                              |
| Đo so sánh hai giải pháp | SIZES (tuple)                            | Bảng thời gian thực thi của hai giải pháp theo từng kích thước               | Giải pháp 2 phải đáp ứng yêu cầu hiệu năng với 100.000 chỗ   |
| Thoát                       | Lựa chọn 6 (str)                       | Cáp treo dừng hoạt động. Tạm biệt!                                              | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.           |

## 2. Luồng chương trình

1. Khởi tạo ga cáp treo bằng make_station(), sức chứa 12 khách và có sẵn 8 khách.
2. Hiển thị menu chính và yêu cầu người dùng nhập lựa chọn.
3. Nếu chọn 1: sử dụng items() để lấy danh sách khách theo thứ tự FIFO, hiển thị số khách đang chờ và sức chứa tối đa.
4. Nếu chọn 2: kiểm tra số khách trong nhóm, kiểm tra số chỗ còn lại. Nếu đủ chỗ thì cấp mã vé và thêm toàn bộ nhóm vào hàng đợi. Nếu không đủ chỗ thì từ chối cả nhóm.
5. Nếu chọn 3: kiểm tra hàng đợi có rỗng không. Nếu không rỗng thì lấy tối đa 6 khách đầu hàng bằng dequeue().
6. Nếu chọn 4: hiển thị menu phụ, tạo hàng đợi mới có cùng sức chứa, sao chép khách theo thứ tự FIFO và cập nhật hàng đợi của ga.
7. Nếu chọn 5: sử dụng benchmark() để đo thời gian thực thi của hai giải pháp với các kích thước 20.000, 40.000 và 80.000.
8. Nếu chọn 6: kết thúc chương trình.
9. Nếu dữ liệu hoặc lựa chọn không hợp lệ thì hiển thị thông báo lỗi và quay lại menu.

## 3. Hai giải pháp

### Giải pháp 1 : Sử dụng list Python để lưu trữ các mã vé. Thêm khách vào cuối hàng bằng append() và lấy khách đầu hàng bằng pop(0). Sử dụng capacity để giới hạn số lượng phần tử trong hàng đợi.

### Giải pháp 2 : Sử dụng Circular Queue với một list có kích thước cố định được cấp phát một lần khi khởi tạo. Quản lý vị trí đầu hàng, vị trí thêm tiếp theo và số lượng phần tử hiện tại.

## 4. So sánh

| Tiêu chí                 | Giải pháp 1                                                                               | Giải pháp 2                                                                                             |
| -------------------------- | ------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------- |
| Tốc độ (Big-O, số đo) | enqueue O(1) khấu hao, dequeue O(n), workload O(n²). Với 80.000 phần tử mất 1092.0 ms | enqueue O(1), dequeue O(1), workload O(n). Với 80.000 phần tử mất 58.1 ms                             |
| Bộ nhớ                   | O(n), thay đổi theo số phần tử thực tế                                               | O(capacity), cấp phát cố định ngay từ đầu                                                         |
| Độ dễ đọc             | Code đơn giản, dễ hiểu, sử dụng các phương thức có sẵn của list               | Phức tạp hơn do phải quản lý front, rear, size và phép chia lấy dư                              |
| Dễ bảo trì              | Dễ bảo trì do ít thuộc tính và ít thao tác                                         | Cần kiểm tra kỹ chỉ số, điều kiện đầy, rỗng và trường hợp quay vòng                       |
| Phù hợp ngày lễ        | Không phù hợp với lượng khách lớn do phải dịch chuyển nhiều phần tử           | Phù hợp với lượng khách lớn, tốc độ xử lý ổn định hơn khi hàng đợi tăng kích thước |

Phiên bản Python, máy đo: Python 3.15.2 - 13th Gen Intel(R) Core(TM) i5-13420H , 15.710807800293 , Microsoft Windows 11 Home Single Language

| n      | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
| ------ | ------------------ | ------------------ |
| 20.000 | 63.7               | 14.7               |
| 40.000 | 271.0              | 29.0               |
| 80.000 | 1092.0             | 58.1               |

Lựa chọn và lý do:

Lựa chọn giải pháp 2 sử dụng Circular Queue để triển khai hệ thống hàng chờ cáp treo Vinpearl.

Giải pháp này đảm bảo nguyên tắc FIFO, quản lý được sức chứa giới hạn và không cần dịch chuyển các phần tử khi lấy khách đầu hàng. Các thao tác thêm và lấy khách đều có độ phức tạp O(1).

Mặc dù Circular Queue có cách triển khai phức tạp hơn và phải cấp phát trước vùng lưu trữ, giải pháp này phù hợp hơn với hệ thống có lượng khách lớn vào các ngày lễ, giúp giảm thời gian xử lý và tăng hiệu năng của chương trình
