# Phân tích và thiết kế: bảng doanh số TGDĐ

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 - Xem bảng | Lựa chọn 1 hoặc 2 (chuỗi) | Danh sách có số thứ tự, mã, tên và doanh số. Cách 2 giảm dần theo doanh số; bằng nhau giữ thứ tự gốc. | Bảng rỗng: Chưa có nhân viên nào. Menu phụ sai: Lựa chọn không hợp lệ. |
| 2 - Cộng doanh số | Mã nhân viên, doanh số đơn mới (chuỗi biểu diễn số nguyên dương) | Đã cập nhật: NV05 \| Đỗ Khoa \| 85 triệu | Lỗi: Không có nhân viên NV09; hoặc Lỗi: Doanh số phải là số nguyên dương. Bảng giữ nguyên. |
| 2 - Xóa nhân viên | Mã nhân viên (chuỗi) | Đã xóa NV03 - Lê Phong. Còn 4 nhân viên. | Lỗi: Không có nhân viên NV09. Bảng giữ nguyên. |
| 3 - Cao nhất, thấp nhất | Không cần nhập thêm | Hai dòng Cao nhất: ... và Thấp nhất: ...; nếu bằng nhau lấy người đứng trước. | Chưa có nhân viên nào. |
| 4 - Đạt KPI | Ngưỡng KPI (chuỗi biểu diễn số nguyên dương) | Đạt KPI 100 triệu: 2/5 nhân viên. Doanh số bằng ngưỡng vẫn đạt. | Lỗi: Ngưỡng KPI phải là số nguyên dương; bảng rỗng: Chưa có nhân viên nào. |
| 4 - Trung bình | Không cần nhập thêm | Doanh số trung bình: 104,0 triệu. | Chưa có nhân viên nào. Không chia cho 0. |
| 5 - Thoát | Lựa chọn 5 (chuỗi) | Đã chốt bảng doanh số. Tạm biệt! | Không có. |
| Menu chính, menu phụ | Chuỗi lựa chọn | Gọi chức năng tương ứng | Menu chính: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. Menu phụ: Lựa chọn không hợp lệ. |

Mã nhân viên được bỏ khoảng trắng hai đầu và chuyển sang chữ hoa. Các số 0, số âm, số thập phân, chữ hoặc chuỗi rỗng không hợp lệ đối với doanh số cộng thêm và ngưỡng KPI. Nếu dữ liệu sai thì thông báo lỗi và quay về menu chính.

## 2. Luồng chương trình

1. Tạo bảng nhân viên bằng make_staff().
2. In menu chính và đọc lựa chọn.
3. Nếu chọn 1: kiểm tra bảng rỗng, sau đó hỏi cách xem và in bảng gốc hoặc bảng xếp hạng.
4. Nếu chọn 2: hỏi thao tác cập nhật, nhập mã; cộng doanh số hợp lệ hoặc xóa nhân viên. Nếu có ValueError thì in lỗi.
5. Nếu chọn 3: duyệt bảng một lần để tìm người cao nhất và thấp nhất, rồi in kết quả.
6. Nếu chọn 4: kiểm tra bảng rỗng, hỏi cách thống kê; kiểm tra ngưỡng KPI hoặc tính trung bình.
7. Nếu chọn 5: in lời chào và kết thúc vòng lặp.
8. Nếu lựa chọn sai: in thông báo tương ứng. Sau mỗi thao tác chưa thoát, quay lại bước 2.

## 3. Xếp hạng: sort() hay sorted()

| Tiêu chí | sort() | sorted() |
|---|---|---|
| Bảng gốc | Thay đổi thứ tự ngay trên list được gọi | Không thay đổi thứ tự list gốc |
| Kết quả | Trả về None | Trả về list mới |
| Bộ nhớ phụ | Không tạo list kết quả mới, nhưng thuật toán Python có thể cần O(n) bộ nhớ tạm | O(n) cho list mới và bộ nhớ tạm |
| Thứ tự khi bằng nhau | Ổn định | Ổn định |
| Thời gian xấu nhất | O(n log n) | O(n log n) |

Em chọn sorted(staff, key=lambda employee: employee[2], reverse=True) vì bảng gốc dùng để chấm công nên không được đổi thứ tự. Python sắp xếp ổn định nên NV02 vẫn đứng trước NV04 khi cả hai có 95 triệu. List mới chỉ chứa tham chiếu tới các nhân viên, không cần sao chép sâu vì chức năng chỉ xem.

## 4. Cao nhất và thấp nhất trong một lượt

- Nếu bảng rỗng, trả về (None, None).
- Gán nhân viên đầu tiên cho cả best và worst.
- Duyệt từ nhân viên thứ hai đến cuối bảng. Nếu doanh số lớn hơn best thì cập nhật best; nếu nhỏ hơn worst thì cập nhật worst.
- Chỉ dùng so sánh lớn hơn và nhỏ hơn, không dùng dấu bằng để giữ người xuất hiện trước khi doanh số bằng nhau.
- Trả về best và worst.

| Cách | Big-O thời gian | Bộ nhớ phụ |
|---|---|---|
| Một lượt duyệt | O(n) | O(1) |
| Sắp xếp rồi lấy đầu, cuối (dùng sorted để giữ bảng gốc) | O(n log n) trong trường hợp xấu nhất | O(n) |

Với n nhân viên (n >= 1), cách một lượt thực hiện 2(n - 1) phép so sánh doanh số. Với 5 nhân viên là 8 phép so sánh. Cách sắp xếp giảm dần rồi lấy phần tử cuối còn có thể chọn sai người thấp nhất khi bằng nhau, nếu không xử lý thêm. Vì vậy chọn cách duyệt một lượt, không cần tạo danh sách phụ.

## 5. Độ phức tạp các chức năng khác

| Thao tác | Thời gian xấu nhất | Bộ nhớ phụ |
|---|---|---|
| Xem bảng theo thứ tự gốc | O(n) | O(1) |
| Xếp hạng và in bảng | O(n log n) | O(n) |
| Tìm mã và cộng doanh số | O(n) | O(1) |
| Xóa nhân viên | O(n) | O(1) |
| Đếm KPI | O(n) | O(1) |
| Tính trung bình | O(n) | O(1) |
