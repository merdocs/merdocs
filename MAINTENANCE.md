# MERDOC V6

Dùng Python 3.11 trở lên ở thư mục chứa README. Chạy `python scripts/generate_profile.py --offline` với public.json đã xác minh, sau đó `python -m unittest discover -s tests`. Chỉnh nội dung ở scripts/generate_profile.py. Giữ đồng bộ hai ngôn ngữ, ảnh động và ảnh tĩnh.

Lịch dữ liệu mỗi sáu giờ và các mốc thiên tượng dùng UTC. Có thể chạy thủ công trong Actions. Khi lỗi API, giữ nguyên bản công khai và xem nhật ký trước khi chạy lại. Để phục hồi, hoàn tác các commit phát hành theo thứ tự ngược và kiểm thử trước khi đẩy. Không đưa nguồn dựng phim, bản sao lưu hoặc thông tin xác thực vào kho.
