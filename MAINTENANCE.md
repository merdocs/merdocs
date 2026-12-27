# MERDOC — Nghịch Thiên Chi Đạo

GitHub @merdocs · Mặc Trần · Vạn Kiếm Tông · Thiên Cơ Các · Vấn Đạo Kiếm

「一念成仙，一劍開天」  
Nhất niệm thành tiên, nhất kiếm khai thiên.

Tu tâm giữa nhân gian, luyện kiếm giữa vạn dòng code.

Mỗi dòng mã là một bước tu hành. Mỗi lỗi sai là một lần lịch luyện. Mỗi dự án là một lần phá cảnh. Đại đạo vô tận, đạo tâm bất diệt.

## Bảo trì

Chạy ở thư mục gốc với Python 3.11 trở lên. Toàn bộ quy trình dựng dùng thư viện chuẩn.

```
python scripts/cinematic.py
python scripts/generate_profile.py --offline
python -m unittest discover -s tests
```

Lệnh đầu chỉ cần khi thay cảnh, nhận diện hay ảnh nguồn. Chạy và commit cả SVG lẫn fallback. Lệnh thứ hai đọc public.json. Bỏ --offline để gọi API trong GitHub Actions. Chỉnh màu, cảnh nền và đường bay trong scripts/art.py, các lớp tóc, áo và chuyển động trong scripts/cinematic.py. Sửa thống kê, lời dẫn, bản đồ và thẻ trong scripts/generate_profile.py. Chỉnh ngưỡng trong scripts/calculate_cultivation.py. Không sửa riêng README vì lần chạy kế tiếp sẽ tạo lại.

Workflow Heaven Defying Path chạy vào phút 17 mỗi 6 giờ UTC, theo push vào đường dẫn đã chỉ định hoặc Run workflow. Kiểm tra nhánh mặc định và quyền ghi contents của GITHUB_TOKEN. Không thêm token vào kho. Nếu API lỗi, thiếu dữ liệu hoặc báo đóng góp bị hạn chế, workflow dừng trước bước commit. Kiểm tra log, đợi hết giới hạn rồi chạy lại. Khi lỗi hiển thị, revert commit triển khai.

Lịch công khai từ ngày tạo tài khoản được chia thành các cửa sổ tối đa 365 ngày. Tổng kho và sao gồm cả fork công khai. Ngôn ngữ theo số kho gốc có ngôn ngữ chính. Biểu đồ theo 365 ngày UTC, đường theo tuần. Mỗi ô được tô theo 0, 1, 2, 3 hoặc 4+ đóng góp. Ánh sáng được vẽ thành đường viền riêng.

Mặc định coi tối đa sáu kho gốc công khai của merdocs tạo sau 2026-12-26T17:43:00Z là dự án mới, bỏ kho hồ sơ. Chỉnh eligible trong scripts/fetch_github.py để giới hạn thêm. Mốc thời gian bảo vệ các kho cũ cả khi đổi tên. Không có thao tác xóa trong workflow.


## V3LITE · Điều kiếm
Chỉnh tư thế và thời gian ở scripts/gesture.py. Ảnh cast.webp gồm 4 cột × 3 hàng theo thứ tự đọc. Giữ hai đầu chu kỳ cùng tư thế, đồng bộ mốc tay và kiếm. Dựng lại bằng `python scripts/cinematic.py`.
