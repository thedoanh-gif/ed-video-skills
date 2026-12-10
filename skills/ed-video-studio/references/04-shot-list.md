# Bước 4: Storyboard, shot list và mời người duyệt xem kỹ

Mục tiêu: biến kịch bản thành một **timeline đủ chi tiết để dựng mà không phải đoán**, rồi **mời người duyệt xem kỹ storyboard** trước khi dựng thật. Mỗi cảnh chọn một khung có sẵn trong `blocks/` của Series Kit rồi điền nội dung và mốc giây. Đây là **điểm duyệt 2**: người dùng không cần biết dựng phim, chỉ cần nhìn ảnh từng cảnh cùng lời đọc. Nhịp chuyển động vẫn duyệt trên pilot thật ở bước 5.

## 1. Có mốc thời gian thật trước
- Đã có giọng đọc (file ghi âm hoặc ElevenLabs) → chạy `voice-to-srt.md` để có `audio/narration.words.json`. Mọi mốc thời gian đều **lấy từ giọng thật**.
- Chưa có giọng → ước lượng theo tốc độ đọc trong Series Kit (mặc định 180 từ/phút), đánh dấu `ƯỚC LƯỢNG` và căn lại khi có giọng. **Không render thật** khi các mốc còn là ước lượng.

## 2. Viết `shot-list.md` (mẫu: `assets/templates/shot-list.md`)
Mỗi dòng là một shot:

| Cột | Ý nghĩa |
|---|---|
| `id` | `c02-s05` (chương 2, shot 5) |
| `start–end` | giây, lấy theo từ đầu và từ cuối của câu tương ứng |
| `lời` | đoạn lời đọc trong shot |
| `khung` | tên khung trong `blocks/` (title-card, big-number, three-points, compare, process-steps, key-message, cta-outro) hoặc `MỚI: <mô tả>` nếu không khung nào hợp |
| `biến` | nội dung điền vào khung, đúng tên biến trong README của `blocks/` (vd `title`, `items`, `times`) |
| `trên màn hình` | chữ hiển thị (≤ 8 từ), icon, ảnh, số liệu |
| `motion` | phần tử nào vào/ra lúc nào, **neo vào từ khóa** ("số 30% đếm lên khi đọc tới *ba mươi phần trăm*") |
| `âm thanh` | SFX, nhạc lên/xuống |
| `asset` | file cần dùng, kèm trạng thái: có sẵn / cần vẽ / cần người dùng gửi |

### Spec cảnh: đủ 7 mục (quality-standards mục C)
Shot dùng khung có sẵn thì khung đã lo phần nền, bố cục, easing; chỉ cần điền biến và mốc giây. Shot `MỚI` thì phải đủ: **thời lượng · nền · bố cục và vị trí vật thể chính · thứ tự xuất hiện kèm mốc từ lời · kiểu chuyển động + easing · trọng tâm (sáng/lùi) · điều cấm**. Viết theo kiểu "Cách 2" (cụ thể, đo được), không viết "đẹp, hiện đại". Chuyển cảnh được mô tả bằng **logic thị giác** (con số phóng lớn, icon mở bung, góc máy lướt sang…).

### Luật nhịp
- Đổi trạng thái hình **trung bình 4–6 giây/lần, 8–10 lần/phút** (Style Bible mục 1). Khung không có người nói thì không đứng yên quá 10 giây.
- Chữ trên màn hình xuất hiện **cùng lúc hoặc trễ hơn 0,2 giây** so với lúc giọng nói tới ý đó, không được sớm hơn.
- Mỗi chương kết thúc bằng một nhịp "thở" 0,5–1 giây trước thẻ chuyển chương.
- Lời và chữ không lặp nguyên văn nhau: lời giải thích, chữ chốt từ khóa.

## 3. Mốc giây cho biến `times`
Mỗi khung có biến `times` (danh sách giây, tính từ đầu cảnh, ngăn bằng `|`). Lấy từ words.json: giây của từ khóa trừ giây bắt đầu cảnh. Ví dụ cảnh bắt đầu ở 42,0s, giọng đọc tới "thứ nhất" ở 43,1s, "thứ hai" ở 44,9s → `times` = `0.2|1.1|2.9`. Chữ hiện **cùng lúc hoặc trễ tối đa 0,2 giây** so với lời, không sớm hơn.

## 4. Danh sách việc người dùng cần làm
Cuối `shot-list.md` liệt kê mọi asset có trạng thái "cần người dùng gửi", ví dụ logo PNG nền trong suốt, ảnh sản phẩm, file giọng ElevenLabs của chương 3.

Nếu có asset "cần người dùng gửi" (logo, ảnh) mà chưa có, báo người dùng một lần, ngắn gọn, rồi tiếp tục phần không phụ thuộc vào asset đó. Không dừng chờ riêng asset, nhưng vẫn dừng ở duyệt storyboard (mục 5).

## 5. Storyboard: mời người duyệt xem kỹ (DUYỆT 2)
Storyboard là lần cuối người dùng nhìn toàn bộ cảnh trước khi dựng thật, và sửa ở đây rẻ hơn nhiều so với sửa sau. Vì vậy **không xin duyệt bằng một câu "ổn chưa?"**: phải mời họ xem kỹ và nói rõ cần soi gì.

1. **Dựng ảnh tĩnh từng shot** bằng khung của Series Kit và nội dung thật (cột `biến`), chụp ở giây đầy đủ nhất của shot: `<hf> snapshot --no-end --at <giây> -o storyboard/`. Đặt tên `storyboard/<id>.png`. Chưa cần giọng đọc hay nhạc. Shot loại `MỚI` chưa dựng được thì phác một ảnh tĩnh đơn giản và ghi "phác".
2. **Gửi gọn nhưng đủ:** một ảnh tổng (contact sheet) để nhìn cả video, các ảnh từng cảnh trong `storyboard/`, và một bảng ngắn (mã cảnh, giây, lời đọc, chữ trên màn hình, khung). Video dài thì gửi theo chương cho dễ xem.
3. **Mời xem kỹ bằng lời mời cụ thể**, ví dụ: "Đây là storyboard của video. Bạn xem kỹ giúp tôi trước khi dựng thật, vì sửa ở đây rẻ hơn nhiều so với sửa sau. Bạn soát giúp: (1) mỗi cảnh có đúng ý lời đọc không; (2) chữ trên màn hình đúng, đủ, không thừa; (3) số ý và thứ tự hợp lý chưa; (4) có cảnh nào thiếu, thừa hoặc lặp khung; (5) số liệu, tên riêng, tên chương trình đã đúng chưa. Cảnh nào muốn sửa thì ghi mã cảnh (ví dụ c02-s05) và nói sửa gì."
4. **Không bắt duyệt từng cảnh**, nhưng cũng không coi một chữ "ok" là đã xem kỹ: nếu người dùng trả lời quá ngắn ngay sau khi gửi, nhắc **một lần**, ngắn, rằng số liệu và tên riêng là chỗ dễ sót, rồi chờ họ xác nhận.
5. **Có góp ý thì sửa:** ghi vào `shot-list.md` và `storyboard-feedback.md` (cảnh nào đổi, đổi gì, vì sao, để rút bài học vào nhật ký Series Kit), dựng lại ảnh **chỉ những cảnh đã đổi**, gửi lại kèm lời mời xem kỹ các cảnh đó. Lặp đến khi người dùng nói đã xem kỹ và đồng ý.
6. **Phản biện khi cần:** thay đổi làm vỡ luật nhịp (cảnh đứng yên quá 10 giây, chữ quá 8 từ, hai cảnh liền cùng một khung) thì nói thẳng và đề xuất cách khác, để người dùng quyết.
7. **Đổi lời đọc** đã có giọng thì báo rõ phải tạo lại giọng của chương đó và căn lại mốc.
8. Chỉ sang bước 5 khi người dùng đã đồng ý storyboard.
