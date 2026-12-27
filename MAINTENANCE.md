# MERDOC · Genesis

Dùng Python 3.11 trở lên, chạy từ thư mục gốc. Cấu hình dự án ở `scripts/fetch_github.py`. Chỉ nhận tối đa sáu kho công khai gốc của merdocs tạo sau 2026-12-26T17:43:00Z, loại trừ kho hồ sơ. Không xuất danh sách kho cũ hay kho riêng tư. Tắt hiển thị dự án bằng cách thu hẹp điều kiện eligible.

- Dựng lại từ dữ liệu đã lưu bằng `python scripts/generate_profile.py --offline`.
- Kiểm tra bằng `python -m unittest discover -s tests`.
- Dùng Run workflow trong Actions → Genesis để làm mới ngay. Tác vụ dùng GITHUB_TOKEN của kho. Lịch chính chạy mỗi 6 giờ, thêm các mốc chuyển cảnh UTC+7. Có thể bị trễ do hàng đợi và bộ nhớ đệm. Khi truy vấn hoặc kiểm thử lỗi, phiên bản đã xuất bản được giữ nguyên.
- Lịch đóng góp công khai được chia theo từng khoảng tối đa 365 ngày. Điểm tích lũy tính từ ngày tạo tài khoản. Biểu đồ chỉ dùng 365 ngày. Một ô tương ứng một ngày. Sao và kho gồm fork, ngôn ngữ dựa trên số kho gốc có ngôn ngữ chính.
- Bộ ZIP riêng có thêm nguồn dựng. Chạy `python scripts/build.py` trước lệnh offline khi sửa cảnh. Không đưa bản gốc hay ZIP riêng lên GitHub. Đầu ra GitHub có thể được sao chép. Dấu ấn thiên văn chỉ dùng để trang trí.
- Bản xem trước và video cần Playwright, Chromium, FFmpeg. Đặt đường dẫn Chromium thay /tmp/chrome trong preview.py và film.py. Chạy `python preview.py` và `python film.py film.mp4`. Xem thêm [cơ chế thiên tượng](ENGINE.md).
