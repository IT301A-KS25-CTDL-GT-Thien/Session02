# Phân tích và thiết kế: đơn giao trong ngày GHTK

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | Danh sách đơn (list), không cần nhập thêm | Danh sách có STT và tổng số đơn, tổng tiền thu hộ | Danh sách đơn đang trống. Tổng: 0 đơn, thu hộ 0đ |
| 2 | Mã, người nhận, quận, tiền thu hộ (str) | Đã thêm đơn GH1006. Hiện có 6 đơn. | Báo lỗi tương ứng bên dưới; danh sách giữ nguyên |
| 3 | Mã đơn (str) | Đơn tìm thấy và số lần so sánh | Chuẩn hóa mã bằng strip và upper; không có mã thì báo không tìm thấy và số lần so sánh bằng số đơn |
| 4 | Tên quận (str) | Quận cầu giấy có 2 đơn. | Quận không có đơn trả về 0; tên trống báo Lỗi: Quận không được để trống |
| 5 | Lựa chọn 5 (str) | Đã lưu ca làm việc. Tạm biệt! | Không có |
| Menu | Lựa chọn (str) | Gọi chức năng tương ứng | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

Các lỗi khi thêm đơn:

- Mã trống: `Lỗi: Mã đơn không được để trống`.
- Mã trùng (kể cả gh1001): `Lỗi: Mã đơn GH1001 đã tồn tại`.
- Người nhận trống: `Lỗi: Người nhận không được để trống`.
- Quận trống: `Lỗi: Quận không được để trống`.
- Tiền âm, số thập phân hoặc chữ (ví dụ -5000, 12.5, abc): `Lỗi: Tiền thu hộ phải là số nguyên không âm`.

## 2. Luồng chương trình

1. Khởi tạo danh sách bằng make_orders() một lần.
2. In menu và nhập lựa chọn.
3. Nếu chọn 1: duyệt danh sách, in từng đơn và tính tổng tiền.
4. Nếu chọn 2: nhập đủ bốn trường, chuẩn hóa và kiểm tra dữ liệu. Hợp lệ thì thêm cuối danh sách; nếu sai thì bắt ValueError và in lỗi.
5. Nếu chọn 3: chuẩn hóa mã, duyệt từ đầu, tăng biến đếm mỗi lần so sánh. Trả về ngay khi tìm thấy; nếu hết danh sách thì trả về None cùng số lần so sánh.
6. Nếu chọn 4: chuẩn hóa tên quận để so sánh, duyệt toàn bộ danh sách và đếm các đơn phù hợp. Nếu tên trống thì báo lỗi.
7. Nếu chọn 5: in lời tạm biệt và kết thúc vòng lặp.
8. Nếu nhập sai (abc, 7, 2.5 hoặc Enter), in thông báo lỗi. Sau mỗi thao tác chưa thoát, quay lại bước 2.

## 3. Số lần so sánh của tra cứu

| Trường hợp | 5 đơn mẫu | n đơn (n > 0) |
|---|---|---|
| Mã ở đầu | GH1001: 1 | 1 |
| Mã ở cuối | GH1005: 5 | n |
| Mã không có | GH9999: 5 | n |

- Tốt nhất: 1 lần so sánh, O(1), khi mã nằm đầu danh sách không rỗng.
- Xấu nhất: n lần so sánh, O(n), khi mã nằm cuối hoặc không tồn tại.
- Danh sách rỗng: 0 lần so sánh, trả về (None, 0).
- Ví dụ nhập `  gh1003 `: chuẩn hóa thành GH1003 và tìm thấy sau 3 lần so sánh.

## 4. Big-O

Giả sử độ dài các trường dữ liệu được xem là cố định, n là số đơn.

| Chức năng | Big-O thời gian (xấu nhất) | Lý do |
|---|---|---|
| 1. Xem danh sách và tính tổng | O(n) | Duyệt để in và duyệt để cộng tiền: 2n vẫn là O(n) |
| 2. Thêm đơn | O(n) | Phải tìm mã trùng trước khi append; append có chi phí trung bình khấu hao O(1) |
| 3. Tra cứu theo mã | O(n) | Tìm kiếm tuyến tính, tối đa n lần so sánh; tốt nhất O(1) |
| 4. Đếm đơn theo quận | O(n) | Phải duyệt hết danh sách để đếm |

Chương trình lưu dữ liệu trong bộ nhớ trong ca làm việc, không ghi xuống tệp vì đề không yêu cầu cơ chế lưu trữ lâu dài.
