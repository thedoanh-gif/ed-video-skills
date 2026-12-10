# Bước 4: Storyboard, shot list và duyệt từng cảnh cùng người dùng

Mục tiêu: biến kịch bản thành một **timeline đủ chi tiết để dựng mà không phải đoán**, rồi **cùng người dùng chỉnh từng cảnh** trước khi dựng thật. Mỗi cảnh chọn một khung có sẵn trong `blocks/` của Series Kit rồi điền nội dung và mốc giây. Đây là **điểm duyệt 2 (storyboard từng cảnh)**: người dùng không cần biết dựng phim, chỉ cần nhìn ảnh từng cảnh cùng lời đọc và nói cảnh này giữ, sửa, bỏ hay thêm. Nhịp chuyển động vẫn duyệt trên pilot thật ở bước 5.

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

## 5. Storyboard: ảnh từng cảnh và vòng chỉnh (DUYỆT 2)
Người dùng càng tham gia kỹ ở đây, bản dựng càng ít phải làm lại. Mặc định là **duyệt từng cảnh**.

1. **Dựng ảnh tĩnh từng shot** bằng khung của Series Kit và nội dung thật (cột `biến`), chụp ở giây đầy đủ nhất của shot: `<hf> snapshot --no-end --at <giây> -o storyboard/`. Đặt tên `storyboard/<id>.png`. Chưa cần giọng đọc hay nhạc. Shot loại `MỚI` chưa dựng được thì phác một ảnh tĩnh đơn giản và ghi "phác".
2. **Gửi theo từng chương**, không đổ cả video một lần. Mỗi cảnh một thẻ gồm: ảnh, `id` và khoảng giây, lời đọc, chữ trên màn hình, khung đang dùng, và **một câu motion nói bằng lời thường** ("số 30% đếm lên khi đọc tới *ba mươi phần trăm*"). Cuối thẻ ghi sẵn lựa chọn: **Giữ · Sửa (nói sửa gì) · Bỏ · Thêm cảnh trước/sau · Đổi khung**.
3. **Người dùng chỉnh được:** chữ trên màn hình, số ý và thứ tự, khung cảnh, màu nhấn, icon hay ảnh, độ dài, từ khóa neo, gộp hoặc tách cảnh. Đổi **lời đọc** đã có giọng thì báo rõ phải tạo lại giọng của chương đó và căn lại mốc.
4. **Ghi lại ngay sau mỗi vòng:** cập nhật `shot-list.md` (cột `duyệt` ☐ → ☑), ghi `storyboard-feedback.md` (cảnh nào đổi, đổi gì, vì sao) để rút bài học vào nhật ký Series Kit. Gửi lại **chỉ những cảnh đã đổi**. Không giới hạn số vòng; chốt xong chương nào thì sang chương sau.
5. **Phản biện khi cần:** thay đổi làm vỡ luật nhịp (cảnh đứng yên quá 10 giây, chữ quá 8 từ, hai cảnh liền cùng một khung) thì nói thẳng và đề xuất cách khác, để người dùng quyết.
6. **Muốn nhanh:** người dùng nói "duyệt cả loạt" thì gửi một ảnh tổng (contact sheet) cùng 3–5 cảnh đinh, ghi chú "duyệt cả loạt" vào `PROGRESS.md`.
7. Chỉ sang bước 5 khi mọi cảnh đã ☑ (hoặc người dùng đã duyệt cả loạt).
