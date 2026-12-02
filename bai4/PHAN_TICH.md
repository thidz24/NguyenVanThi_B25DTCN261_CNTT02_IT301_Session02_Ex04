# Phân tích và thiết kế TGDĐ Sales Board CLI

## 1. Input, output và luồng chương trình

Mỗi nhân viên có dạng `[mã nhân viên, họ tên, doanh số tháng]`. Bảng giữ thứ tự nhập ban đầu. `main()` tạo bản sao dữ liệu mẫu rồi lặp menu chính cho đến khi chọn 5.

| Chức năng | Input | Output bình thường | Trường hợp bẫy |
|---|---|---|---|
| Xem bảng | Cách xem 1 hoặc 2 | In từng dòng có số thứ tự; cách 2 giảm dần theo doanh số | Bảng rỗng in `Chưa có nhân viên nào.`; menu phụ sai in `Lựa chọn không hợp lệ.` |
| Cập nhật | Mã và doanh số, hoặc mã cần xóa | Cập nhật và in nhân viên; hoặc xóa và báo số còn lại | Mã không có: `Lỗi: Không có nhân viên <MÃ>`; doanh số sai: `Lỗi: Doanh số phải là số nguyên dương`; bảng không đổi khi lỗi |
| Cao nhất/thấp nhất | Không có | In hai dòng tương ứng | Bảng rỗng in `Chưa có nhân viên nào.`; bằng nhau lấy người đứng trước |
| Thống kê | Cách thống kê; ngưỡng nếu đếm KPI | Số người đạt ngưỡng hoặc trung bình một chữ số thập phân, dùng dấu phẩy | Ngưỡng sai: `Lỗi: Ngưỡng KPI phải là số nguyên dương`; bảng rỗng in thông báo rỗng |
| Thoát | Không có | `Đã chốt bảng doanh số. Tạm biệt!` | Kết thúc vòng lặp |

Các bước chính:

1. Đọc lựa chọn menu chính.
2. Gọi menu con tương ứng; menu con bắt lỗi `ValueError`, in lỗi và quay lại menu chính.
3. Mọi nghiệp vụ nhận dữ liệu qua tham số, không tự gọi `input()` hay `print()`.
4. Với thao tác lỗi, kiểm tra dữ liệu trước khi sửa bảng.

## 2. Xếp hạng

Chương trình chọn `sorted(staff, key=lambda employee: employee[2], reverse=True)`. `sorted()` tạo list mới nên không làm thay đổi thứ tự bảng gốc; sắp xếp ổn định của Python giữ `NV02` trước `NV04` khi cùng 95 triệu. `sort()` chỉ dùng trên chính list và làm đổi bảng gốc, không phù hợp với yêu cầu chấm công. Cả hai có thời gian `O(n log n)`; `sorted()` cần bộ nhớ phụ `O(n)` cho list kết quả, còn `sort()` thường có bộ nhớ phụ nội bộ nhưng vẫn không đáp ứng yêu cầu bảo toàn bảng.

## 3. Cao nhất và thấp nhất trong một lượt

`best_and_worst` khởi tạo cả hai ứng viên bằng nhân viên đầu tiên, sau đó duyệt phần còn lại đúng một vòng. Chỉ cập nhật khi doanh số strictly lớn hơn hoặc nhỏ hơn, vì vậy trường hợp bằng nhau giữ người đứng trước.

- Thời gian: `O(n)`.
- Bộ nhớ phụ: `O(1)` vì chỉ giữ hai tham chiếu.
- Không dùng sắp xếp, `max()` hoặc `min()`.

Nếu sắp xếp trước rồi lấy phần tử đầu/cuối, thời gian sẽ là `O(n log n)`, chậm hơn cho bảng hàng trăm nghìn nhân viên, và cần tạo/biến đổi cấu trúc sắp xếp. Một lượt duyệt là đủ và phù hợp trực tiếp với yêu cầu.

Thống kê KPI cũng là một lượt `O(n)`. Trung bình là tổng doanh số chia số nhân viên, tránh chia cho 0 bằng cách trả `None` với bảng rỗng.
