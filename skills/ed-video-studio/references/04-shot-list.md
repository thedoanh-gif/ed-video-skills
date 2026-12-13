# Bước 3: Storyboard, shot list và trang storyboard.html

Mục tiêu: biến kịch bản thành một **timeline đủ chi tiết để dựng mà không phải đoán**, rồi đưa người duyệt **một trang `storyboard.html` đầy đủ** để xem trước khi tạo giọng và dựng thật. Mỗi cảnh chọn một khung có sẵn trong `blocks/` của Series Kit rồi điền nội dung và mốc giây. Đây là **điểm duyệt 2**: người dùng không cần biết dựng phim, chỉ cần nhìn ảnh từng cảnh cùng lời đọc. Nhịp chuyển động vẫn duyệt trên pilot thật ở bước 5.

## 1. Mốc thời gian: ước lượng trước, căn lại sau
- **Mặc định (chưa có giọng):** storyboard làm ngay sau khi duyệt kịch bản, giọng đọc chỉ tạo sau khi storyboard được duyệt (bước 4). Ước lượng mốc theo tốc độ đọc trong Series Kit (mặc định 180 từ/phút): giây của một từ ≈ số thứ tự của từ trong chương × 60 / tốc độ, cộng thêm 0,4 giây ở mỗi dấu chấm. Ghi `Nguồn thời gian: ƯỚC LƯỢNG` ở đầu `shot-list.md`.
- **Giọng có sẵn** (người nói trong file quay, hoặc người dùng đã gửi file ghi âm): chạy `voice-to-srt.md` để có `audio/narration.words.json` và lấy mốc thật ngay.
- **Không dựng pilot, không render thật** khi các mốc còn là ước lượng. Ảnh tĩnh của storyboard thì không cần mốc thật.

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
Mỗi khung có biến `times` (danh sách giây, tính từ đầu cảnh, ngăn bằng `|`). Lấy từ words.json (khi còn ước lượng thì lấy từ mốc ước lượng ở mục 1): giây của từ khóa trừ giây bắt đầu cảnh. Ví dụ cảnh bắt đầu ở 42,0s, giọng đọc tới "thứ nhất" ở 43,1s, "thứ hai" ở 44,9s → `times` = `0.2|1.1|2.9`. Chữ hiện **cùng lúc hoặc trễ tối đa 0,2 giây** so với lời, không sớm hơn.

## 4. Danh sách việc người dùng cần làm
Cuối `shot-list.md` liệt kê mọi asset có trạng thái "cần người dùng gửi", ví dụ logo PNG nền trong suốt, ảnh sản phẩm, file giọng ElevenLabs của chương 3.

Nếu có asset "cần người dùng gửi" (logo, ảnh) mà chưa có, báo người dùng một lần, ngắn gọn, rồi tiếp tục phần không phụ thuộc vào asset đó. Không dừng chờ riêng asset, nhưng vẫn dừng ở duyệt storyboard (mục 5).

## 5. Storyboard: đưa trang storyboard.html đầy đủ (DUYỆT 2)
Sửa ở storyboard rẻ hơn nhiều so với sửa sau khi dựng, nên người duyệt cần thấy **đủ mọi cảnh trong một trang**. Không bắt duyệt từng cảnh.

1. **Dựng ảnh tĩnh từng shot** bằng khung của Series Kit và nội dung thật (cột `biến`), chụp ở giây đầy đủ nhất của shot: `<hf> snapshot --no-end --at <giây> -o storyboard/`. Đặt tên `storyboard/<id>.png` (ví dụ `c02-s05.png`). Chưa cần giọng đọc hay nhạc. Shot loại `MỚI` chưa dựng được thì phác một ảnh tĩnh đơn giản; cảnh không có ảnh vẫn hiện trong trang, ghi "chưa có ảnh".
2. **Tạo trang xem:** `<python> <skill>/scripts/make_storyboard.py <thu-muc-du-an>` → `storyboard.html`. Một file đứng một mình (ảnh nhúng sẵn), mở bằng trình duyệt, không cần mạng. Mỗi cảnh một thẻ: ảnh, mã cảnh, giây, lời đọc, chữ trên màn hình, chuyển động, khung, âm thanh, asset. Đầu trang có mục lục theo chương và 5 điểm nên soát (lời đọc, chữ trên màn hình, số ý và thứ tự, cảnh thiếu hoặc thừa, số liệu và tên riêng).
3. **Gửi file kèm một lời nhắn ngắn:** "Đây là storyboard đầy đủ để bạn xem; cảnh nào cần sửa thì ghi mã cảnh (ví dụ c02-s05) và nói sửa gì." Có công cụ gửi file thì gửi file, không thì đưa đường dẫn. Mở sẵn trang cho người dùng nếu máy cho phép.
4. **Người duyệt đã ok thì đi tiếp**, không hỏi thêm hay nhắc lại.
5. **Có góp ý thì sửa:** cập nhật `shot-list.md`, dựng lại ảnh những cảnh đã đổi, chạy lại `make_storyboard.py`, gửi trang mới. Ghi cảnh nào đổi và vì sao vào `storyboard-feedback.md` để rút bài học vào nhật ký Series Kit.
6. **Phản biện khi cần:** thay đổi làm vỡ luật nhịp (cảnh đứng yên quá 10 giây, chữ quá 8 từ, hai cảnh liền cùng một khung) thì nói thẳng và đề xuất cách khác, để người dùng quyết.
7. **Đổi lời đọc** khi giọng đã có sẵn (file quay, file ghi âm) thì báo rõ phải tạo lại hoặc thu lại giọng của chương đó.
8. Chỉ sang bước 4 (tạo giọng) khi người dùng đã ok storyboard. Lời đọc đã duyệt trong storyboard là bản dùng để tạo giọng: cập nhật `script-voice.txt` và `script-display.txt` nếu lời có đổi trong lúc sửa storyboard.

## 6. Sau khi có giọng: căn lại mốc (bước 4)
1. Tạo hoặc lấy giọng theo `voice-to-srt.md` / `audio-sources.md` → `audio/*.words.json`.
2. Tính lại cột `start–end` và biến `times` của mọi shot từ words.json (mục 3), đổi dòng đầu thành `Nguồn thời gian: audio/narration.words.json`.
3. Nội dung cảnh đã duyệt giữ nguyên, không cần duyệt lại storyboard. Chỉ báo người dùng khi tổng thời lượng lệch quá 15% so với ước lượng, hoặc một cảnh dài quá 10 giây phải tách thêm cảnh.
4. Xong thì sang bước 5 (pilot).
