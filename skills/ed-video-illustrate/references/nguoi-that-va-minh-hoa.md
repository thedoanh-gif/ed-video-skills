# Video người thật + minh họa: chuẩn đã được duyệt (bản 1.6)

Rút ra từ video "Quy trình đào tạo" (12/2026). Người dùng chê bản đầu là "chỉ có hộp chữ", bản thứ hai "hình đơn điệu, chuyển động giật, cắt rơi chữ". Bản thứ ba được duyệt sau khi học lại video mẫu **từng khung** (Nhật Anh AI, "Vibe Coding với Claude cho người mới bắt đầu", https://www.youtube.com/watch?v=4Qi-tKKEWVk). Mã dựng mẫu: `ed-video-studio/assets/engines/nguoi-that-v3/`.

Tiêu chuẩn của cảnh người nói và ba cách A, B, C: `canh-1-nguoi-noi.md`. File này là **cách dựng**: cỡ khung, chuyển động, bộ hình, cắt tiếng.

## 1. Học video mẫu đúng cách
- **Tải video về và xem 5–8 khung/giây** ở vài đoạn chuyển cảnh (`yt-dlp`, chọn mã hóa H.264 `vcodec^=avc1` vì máy Mac không giải được AV1; video dài thì chỉ tải `--download-sections "*0-900"`). Hỏi người dùng trước khi tải.
- Ảnh tĩnh rải rác (1 khung/30 giây) chỉ cho thấy bố cục, **không** cho thấy chuyển động. Bản 2 hỏng vì đoán chuyển động từ ảnh tĩnh.
- Ghi bài học vào `style-notes-video-mau.md` trong thư mục dự án.

## 2. Ba kiểu khung, xen kẽ theo đoạn lớn
| Kiểu | Khi nào | Bố cục |
|---|---|---|
| Người toàn khung | Mở đầu, đoạn liệt kê ngắn, đoạn kết | Người to giữa khung; 1–4 thẻ nhỏ (~370px) hiện ở **hai bên** (góc trên trái/phải, giữa trái/phải) chỗ tường trống |
| Người một bên + hình một bên | Ý cần giải thích kèm người nói | Khung người bo góc chiếm ~36% bề ngang (688×752, cách lề 60px), đổi bên trái/phải theo đoạn; hình ở nửa còn lại |
| Minh họa toàn khung (B-roll) | Mỗi bước của quy trình, đoạn 10–30 giây | Không có người; tiêu đề nhỏ góc trên trái + nhãn bước; bản đồ hành trình ở chân khung |

- Người dùng đã chốt: khung người một bên **nhỏ hơn 20%** so với nửa khung (không lấy cả nửa màn hình).
- Đổi kiểu bằng cách **co giãn khung người** (`clip-path: inset(... round 26px)` + dịch/thu video), 1 giây, `power3.inOut`. Không cắt thẳng khi đổi kiểu khung. Cắt thẳng giữa các cảnh quay thật thì được (`chuyen-canh.md` mục 8).
- Đặt điểm cắt tiếng (mục 5) vào lúc đang ở B-roll hoặc lúc đổi kiểu khung để giấu bước nhảy hình.

## 3. Chuyển động: liền mạch, tiết chế
- **Trong cùng một ý: không cắt cảnh, không làm mờ cả cảnh.** Vật cũ thoát (mờ + trượt 14–20px, 0.45s, `power2.in`), vật mới vào ở chỗ trống.
- Vật vào: mờ dần + trượt 20–40px (hoặc phóng từ 0.6 cho chấm tròn), 0.5–0.65s, `power3.out`. **Không** `bounce`, `elastic`, rung, nhún nhảy lặp (`yoyo`) — đây là nguồn cảm giác giật.
- Tiêu đề lớn ở giữa **thu nhỏ và trượt lên góc trên trái** thành tiêu đề phụ; bản đồ ở giữa **trượt xuống chân khung** và ở lại suốt các đoạn B-roll.
- Chữ trong ô thoại **gõ dần**: `clip-path: inset(0 100% 0 0)` → `inset(0 0 0 0)` với `ease: steps(số ký tự)`.
- Mũi tên, vòng khoanh, gạch chân **vẽ dần** (`pathLength="1"`, `stroke-dashoffset` 1→0). Đặt `opacity:0` cho tới lúc vẽ để đầu nét tròn không lộ chấm.
- Sau khi vào thì **đứng yên**; chỉ thêm vật mới theo lời.
- Mốc giờ: nhận dạng giọng (faster-whisper) thường báo **sớm 0,2–0,4 giây** sau khoảng lặng. Cộng `LAG = 0.2` cho mọi mốc hình.

## 4. Hình minh họa
**Chọn bộ theo `hinh-minh-hoa.md` mục 7,** không mặc định Notion Line Art nữa (người dùng muốn hình sinh động, hiện đại hơn, 2026-12-26). Phần dưới áp dụng khi đã chọn Notion Line Art.
- Một bộ duy nhất cho cả video: **Notion Line Art** (nét mực đen, mảng trắng/đen, rất gần video mẫu). Tìm bằng `search_illustrations(style="notion-line-art")`, tải `get_illustration_png_url(size="standard")`: miễn phí, **không đóng dấu**, ~450px.
- Cỡ hình đặt theo độ dày nét chung (`hinh-minh-hoa.md`), không theo một chiều cao cố định. Ảnh ~450px phóng quá 1,5 lần sẽ mờ: lấy bản lớn hoặc SVG, không có thì đặt nhỏ lại và hạ mức nét của cả video.
- Tìm bằng 1–2 từ tiếng Anh mô tả cảnh: `grocery shopping`, `confused`, `online course`, `certificate`, `calendar planning`, `teacher`, `discussion colleagues`, `checklist`, `laptop worker`, `stairs flag`.
- Thẻ, nhãn, danh sách, bản đồ, lịch tuần, vòng Thử–Sai–Sửa, xoắn ốc… **vẽ bằng HTML/SVG** cùng nét với hình minh họa (thường 5–7px, màu mực, bo 14px, bóng phẳng nhẹ). Không vẽ người bằng code.
- Màu: nền giấy `#F5F0E4`, mực `#1F2433`, cam đất `#D9643A`, navy `#23314F` (nhãn băng keo chữ mono), mint `#CFE8DA`, xanh chữ tay `#2B59C3`.

## 5. Cắt tiếng không rơi chữ
- **Không** đặt điểm cắt theo mốc từ của nhận dạng giọng: mốc lệch vài trăm mili-giây, cắt vào giữa từ ("ở đâ|u", "thẳng thắ|n").
- Dùng `ed-video-studio/scripts/snap_cuts.py`: đo năng lượng tiếng, dời mỗi điểm cắt vào khoảng lặng gần nhất, giữ ~0,25 giây hơi ngắt mỗi bên, rồi cắt hình + tiếng (fade 40ms).
- Câu không có khoảng lặng ở chỗ muốn cắt (nói liền) thì **giữ cả câu** hoặc cắt cả câu, không cắt nửa câu.
- Sau khi cắt, cho nhận dạng giọng nghe lại ±4 giây quanh mỗi chỗ nối (`--verify`) để chắc không mất chữ.

## 6. Quy trình làm (đã chạy được)
1. Tải và xem video mẫu từng khung → ghi bài học.
2. Sửa điểm cắt bằng `snap_cuts.py`, kiểm lại bằng nhận dạng giọng.
3. Chọn bộ Icons8, tải hình cho 40 giây đầu.
4. Dựng thử 40–45 giây (đủ cả 3 kiểu khung) → gửi duyệt.
5. Duyệt xong mới tải hình phần còn lại và dựng cả video. `<hf> check` (`<hf>`: bản ghim, xem `ed-video-studio/SKILL.md`) (0 lỗi) + `snapshot --at ...` 25–30 khung để soát chồng lấn; xem thêm 10 khung/giây ở 2–3 chỗ chuyển cảnh trên bản render để kiểm độ mượt.
6. Đóng gói bản xem: MP4 nén (`crf 24`, `+faststart`), phụ đề SRT rời, file ghi chú có mục lục theo phút:giây.

## 7. Lỗi đã gặp, đừng lặp lại
- Hộp chữ hiện theo lời thay cho cảnh → bị chê "chỉ đổi hình thức".
- Nhân vật hoạt hình vẽ bằng code, màu đậm, viền dày → "đơn điệu", trẻ con so với video mẫu.
- Nảy/rung/nhún liên tục, đổi khung người nói bằng cắt cứng → "giật".
- Hình chiếm cả khung, người nói chỉ là ô nhỏ suốt video → thiếu cảnh toàn người.
- Phần tử quên lệnh thoát, còn treo sang cảnh sau (kiểm bằng `check`: chữ còn trên màn hình ở mốc lạ).
- Tiêu đề lớn và tiêu đề góc hiện chồng nhau khi thu nhỏ: cho tiêu đề lớn mờ hết trước khi tiêu đề góc hiện.
