# Kiểm thử bản KidGuard nguyên gốc

Bản kiểm thử v0.9.99 (versionCode 108), Android 8.0 trở lên, sử dụng mã nguồn của upstream. Chỉ thêm workflow và script kiểm thử; chưa thay đổi chức năng, giao diện, ngôn ngữ mặc định hoặc cơ chế quyền.

Workflow build hai APK debug (trẻ em và phụ huynh), chạy unit test, kiểm tra i18n web, chữ ký và minSdk. Sau đó cài và mở từng APK trên máy ảo API 26, 28 và 29 với dữ liệu trống, Wi-Fi/data tắt. Xuất ảnh và log khởi động.

Không cấp Device Owner, Accessibility hoặc quyền nhạy cảm trong kiểm thử; không kết nối thiết bị thật, tài khoản Google/Firebase, relay hay máy chủ bên ngoài. Chỉ xác nhận khởi động trên Android chuẩn, không thay cho kiểm thử ColorOS.

APK debug chỉ dùng để thử trên thiết bị riêng; không phải bản phát hành chính thức. Không triển khai hosting hoặc tự cập nhật ứng dụng trong đợt này. Giữ main không đổi. Trước khi sử dụng với trẻ em cần đánh giá quyền riêng tư và tắt các chức năng thu thập dữ liệu không cần thiết.
