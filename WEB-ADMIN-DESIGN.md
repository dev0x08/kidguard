# KidGuard Web Admin – thiết kế responsive

- Điện thoại: điều hướng dưới, một cột, vùng chạm rõ ràng, safe area iOS.
- Tablet 600–959px: hai cột nội dung, danh sách thiết bị dạng lưới.
- Laptop 960–1199px: sidebar 224px, nội dung một cột để tránh chật.
- Desktop từ 1200px: sidebar 248px, nội dung hai cột, max-width 1160px.
- Navy + teal, thẻ sáng/tối, Việt mặc định khi chưa có lựa chọn đã lưu.
- Giữ nguyên API, PIN, xử lý lỗi, trạng thái, dữ liệu và hành vi các tính năng; không thêm quyền hoặc chức năng giám sát.
- CI Chromium và WebKit: 320/390/768/1024/1440px, màn hình ghép nối thực chạy với /api/hello giả lập, và fixture bố cục tổng quan không nối thiết bị. Ảnh fixture chỉ là mẫu bố cục với dữ liệu giả, không phải dashboard đã kết nối.
- Chưa deploy hoặc merge. Không gửi request thay đổi dữ liệu trong kiểm thử. Chưa xác minh ColorOS, Safari trên iPhone thật hoặc các tab chuyên biệt.


## Giai đoạn 2

Tối ưu hàng chức năng, danh sách ứng dụng và form quy tắc/cài đặt. Điều hướng nội dung master/detail dùng từ 1200px, tablet/laptop hẹp mở từng mục để đủ không gian cho form; sidebar vẫn từ 960px. Tiêu đề và điều hướng cập nhật sau khi chuẩn hóa tab. Thêm kiểm thử các tab thật với máy chủ dữ liệu mẫu sẵn có của upstream, chỉ cho phép GET/OPTIONS tới localhost; không điều khiển thiết bị thật. Không thay đổi chức năng giám sát, xác thực hoặc API. Ảnh có hậu tố sample là dữ liệu giả lập.
