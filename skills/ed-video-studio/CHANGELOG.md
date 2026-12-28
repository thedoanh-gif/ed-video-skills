# Nhật ký cập nhật ED_Video Studio

Mỗi bản một mục, bản mới nhất ở trên. Dòng tiêu đề viết đúng dạng `## số bản · ngày · tên ngắn`: trang hướng dẫn và `cap-nhat.py` đọc từ đây.

## 2.0 · 28/12/2026 · Storyboard theo loại cảnh
- **Tiêu chuẩn gắn với từng cảnh**, không gắn với cả video. Năm loại cảnh: người nói, nhân vật tương tác, bối cảnh, màn hình và tài liệu, đồ họa giải thích. Mỗi cảnh ghi thêm quay thật, 2D hay 3D.
- Viết lại `ed-video-illustrate` thành skill **storyboard**; bước 3 gọi skill này trước khi ghi shot list. Lời người nói có ba cách biểu diễn: hình chèn cùng khung, màn riêng, nhân vật diễn lại.
- Thêm bảng quy ước hình, bản đồ nhịp, màn mốc, chuyển cảnh theo quan hệ hai ý, tiêu chuẩn video dọc và 3D.
- **ED tự chọn bộ hình** theo tiêu chuẩn icon rồi hoàn thiện luôn. Bạn nói trước hoặc bảo đổi sau đều được. Mặc định dùng hình miễn phí của Icons8 và ghi nguồn; không mặc định Notion Line Art nữa. Nguyên tắc: khóa kiểu vẽ, đổi điều hình đang làm.
- Thêm **16 ký hiệu dùng chung**, ba kiểu nét (`ed-video-illustrate/assets/ky-hieu/`): mũi tên, khoanh, gạch chân, đúng, sai... Đề xuất luôn trên storyboard.
- **Đủ thời gian để xem:** mốc tạm mỗi thứ cần hiểu 1 giây; shot list có cột `cần xem`, `make_storyboard.py` báo cảnh quá dày.
- Thêm `dong_bo_hinh.py`: đưa hình nét đen về một màu mực và tính cỡ đặt để nét dày bằng nhau.
- Trang `storyboard.html` hiện bảng quy ước, bảng hình, bảng ký hiệu, bản đồ nhịp; hỗ trợ khổ dọc khi ghi `Khổ: 9:16`. Shot list cũ vẫn dùng được.
- Bỏ luật trái nhau: không nảy ở mọi chỗ; đồ họa không đứng yên hoàn toàn quá 3 giây và không quá 10 giây thiếu điều mới; cho cắt thẳng với cảnh quay thật, chuỗi hành động, hai ý đối lập.
- Rubric review chấm theo loại cảnh, tổng 100 điểm. Điểm bản cũ không so trực tiếp được.
- **Chỉnh cho Claude Opus 5.6:** làm liền mạch giữa các điểm duyệt, yêu cầu hình chỉn chu trước khi gửi, số tính bằng lệnh, lệnh lâu thì chạy nền. Mọi chỗ gọi HyperFrames dùng bản đã ghim; hai file hướng dẫn cũ được ghi rõ là không dùng.
- Không đổi: cách viết kịch bản. Chưa chạy trọn trên một video thật; các mốc số là mốc tạm.

## 1.9 · 13/12/2026 · Duyệt storyboard trước khi tạo giọng
- Đổi thứ tự: duyệt kịch bản → **làm và duyệt storyboard (bước 3, DUYỆT 2)** → mới tạo giọng đọc (bước 4). Sửa lời hay thêm bớt cảnh ở storyboard không phải tạo lại giọng (ElevenLabs tốn credit).
- Storyboard dùng mốc giây ước lượng theo tốc độ đọc (mặc định 180 từ/phút). Có giọng rồi thì căn lại mọi mốc theo giọng thật trước khi dựng bản thử; không dựng khi mốc còn là ước lượng. Video có giọng sẵn trong file quay thì lấy mốc thật ngay.
- Sửa theo: `SKILL.md`, `04-shot-list.md` (thêm mục 6 căn lại mốc), `05-pilot.md`, `quality-standards.md`, mẫu `progress.md` và `shot-list.md`, skill `ed-video-script` và `ed-video-illustrate`.
- Trang hướng dẫn: thêm thẻ phong cách P7 TH Pure (có từ bản 1.7), quy trình 4 lần duyệt theo thứ tự mới.

## 1.8 · 12/12/2026 · Video ghép cảnh thực tế (A-roll + B-roll)
- Dạng video mới **ghép cảnh thực tế**: cắt cảnh từ video có sẵn của công ty, thêm lời mới. A-roll chạy liền làm nền, B-roll hiện trong khối tròn mở từ tâm theo từng câu; các bước thu nhỏ bay lên thành hàng chấm tròn trên đầu khung; cảnh kết sáng toàn khung, không phủ đen.
- Nguyên tắc chọn cảnh sạch: bỏ cảnh có chữ chèn, hiệu ứng, người đang nói, khung chuyển cảnh; xem 2 khung mỗi cảnh.
- Mã dựng `ghep-canh-ab`: `tach_canh.py` (bảng ảnh chọn cảnh), `cat_canh.py` (cắt, làm chậm, nối), `dung_ab.py` (dựng từ file cấu hình). Chỉ cần Python và FFmpeg.
- Giọng ElevenLabs: tạo cả bài một lần rồi cắt theo khoảng lặng; chữ dùng DINRoundOT Bold, phụ đề câu dài tự ngắt 2 dòng.
- Câu hỏi "Hình chính" có thêm lựa chọn E (ghép cảnh thực tế).

## 1.7 · 10/12/2026 · Màu P7 TH Pure, trang storyboard.html
- Thêm phong cách **P7 TH Pure**: màu thuần thương hiệu TH lấy từ file EB Trình chiếu (xanh 00377B, vàng đồng 9B7734, xanh nhạt 88CCF0), có giao diện cho 7 khung dựng sẵn. Tổng 8 phong cách.
- Bước Storyboard thành điểm duyệt riêng (DUYỆT 2): AI đưa **một trang `storyboard.html` đầy đủ** (ảnh từng cảnh, lời đọc, chữ trên màn hình, chuyển động) để người duyệt xem; đã ok thì đi tiếp. Thêm công cụ `make_storyboard.py` tạo trang này từ `shot-list.md`. Quy trình có 4 điểm duyệt (chế độ Kỹ: 6).

## 1.6 · 03/12/2026 · Video người thật + minh họa
- Chuẩn mới cho video có người nói trước camera: xen kẽ người toàn khung, người một bên + hình một bên, minh họa toàn khung; chuyển cảnh liền mạch, không giật.
- Minh họa dùng một bộ Icons8 cùng phong cách (mặc định Notion Line Art, bản miễn phí không đóng dấu).
- Công cụ `snap_cuts.py`: cắt đoạn thừa đúng khoảng lặng, không còn rơi chữ, có kiểm lại bằng nhận dạng giọng.
- Thêm mã dựng mẫu `nguoi-that-v3` và hướng dẫn học video mẫu từng khung.

## 1.5 · 26/11/2026 · Tự cài phần còn thiếu
- Đầu mỗi phiên làm video, skill kiểm tra máy và tự cài thư viện Python còn thiếu, trong đó có giọng đọc AI `edge-tts`.
- Thiếu Python, Node hoặc FFmpeg thì Claude hỏi một lần rồi cài giúp, không cần quyền admin.
- `doctor.py` có thêm tùy chọn `--fix`.

## 1.4 · 26/11/2026 · Cập nhật bằng một câu lệnh
- Trang hướng dẫn có thêm mục Cập nhật: ngày, nội dung thay đổi và câu lệnh để Claude tự cập nhật.
- Thêm công cụ `cap-nhat.py`: xem trước thay đổi, sao lưu file bị ghi đè, giữ nguyên font và file bạn tự thêm.

## 1.3 · 26/11/2026 · Tên mới, 7 phong cách, 8 font
- Đổi tên 5 skill thành `ed-video-…`.
- Khi bắt đầu video, chọn 1 trong 7 phong cách (TH BlueGold, P1 đến P6) và 1 trong 8 font tiếng Việt.
- Thêm hướng dẫn cài đặt không cần quyền admin và trang hướng dẫn trên web.
- Sửa lỗi khung hình bị đen khi cảnh dài hơn khung dựng sẵn.
