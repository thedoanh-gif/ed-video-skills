# Video ghép cảnh thực tế (cắt từ video có sẵn, A-roll + B-roll)

Dạng video dựng lại từ **cảnh quay thật đã có** (video YouTube của công ty, file quay sự kiện, kho B-roll), kèm **lời mới và nội dung mới**. Chuẩn này được duyệt ngày 12/12/2026 với video mẫu "Bữa ăn 5 sao" (32 giây, cắt từ video TH true Milk). Mã dựng: `assets/engines/ghep-canh-ab/`.

Người dùng chọn dạng này ở câu **2c. Hình chính → E** (`01-intake.md`). Từ lúc đó áp dụng **toàn bộ** nguyên tắc dưới đây ngay từ bản đầu, không đợi người dùng nhắc.

## 1. Nguồn và bản quyền
- Chỉ dùng video **của công ty hoặc được phép dùng**: kênh chính thức của tập đoàn, file quay nội bộ. Video của người khác thì hỏi quyền sử dụng trước khi tải; không tự tải video bất kỳ trên mạng.
- Tải bằng `yt-dlp` (bản ≤1080p, MP4) kèm `--write-info-json`. Đọc **tiêu đề và mô tả** của video gốc: đây là nguồn dữ kiện cho lời mới (ví dụ "12–16 loại nguyên liệu", "phối trộn tự động"). **Không bịa số liệu** ngoài nguồn.
- Logo kênh có sẵn trong cảnh (ví dụ logo TH góc phải) là logo của chính thương hiệu thì giữ được; logo của bên khác thì không dùng cảnh đó.
- Thư mục dự án: `nguon/` (video gốc, chỉ đọc), `khung/` (ảnh xét duyệt), `ab/` (clip A, B, giọng, preview), `scripts/`.

## 2. Tách cảnh và chọn cảnh sạch
Chạy `assets/engines/ghep-canh-ab/tach_canh.py nguon/goc.mp4 <thu-muc-du-an>`. Script dò điểm cắt (`scene > 0.3`), chụp **2 khung mỗi cảnh** (ở 25% và 75% thời lượng cảnh), ghép thành bảng ảnh có đánh số `#số giây-đầu–giây-cuối`.

**Xem cả hai khung của mỗi cảnh** trước khi chọn: chữ chèn hay hiệu ứng thường chỉ hiện ở nửa sau cảnh, và điểm cắt dò tự động có thể lệch (một "cảnh" có khi chứa hai cảnh).

Cảnh **sạch** phải đạt cả 5 điều:
1. Không có chữ chèn: lower-third, tên địa điểm, chú thích, ô chữ xanh.
2. Không có hiệu ứng chèn: kính râm, vương miện, sticker, khung vẽ.
3. **Không có người đang nói** khi lời được thay bằng giọng mới, vì khẩu hình sẽ không khớp. Người làm việc, đi lại, không mở miệng thì được.
4. Không có khung chuyển cảnh (wipe, mờ chồng) ở đầu hoặc cuối. Cắt lùi vào trong cảnh **0,1–0,15 giây** mỗi đầu; cảnh cuối video thì xem từng 0,1 giây gần điểm kết (ví dụ wipe bắt đầu ở 24,4s thì cắt ở 24,30s).
5. Không có màn hình phần mềm hay giấy tờ có thông tin nội bộ đọc được.

Ghi danh sách cảnh đã chọn vào `ab/danh-sach-canh.txt`: số cảnh, giây đầu, giây cuối, tên ngắn.

## 3. Cấu trúc A-roll + B-roll
- **A-roll**: một nền **chạy liền suốt video**. Không có cảnh đơn nào đủ dài thì nối **các cảnh cùng loại, cùng không gian** (ví dụ 11 cảnh chuồng bò) để người xem thấy như một cảnh dài. A-roll có zoom chậm (phóng 110%, trượt ngang theo sin), làm tối nhẹ (`brightness -0.06`). A-roll ngắn hơn video thì lặp lại (`-stream_loop -1`).
- **B-roll**: cảnh minh họa **hiện ra theo từng câu lời đọc**, mỗi câu một nhóm cảnh (1–2 clip, cắt hoặc làm chậm cho vừa câu).
- **Lời mới viết theo hành trình** (mở – các bước đánh số – kết), mỗi câu 3–6 giây, tổng 25–35 giây cho video 30 giây.
- Video ghép cảnh **thuần** (chỉ nối cảnh, không nền A-roll) là phương án phụ, chỉ làm khi người dùng chọn.

## 4. Khối tròn B-roll
- **Hình tròn, không vuông.** Đường kính **600px** trên khổ 1920×1080 (đã duyệt sau khi tăng 15% từ 520px), đặt lệch phải (`x=1080, y=195`), chừa bên trái cho nhãn.
- Viền trắng **8px** ngay trên mép tròn; mép tròn làm mềm 1,5px.
- **Hiện ra mở tròn từ tâm** (bán kính nở ra, chậm dần kiểu ease-out, 0,45 giây). Không trượt khung vuông, không bật nảy.
- Cảnh mở đầu (không phải bước) **thu tròn lại vào tâm** khi hết câu (0,35 giây).
- **Các bước 01, 02, 03, 04…**: hết câu thì khối tròn **thu nhỏ và bay lên** thành chấm tròn trên đầu khung (0,65 giây, ease-out), xếp thành **hàng chấm ở giữa phía trên**: đường kính 120px, cách nhau 80px, cách mép trên 34px, giữ hình cuối của clip. Dưới mỗi chấm có tên bước, cỡ 21px. Chấm giữ đến hết video, như bản đồ hành trình.
- Bước nào cũng phải có video B-roll; không để bước nào chỉ có chữ.

## 5. Chữ và độ tương phản
- **Font: DINRoundOT Bold (F1) cho mọi chữ** khi dựng bằng ffmpeg `drawtext`. Dùng hai độ đậm (Bold + Medium) trong cùng một lệnh ffmpeg thì chữ có dấu ở độ đậm thứ hai bị vỡ ô vuông, nên dùng một file font. Video ra ngoài công ty thì đổi font khác trong F2–F8 (font phải có đủ dấu tiếng Việt).
- Nhãn bên trái: số bước màu vàng đồng `F2C14E` cỡ 64 + tên bước trắng cỡ 66, thanh dọc vàng 8px bên trái, viền chữ đen 3px + bóng.
- **Nền chuyển tối** (gradient) phủ mép trái và phần dưới khung (`ab/gradient.png`) để chữ luôn đọc được trên cảnh sáng; không dùng hộp đen đặc.
- Phụ đề lời đọc: cỡ 40, viền 2px, dải nền đen 35% phía dưới. **Câu dài hơn 52 ký tự tự ngắt thành 2 dòng** ở dấu phẩy gần giữa câu, không có dấu phẩy phù hợp thì ngắt ở khoảng trắng gần giữa; không để một dòng chỉ có 1–2 từ.
- Luôn kiểm chữ có dấu trên **ảnh chụp từ video đã render**, không tin vào bản thử font riêng lẻ.

## 6. Cảnh kết
- **Hình sáng, toàn khung, không phủ đen, không mờ dần về đen.** Ví dụ: bò trên cánh đồng xanh.
- Câu kết (khẩu hiệu) chữ lớn cỡ 84, viền màu tối của chính cảnh (`1F3A2A` cho cảnh cỏ) 4px + bóng; phụ đề câu cuối bỏ dải nền đen, tăng viền lên 4px.
- **Giữ ít nhất 3 giây sau khi đọc xong câu cuối.** Cảnh nguồn không đủ dài thì nối 2–3 cảnh cùng chủ đề và làm chậm (nguồn 60fps: chậm 2× vẫn mượt; chậm hơn thì dùng `minterpolate mi_mode=blend`). Không đứng hình quá 1 giây.
- Khóa tổng thời lượng theo yêu cầu (ví dụ 32 giây): chỉnh `TOTAL` trong cấu hình, không cắt cụt câu cuối.

## 7. Giọng đọc
- Lời mới, **giọng AI**: không dùng tiếng gốc của video.
- **ElevenLabs** (khi người dùng chọn): tạo **cả kịch bản trong một lần** (giọng liền mạch, rẻ: 6 câu ≈ 207 credit), `generations_count=1`, mỗi câu một đoạn, cách nhau dòng trống. Viết tên riêng theo cách đọc: "TH" → "Tê Hát"; phụ đề vẫn ghi "TH". Tải file về, dò khoảng lặng (`silencedetect -38dB, 0.3s`), cắt ở giữa mỗi khoảng lặng, bỏ lặng đầu và cuối từng câu.
- Người dùng gọi tên giọng (ví dụ "giọng Hòn Đá Nhỏ") thì tìm đúng tên trong `creative_list_voices`. Tạo xong cho nghe; người dùng chọn giọng nào thì giọng đó làm bản final, giọng còn lại để bản dự phòng.
- **edge-tts** có lúc nghẽn: chạy từng câu với `timeout`, `< /dev/null`, thử lại tối đa vài lần ở nền; vẫn lỗi thì báo và đề xuất ElevenLabs, không để người dùng chờ lâu không tin.
- Âm lượng chuẩn hóa `loudnorm I=-16`. Nhạc nền: hỏi theo `01-intake.md`; chưa có thì nói rõ là video chưa có nhạc.

## 8. Cách làm việc với người dùng
- **Báo tiến độ ngắn** sau mỗi bước dài (tải, tách cảnh, tạo giọng, render). Người dùng hỏi "lâu thế" thì nói nguyên nhân và chuyển phương án nhanh hơn ngay.
- **Dựng nền trong lúc chờ**: cắt clip, viết script dựng song song với lúc tạo giọng.
- Mỗi lần render xong: chụp 6–12 khung ở các mốc quan trọng (mở, giữa từng bước, lúc bay lên, kết) ghép thành bảng, **tự xem trước khi gửi**: chữ có dấu, chữ tràn, khung chuyển cảnh lạ, chấm tròn đè chữ.
- Nhận góp ý thì sửa đúng ý, giữ nguyên phần đã ổn, render lại cả bản.
- Bàn giao: `Ten-video_FINAL_<thời-lượng>.mp4` + bản dự phòng (giọng khác) + đường dẫn đầy đủ của thư mục.

## 9. Lỗi ffmpeg hay gặp
- Vòng `while read` có ffmpeg bên trong: thêm `-nostdin`, không thì ffmpeg ăn mất dòng của vòng lặp.
- `-filter_complex` xong phải `-map "[v]"` (nhãn đầu ra), không `-map 0:v`, nếu không chữ không lên hình.
- `Fontconfig error: Cannot load default config file` vô hại khi dùng `fontfile=` đường dẫn đầy đủ.
- Hiệu ứng co giãn theo thời gian: `scale=w='…t…':h='…':eval=frame` chạy được trên ffmpeg 6.0; overlay theo sau nhận được khung đổi kích thước.
- Hình tròn: `crop=ih:ih,scale=D:D,format=rgba,geq=…` với kênh `a` theo `hypot(X-W/2,Y-H/2)`; làm `geq` **trước** `tpad` để không tính lại trên khung đứng hình.
