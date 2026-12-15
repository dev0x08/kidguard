# Phụ huynh quản lý qua web

Web Admin là giao diện chính dự kiến cho bản Việt hóa dev0x08/kidguard. APK phụ huynh là tùy chọn; không bắt buộc để quản lý từ iOS, Android, Windows hoặc macOS.

## Kiểm thử nội bộ

KidGuard phục vụ trang quản trị ngay trên điện thoại Android, tại địa chỉ được hiển thị trong ứng dụng (cổng 8770). Dùng trình duyệt trong cùng mạng Wi-Fi riêng, ghép nối bằng mã do ứng dụng hiển thị và đặt PIN phụ huynh. Không mở cổng quản trị trực tiếp ra Internet. Chỉ thử trên thiết bị được phép và dữ liệu giả lập.

Ưu tiên giới hạn ứng dụng, lịch sử dụng, giờ ngủ và thống kê thời gian. Rà soát và tắt tính năng thu thập nội dung riêng tư không cần thiết. Dự án gốc có relay dùng chung bật mặc định sau ghép nối theo README; cần kiểm tra và tắt kết nối này trước khi thử với dữ liệu thật nếu chưa được đánh giá.

## Kết nối từ xa

Chưa triển khai relay riêng hay hosting. Trước khi sử dụng ngoài mạng nội bộ cần đánh giá xác thực, mã hóa, quyền truy cập, lưu trữ và hạn mức miễn phí. Ưu tiên truy cập riêng tư qua mạng được cấp quyền; không công khai dữ liệu của trẻ. Không sử dụng tài khoản hay thiết bị thật trong CI.

## Phạm vi

Giai đoạn đầu kiểm thử APK nguyên gốc trên Android 8–10. Giữ nguyên ứng dụng phụ huynh tùy chọn, không xóa module và không thay đổi API. Giao diện web hiện có trong ui/index.html và ui/assets/; sẽ ưu tiên tiếng Việt và responsive sau khi có baseline ổn định.
