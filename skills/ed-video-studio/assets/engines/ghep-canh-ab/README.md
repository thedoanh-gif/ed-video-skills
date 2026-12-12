# Engine "ghép cảnh thực tế A/B roll" (duyệt 12/2026)

Mã dựng video **ghép cảnh quay thật có sẵn + lời mới**: A-roll chạy liền làm nền, B-roll hiện trong khối tròn theo từng câu, các bước thu nhỏ bay lên thành hàng chấm tròn, cảnh kết sáng toàn khung. Đọc chuẩn ở `references/ghep-canh-thuc-te.md` trước khi dùng.

Chỉ cần Python 3 và FFmpeg ≥ 6.0, không cần HyperFrames. Video mẫu: "Bữa ăn 5 sao", 32 giây, cắt từ video kênh TH true Milk.

## File
| File | Việc |
|---|---|
| `tach_canh.py` | Dò điểm cắt, làm bảng ảnh 2 khung mỗi cảnh (25% và 75%) để chọn cảnh sạch |
| `cat_canh.py` | Cắt cảnh đã chọn thành clip 1920×1080/30fps, làm chậm nếu cần; `--noi` nối clip thành A-roll |
| `dung_ab.py` | Dựng video hoàn chỉnh từ file cấu hình: A-roll, khối tròn, chấm bay lên, nhãn, phụ đề, cảnh kết, trộn giọng |
| `mau-bua-an-5-sao.json` | Cấu hình của video mẫu, chép ra rồi sửa |

## Cách dùng
1. Tải video gốc vào `<dự án>/nguon/goc.mp4` (`yt-dlp -f "bv*[height<=1080][ext=mp4]+ba[ext=m4a]/b" --merge-output-format mp4 --write-info-json -o "nguon/goc.%(ext)s" <link>`).
2. `python tach_canh.py nguon/goc.mp4 .` → xem `khung/bang-*.jpg` **và** `khung/bang-*-sau.jpg`, chọn cảnh sạch.
3. Ghi danh sách A-roll và B-roll (`ten giay-dau giay-cuoi [cham]`), chạy `cat_canh.py` cho từng danh sách; nối A-roll bằng `cat_canh.py --noi ab/aroll.mp4 ab/a/*.mp4`.
4. Viết `ab/kich-ban.txt`, mỗi dòng `số|câu phụ đề`. Tạo giọng (ElevenLabs cả bài một lần rồi cắt ở khoảng lặng, hoặc `tts_vi.py`), lưu `ab/<thư-mục-giọng>/<số>.mp3`.
5. Chép `mau-bua-an-5-sao.json` thành cấu hình của dự án, sửa nhãn, clip, khẩu hiệu kết, `total`.
6. `python dung_ab.py . cau-hinh.json` (~1,5 phút cho 32 giây trên Mac M-series). Chụp 8–12 khung kiểm tra rồi mới gửi.

## Thông số đã duyệt (đổi trong cấu hình nếu người dùng yêu cầu)
| Khóa | Mặc định | Ý nghĩa |
|---|---|---|
| `circle`, `circle_x`, `circle_y` | 600, 1080, 195 | Đường kính và góc trên trái khối tròn lớn |
| `dot`, `dot_gap`, `dot_y` | 120, 80, 34 | Chấm tròn của các bước trên đầu khung |
| `start`, `gap` | 0,6, 0,35 | Giây bắt đầu câu đầu, khoảng nghỉ giữa các câu |
| `total` | lời + 3 giây | Tổng thời lượng; giữ ≥ 3 giây sau câu cuối |
| `end_border` | `0x1F3A2A` | Màu viền chữ khẩu hiệu kết, lấy màu tối của cảnh kết |

## Ghi chú kỹ thuật
- Font: tự tìm DINRoundOT Bold (Series Kit `th-default/fonts/`, rồi font trong máy). Chỉ dùng **một** file font trong lệnh ffmpeg: trộn Bold với Medium làm vỡ chữ có dấu.
- Khối tròn: `geq` vẽ mặt nạ tròn + viền 8px theo bán kính đổi theo thời gian (mở từ tâm); bước bay lên dùng `scale=...:eval=frame` + `overlay` có `x,y` theo cùng hàm ease-out.
- Cảnh kết phủ lên trên lớp nền chuyển tối nên không bị tối; chấm tròn vẫn nằm trên cảnh kết.
- Trên Windows đặt `PYTHONUTF8=1` trước khi chạy.
