# Phân tích và thiết kế: báo cáo giao dịch VPBank

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem số giao dịch | Lựa chọn `1` | `Đang có <n> giao dịch.` | - |
| Thêm giao dịch | Mã khách và số tiền dạng chuỗi | `Đã thêm giao dịch của <mã>.` | Lỗi mã khách hoặc số tiền |
| Báo cáo khách giao dịch nhiều lần | Ngưỡng dạng chuỗi | Các dòng `<mã>: <số> giao dịch, <tiền>đ` | Lỗi ngưỡng hoặc không có khách đạt ngưỡng |
| Đo bản cũ và bản mới | Lựa chọn `4` | Bảng `n`, thời gian bản cũ và bản mới | - |
| Thoát | Lựa chọn `5` | `Đã xuất báo cáo. Tạm biệt!` | - |

## 2. Luồng chương trình

1. Khởi tạo danh sách giao dịch mẫu.
2. In menu và đọc lựa chọn.
3. Với lựa chọn `1`, in số giao dịch hiện có.
4. Với lựa chọn `2`, đọc mã khách và số tiền, chuẩn hóa rồi thêm giao dịch.
5. Với lựa chọn `3`, đọc ngưỡng, tạo báo cáo và in kết quả.
6. Với lựa chọn `4`, đo thời gian hai phiên bản trên các kích thước trong `SIZES`.
7. Với lựa chọn `5`, in lời tạm biệt và kết thúc.
8. Lựa chọn khác hoặc dữ liệu sai được báo lỗi rồi quay lại menu.

## 3. Số đo trên máy của bạn

| n | bản cũ (ms) | bản mới (ms) |
|---|---|---|
| 2000 | Chạy `python main.py`, chọn `4` để đo | Chạy `python main.py`, chọn `4` để đo |
| 4000 | Chạy `python main.py`, chọn `4` để đo | Chạy `python main.py`, chọn `4` để đo |
| 8000 | Chạy `python main.py`, chọn `4` để đo | Chạy `python main.py`, chọn `4` để đo |

## 4. Phân tích report_slow

`report_slow` duyệt dữ liệu để tìm danh sách khách, sau đó duyệt lại toàn bộ dữ liệu cho từng khách. Với `n` giao dịch và `m` khách, độ phức tạp là `O(n * m)`, nên chậm khi dữ liệu lớn. Ngoài ra, giao dịch lỗi chỉ được bỏ qua khi cộng tiền nhưng khách vẫn được giữ theo lần xuất hiện đầu tiên.

## 5. Thiết kế report_fast

`report_fast` dùng một từ điển để lưu số giao dịch hợp lệ và tổng tiền của từng khách, cùng một danh sách để giữ thứ tự xuất hiện. Chỉ duyệt dữ liệu một lần, sau đó duyệt danh sách khách để tạo kết quả. Độ phức tạp là `O(n)`, đồng thời giữ nguyên kết quả và các thông báo lỗi của bản cũ.

## 6. Nghiên cứu mở rộng

- Có thể lưu dữ liệu vào tệp hoặc cơ sở dữ liệu để không mất giao dịch khi thoát.
- Có thể thêm lọc theo ngày, mã khách hoặc khoảng thời gian.
- Có thể dùng cấu trúc dữ liệu/thuật toán chuyên biệt hơn nếu dữ liệu rất lớn.
