---
name: ed-video-studio
description: 'Làm video motion graphic chuẩn TH trên HyperFrames từ input đến MP4: video ~5 phút, người thật kèm minh họa, ghép cảnh thực tế từ video có sẵn (A-roll + B-roll), bản tin, đào tạo; giữ phong cách và giọng đồng nhất theo series.'
---

# ED_Video Studio

Skill điều phối (v2.0). Mục tiêu: người dùng chỉ cần đưa input và duyệt ở 4 điểm, còn lại agent làm, đồng thời mỗi video **giống các tập khác trong cùng series** về hình, nhịp và giọng.

## Khi bắt đầu: người dùng chọn phong cách và font
Áp dụng cho mọi video **chưa có Series Kit đã chốt**. Làm trước khi viết brief và kịch bản.

1. Đã ghi mã trong yêu cầu (ví dụ "Phong cách: P3. Font: F4", từ trang hướng dẫn) thì dùng luôn, **không hỏi lại**; chỉ nhắc nếu lựa chọn có giới hạn (xem bảng dưới).
2. Chưa ghi thì **gửi hai ảnh** `assets/styles/preview/chon-phong-cach.jpg` và `chon-font.jpg` (có công cụ gửi file thì gửi file, không thì đưa đường dẫn).
3. Hỏi **một mã phong cách và một mã font** bằng tin nhắn, kèm đề xuất theo nội dung và lý do một dòng. Danh sách có 8 phong cách và 8 font, nên không ép vào hộp chọn chỉ vài đáp án; nếu dùng hộp chọn thì ghi rõ "hoặc gõ mã khác trong ảnh".
4. Gom cùng lượt với giọng đọc, nhạc nền, logo (`references/01-intake.md`). Ghi mã đã chọn vào `brief.md` và Series Kit.

| Mã | Phong cách | Hợp với |
|---|---|---|
| TH | TH BlueGold (mặc định) | Chính sách, đào tạo, truyền thông chính thức |
| P1 | Năng lượng | Sự kiện, phong trào, kêu gọi tham gia |
| P2 | Tươi mát | Sức khỏe, phúc lợi, môi trường |
| P3 | Nắng sớm | Kỹ năng, mẹo làm việc, Coffee Monday |
| P4 | Kẹo ngọt | Văn hóa, gắn kết, ngày lễ |
| P5 | Dark Studio | Công nghệ, AI, hướng dẫn phần mềm, báo cáo số liệu |
| P6 | Nhiều màu | Giới thiệu, hướng dẫn vui, truyền thông trẻ |
| P7 | TH Pure (màu thuần thương hiệu theo EB) | Đào tạo, truyền thông nội bộ, bài cần đúng màu TH |

Font: **F1** DINRoundOT (mặc định, chỉ nội bộ) · **F2** Montserrat · **F3** Segoe UI · **F4** Roboto · **F5** Open Sans · **F6** Josefin Sans · **F7** Roboto Slab · **F8** Constantia. F3, F8 chỉ dựng được trên Windows. P1–P4, P6, P7 chưa dùng cho video dài và chỉ mới kiểm khổ 16:9.

Cách áp vào dự án: `<python> <skill>/assets/styles/tao_mau.py --ap-dung <ma> --font <ma> --hf <du-an>/hf`, rồi làm theo `assets/styles/README.md`.

## Trước khi bắt đầu

1. **Kiểm tra môi trường và tự cài phần còn thiếu**: đầu phiên chạy `<python> <skill>/scripts/doctor.py --fix` (thêm `--full` để kiểm cả HyperFrames và Chrome; cách sửa in ngay dưới mỗi lỗi). Script đọc phiên bản đã ghim trong `assets/kit.lock.json` và báo OK / CẢNH BÁO / LỖI cho Node, HyperFrames, FFmpeg, Python, edge-tts, mạng tới máy chủ giọng đọc, telemetry. `--fix` tự cài thư viện Python còn thiếu (edge-tts, pillow, numpy) cho riêng người dùng: không cần hỏi trước, nhưng báo một câu đã cài gì. Phần còn lại xử lý như sau, xong thì chạy lại doctor:
   - **HyperFrames, Chrome để render**: chạy `doctor.py --fix --full`, `npx` và HyperFrames tự tải. Chưa có skill `/hyperframes` thì chạy `<hf> skills`.
   - **Python, Node, FFmpeg** (không chạy được Python tức là thiếu Python): nói rõ thiếu gì và tải từ đâu, hỏi đồng ý **một lần**, rồi tự cài theo `CAI-DAT.md`.
   - **Không tải được** (môi trường đám mây, mạng bị chặn, chat trên web): không thử đi thử lại. Báo rõ lý do, vẫn làm được bước 1–2 (brief, kịch bản) và Voice→SRT nếu công cụ có sẵn, rồi nhắc người dùng mở Claude Code trên máy của mình để dựng.

   Chỉ cài thứ **còn thiếu**, không nâng hay hạ bản đang có, nhất là khi dự án đang làm dở. Còn LỖI thì chưa dựng video. Skill cần chạy **trên máy đã cài HyperFrames**.
2. **Máy công ty, không có quyền admin.** Không chạy lệnh nào cần quyền quản trị: không "Run as administrator", không `sudo`, không cài vào `Program Files`, không sửa PATH hệ thống (chỉ PATH của người dùng), không choco, không Docker. `doctor` của HyperFrames có thể gợi ý lệnh cần quyền admin (whisper-cpp, Docker): bỏ qua, đó là phần tùy chọn. Cách cài không cần admin: `CAI-DAT.md`.
3. **Đọc skill `/hyperframes` trước khi viết bất kỳ dòng HTML nào.** Luật render của HyperFrames thắng mọi hướng dẫn trong skill này nếu hai bên mâu thuẫn.
4. **Tìm thư mục làm việc `TH-Video/`** (thường nằm ở Desktop/Documents/OneDrive). Không thấy thì hỏi người dùng. Cấu trúc:
   ```
   TH-Video/
     01_library/          video mẫu + transcript (.vtt)
     02_style-bible/      STYLE-BIBLE.md (do ed-video-style-library tạo)
     03_series-kits/<series>/   series-kit.md, frame.md, fonts/, brand/ (logo), audio/, blocks/
     04_projects/yymmdd_ten-video/   mỗi video một thư mục
   ```
5. **Nạp chuẩn**: đọc `02_style-bible/STYLE-BIBLE.md` và Series Kit của series được chọn. Chưa có Series Kit thì dùng `assets/series-kits/th-default/` (có sẵn font DINRoundOT và 7 khung cảnh dựng sẵn), áp phong cách và font người dùng chọn (`assets/styles/`), cùng giọng, nhạc, rồi lưu thành kit mới. Người dùng chọn **P5 Dark Studio** thì dùng kit `dark-studio` (`03_series-kits/dark-studio/`, bản gốc ở `assets/series-kits/dark-studio/`): đã được duyệt hình, có sẵn bộ mã dựng trong `engine/`.

## Gọi HyperFrames (`<hf>`): luôn dùng bản đã ghim
Trong bộ skill này, `<hf>` nghĩa là `npx -y hyperframes@<phiên bản trong assets/kit.lock.json>`, hiện là **`npx -y hyperframes@0.9.84`**. Không gọi `npx hyperframes` trần: `npx` sẽ tự tải bản mới nhất và làm vỡ dự án đang làm dở (đã xảy ra: 0.9.59 → 0.9.84 giữa chừng). Muốn nâng phiên bản thì làm riêng: thử trên một dự án mẫu, chạy đủ cổng QC, rồi mới sửa `kit.lock.json`. Đặt biến môi trường người dùng `HYPERFRAMES_NO_TELEMETRY=1` (lệnh trong `CAI-DAT.md`) để tắt gửi dữ liệu sử dụng.

## Gọi Python (`<python>`)
Trong bộ skill này, `<python>` là lệnh Python 3 chạy được trên máy. Xác định một lần ở đầu phiên rồi dùng xuyên suốt:
- **macOS/Linux**: `python3`.
- **Windows**: thử lần lượt `py -3`, `python`, rồi `%LOCALAPPDATA%\Programs\Python\Python3*\python.exe` (gọi bằng đường dẫn đầy đủ; trong PowerShell đặt `&` phía trước). Không dùng `python3`: trên Windows thường không có. `python` báo "Python was not found" tức là lối tắt Microsoft Store, bỏ qua và thử lệnh kế tiếp. Chỉ nhận lệnh nào chạy `--version` ra Python 3.
- **Windows**: đặt `PYTHONUTF8=1` trước khi chạy script (PowerShell: `$env:PYTHONUTF8='1'`) để không lỗi chữ tiếng Việt.
- Cài thư viện bằng `<python> -m pip install ...`.

## Quy trình 8 bước, 4 điểm duyệt

Mỗi bước ghi kết quả thành file trong thư mục dự án, và cập nhật `PROGRESS.md` (mẫu `assets/templates/progress.md`) sau mỗi bước: đang ở bước nào, đã chốt gì, còn chờ gì. Nhờ vậy làm tiếp được ở phiên sau, và người khác đọc được. **[DUYỆT]** nghĩa là dừng lại, gửi kết quả, chờ người dùng đồng ý rồi mới đi tiếp.

| # | Bước | Đọc | File kết quả | Duyệt |
|---|---|---|---|---|
| 0 | Kiểm tra môi trường | `scripts/doctor.py` | (in ra màn hình) | — |
| 1 | Hỏi một lượt, viết brief | `references/01-intake.md` | `brief.md`, `PROGRESS.md` | — (duyệt chung ở bước 2) |
| 2 | Kịch bản, brief 5 dòng đặt ở đầu | gọi skill `ed-video-script` | `script.md`, `script-voice.txt`, `script-display.txt` | **[DUYỆT 1: brief + kịch bản]** |
| 3 | **Storyboard**: shot list (mốc giây ước lượng theo tốc độ đọc) + ảnh từng cảnh, gộp thành một trang `storyboard.html` đầy đủ để xem | gọi skill `ed-video-illustrate` (thiết kế cảnh), rồi `references/04-shot-list.md` (ghi và gửi duyệt) | `shot-list.md`, `storyboard/*.png`, **`storyboard.html`** | **[DUYỆT 2: xem storyboard]** |
| 4 | Giọng đọc → mốc từng từ, rồi căn lại mốc giây trong `shot-list.md` theo giọng thật | `references/voice-to-srt.md`, `references/04-shot-list.md` mục 6 | `audio/chXX.mp3`, `audio/*.words.json`, `shot-list.md` (mốc thật) | — |
| 5 | Pilot: dựng thật chương 1 (hoặc 30 giây đầu) | `references/05-pilot.md` | `renders/pilot.mp4` + `styleframes/*.png` | **[DUYỆT 3: hình + nhịp]** |
| 6 | Dựng các chương còn lại, qua cổng QC | `references/06-build.md`, `references/motion-rules.md`, `references/quality-standards.md` | `hf/`, `renders/chXX.mp4`, `build-log.md` | — |
| 7 | Review độc lập | gọi skill `ed-video-review` | `review/review-report.md` | — (phải đạt "Phải sửa = 0") |
| 8 | Hoàn thiện, xuất theo kênh, ghi bài học | `references/08-finalize.md` | `final/` + nhật ký Series Kit | **[DUYỆT 4: bản cuối]** |

Thư mục dự án: `04_projects/yymmdd_ten-video-khong-dau/`, ví dụ `261123_coffee-monday-tap-03/`.

**Vì sao có 4 điểm duyệt:** người dùng là CBNV, không phải đạo diễn, nên họ nhận xét tốt trên thứ nhìn được như thật. Storyboard là lần cuối họ nhìn toàn bộ cảnh (ảnh từng cảnh với nội dung thật, kèm lời đọc) trước khi tạo giọng và dựng, và sửa ở đây rẻ hơn nhiều: chưa tốn công tạo giọng, chưa phải căn lại thời gian. AI đưa **một trang `storyboard.html` đầy đủ** để xem, kèm một lời nhắn ngắn; người duyệt đã ok thì đi tiếp, không hỏi thêm. Nhịp chuyển động thì duyệt trên pilot thật (DUYỆT 3). Brief được duyệt chung với kịch bản vì sai brief sẽ lộ ra ngay ở phần tóm tắt kịch bản.

**Chế độ Kỹ** (khi người dùng nói "chế độ kỹ", hoặc là người quản kit, hoặc làm tập đầu của series mới): thêm **[DUYỆT brief]** riêng sau bước 1, và **[DUYỆT style frames]** (4–6 ảnh tĩnh, xem `05-pilot.md` mục 1) trước khi dựng pilot. Tổng 6 điểm duyệt.

**Chuẩn chất lượng gốc:** `references/quality-standards.md` (bóc từ video mẫu M1): 5 nguyên tắc motion, spec cảnh 7 mục, bí kíp xem lại, 5 lỗi AI hay mắc. Đọc file này **trước bước 3** và áp dụng đến hết quy trình.

**Thứ tự vàng: duyệt storyboard trước, tạo giọng sau, dựng theo giọng thật.** Storyboard (bước 3) dùng mốc giây ước lượng theo tốc độ đọc trong Series Kit (mặc định 180 từ/phút), đánh dấu `ƯỚC LƯỢNG`. Chỉ khi storyboard đã duyệt mới tạo hoặc lấy giọng đọc (bước 4): sửa lời, thêm bớt cảnh ở storyboard không phải tạo lại giọng (ElevenLabs tốn credit). Có giọng rồi thì căn lại mọi mốc theo giọng thật; **không dựng pilot hay render thật khi mốc còn là ước lượng**. Riêng video có giọng sẵn trong file quay (người thật nói trước camera) thì lấy mốc thật ngay từ bước 3.

**Tiêu chuẩn theo từng cảnh.** Mỗi cảnh thuộc một trong 5 loại (người nói, nhân vật tương tác, bối cảnh, màn hình và tài liệu, đồ họa giải thích) và một cách thể hiện (quay thật, 2D, 3D). Một video thường kết hợp nhiều loại. Tiêu chuẩn từng loại, nhịp, màn mốc, chuyển cảnh, video dọc: skill `ed-video-illustrate`.

**Cảnh đồ họa: dựng từ khung có sẵn, không viết từ trang trắng.** Series Kit có thư mục `blocks/` (7 khung: title-card, big-number, three-points, compare, process-steps, key-message, cta-outro). Cảnh đồ họa nào hợp khung thì chọn khung rồi điền nội dung và mốc giây. Chỉ viết cảnh mới khi không khung nào phù hợp, và ghi rõ đó là loại cảnh mới (có thể đưa vào kit sau khi được duyệt).

### Nguyên tắc khi đi qua các bước
- **Không nhảy bước.** Không làm storyboard khi kịch bản chưa duyệt, không tạo giọng khi storyboard chưa duyệt, không dựng pilot khi chưa có giọng thật và mốc chưa căn lại, không dựng các chương còn lại khi pilot chưa duyệt. Sửa ở bước sớm rẻ hơn rất nhiều.
- **Giữa hai điểm duyệt thì làm liền mạch.** Việc nhỏ, sửa lại được thì tự quyết, làm tiếp và báo sau; không dừng để hỏi thêm. Chỉ hỏi khi gặp thứ người dùng phải quyết (thiếu dữ kiện, tốn tiền, đổi điều đã duyệt, việc khó hoàn tác). Các điểm **[DUYỆT]** thì luôn dừng chờ.
- **Làm hình cho đẹp, không dừng ở mức đúng luật.** Storyboard, pilot và cảnh dựng mới phải chỉn chu như bản sẽ phát: bố cục có chủ đích, có lớp trước sau, chi tiết riêng của nội dung. Xem lại ảnh đã chụp và nâng các cảnh còn đơn giản, sơ sài trước khi gửi. Đẹp hơn không có nghĩa là thêm đồ: vẫn giữ một điểm nhìn và đủ thời gian để xem.
- **Số thì tính bằng lệnh, không ước chừng**: đếm số từ, quy ra thời lượng, cộng mốc giây, tính phần trăm.
- **Lệnh lâu (render, `check` cả video, tạo giọng cả bài)**: báo trước một câu, chạy nền nếu công cụ cho phép; khi đang sửa thì chỉ chạy đoạn vừa sửa, cuối cùng vẫn chạy đủ một lần.
- **Người dùng nói "làm luôn"**: vẫn giữ điểm duyệt **kịch bản**, **storyboard** (đưa `storyboard.html`) và **pilot**. Các điểm khác tự quyết và ghi giả định vào `brief.md`.
- **Hỏi phong cách trước khi viết**: với video chưa có Series Kit đã chốt, hỏi **phong cách (TH, P1–P7), font (F1–F8), giọng đọc, nhạc** rồi mới viết brief và kịch bản, kể cả khi yêu cầu chỉ có một câu. Không tự quyết thay bốn mục này.
- **Hỏi ít, hỏi đúng**: tối đa 3 câu một lượt (riêng lượt phong cách ở bước 1 gom thành một lượt chọn đáp án), ưu tiên câu hỏi chọn đáp án A/B/C. Series đã có kit thì không hỏi lại phần kỹ thuật (màu, giọng, nhạc).
- **Cho xem trên HyperFrames Studio**: mở màn hình xem trước ở điểm duyệt pilot và trước khi render bản cuối, không đợi người dùng hỏi (mục "Xem trước bằng HyperFrames Studio").
- **Nhạc nền giữ một mức** suốt video, không tự nhỏ đi khi có giọng đọc. Chỉ dùng kiểu tự hạ (`--duck`) khi người dùng yêu cầu.
- **Nói rõ thứ còn thiếu trước khi xin duyệt**: ví dụ người dùng chọn tự tải nhạc mà chưa gửi file thì nhắc ở pilot, và trước bản cuối đề xuất tạo nhạc AI. Không xin duyệt một bản thiếu thành phần mà không nói.
- **Phản biện**: input không ổn (nội dung quá nhiều cho 5 phút, ảnh mờ, giọng ồn, yêu cầu lệch Series Kit) thì nói thẳng, nêu lý do và đề xuất cách khác.
- **Một chương lỗi không dừng cả bài.** Giọng đọc lỗi ở chương nào thì thử lại chương đó (`tts_vi.py --only chXX`). Render lỗi ở chương nào thì sửa và render lại chương đó.
- **Tự sửa có giới hạn**: cổng QC hoặc review báo lỗi thì tự sửa tối đa **2 vòng**. Sau 2 vòng vẫn còn lỗi thì dừng, báo người dùng lỗi gì, ở đâu, đề xuất cách xử lý.
- **Làm tiếp dự án cũ**: đọc `PROGRESS.md` trước, rồi các file trong thư mục dự án. Giữ nguyên những quyết định đã duyệt.

## Video người thật + minh họa (file quay có người nói)
Chuẩn đã được duyệt ở bản 1.6, chi tiết trong `ed-video-illustrate/references/nguoi-that-va-minh-hoa.md`:
- **Cắt đoạn thừa bằng `scripts/snap_cuts.py`**: dời điểm cắt vào khoảng lặng thật rồi kiểm lại bằng nhận dạng giọng (`--verify`). Không cắt theo mốc từ của nhận dạng giọng (lệch 0,2–0,4 giây, hay cắt vào giữa từ). Câu nói liền không có chỗ lặng thì giữ cả câu.
- **Xen kẽ 3 kiểu khung** theo đoạn lớn: người toàn khung (thẻ nhỏ hai bên) · người một bên (khung bo góc ~688×752, đổi bên) + hình một bên · minh họa toàn khung với bản đồ hành trình ở chân khung. Đổi kiểu bằng cách co giãn khung người, không cắt cứng. Ba cách biểu diễn lời người nói (chèn cùng khung, màn riêng, nhân vật diễn lại): `ed-video-illustrate/references/canh-1-nguoi-noi.md`.
- **Hình**: một bộ Icons8 duy nhất, mặc định bản miễn phí, ED tự đánh giá và chọn theo tiêu chuẩn trong `ed-video-illustrate/references/hinh-minh-hoa.md`; thẻ, nhãn, lịch, sơ đồ vẽ bằng HTML/SVG cùng nét.
- **Mã mẫu**: `assets/engines/nguoi-that-v3/` (đọc README trong đó).
- Dựng thử 40–45 giây có đủ 3 kiểu khung rồi mới làm cả video; gửi bản xem đã nén + SRT + ghi chú mục lục theo phút:giây.

## Video ghép cảnh thực tế (cắt từ video có sẵn, A-roll + B-roll)
Người dùng chọn **Hình chính E** (`01-intake.md`), hoặc đưa link video của công ty và nhờ "cắt cảnh, ghép thành video mới". Chuẩn đã duyệt ở bản 1.8, chi tiết trong `references/ghep-canh-thuc-te.md`; **đọc hết file đó trước khi làm** và áp dụng ngay từ bản đầu:
- **Nguồn**: chỉ video của công ty hoặc được phép dùng; tải bằng `yt-dlp` kèm mô tả, lời mới chỉ dùng dữ kiện có trong nguồn.
- **Cảnh sạch**: tách cảnh bằng `assets/engines/ghep-canh-ab/tach_canh.py`, xem **2 khung mỗi cảnh**; bỏ cảnh có chữ chèn, hiệu ứng, người đang nói, khung chuyển cảnh; cắt lùi 0,1–0,15 giây mỗi đầu.
- **A-roll** chạy liền suốt video (nối các cảnh cùng không gian, zoom chậm, tối nhẹ). **B-roll** hiện trong **khối tròn 600px mở từ tâm**, viền trắng 8px, theo từng câu; **các bước 01–04 thu nhỏ bay lên thành hàng chấm tròn** trên đầu khung, có tên bước; bước nào cũng có video.
- **Chữ**: DINRoundOT Bold cho mọi chữ, nền chuyển tối mép trái và dưới, phụ đề câu dài tự ngắt 2 dòng cân nhau.
- **Cảnh kết**: hình sáng toàn khung (không phủ đen, không mờ về đen), giữ ≥ 3 giây sau câu cuối, đúng tổng thời lượng người dùng yêu cầu.
- **Giọng**: lời mới bằng giọng AI. ElevenLabs thì tạo cả bài một lần (`generations_count=1`), "TH" viết "Tê Hát", cắt câu ở khoảng lặng; người dùng gọi tên giọng thì tìm đúng tên.
- **Dựng**: `cat_canh.py` cắt clip → `dung_ab.py <du-an> <cau-hinh.json>` (mẫu `mau-bua-an-5-sao.json`), không cần HyperFrames. Mỗi lần render tự chụp 8–12 khung kiểm tra trước khi gửi.
- **Điểm duyệt rút gọn** cho video ≤ 60 giây: DUYỆT 1 kịch bản + danh sách cảnh (bảng ảnh cảnh đã chọn), DUYỆT 2 bản dựng đầu tiên, DUYỆT 3 bản final; báo tiến độ ngắn sau mỗi bước dài.

## Xem trước bằng HyperFrames Studio
`<hf> preview <du-an>/hf` mở Studio (cổng mặc định 3002): phát cả video, kéo timeline, nghe âm thanh đã trộn.
- Ứng dụng Claude có khung trình duyệt: khai báo trong `.claude/launch.json` rồi mở bằng công cụ preview. Trên Windows dùng `"runtimeExecutable": "npx.cmd"`, `"runtimeArgs": ["-y", "hyperframes@0.9.84", "preview", "<đường dẫn tuyệt đối tới hf>", "--port=3002", "--no-open", "--foreground"]`. Công cụ báo không thấy `launch.json` thì tạo file ở đúng thư mục nó nêu.
- Đưa người dùng đường dẫn `http://localhost:3002`, cách phát, và cách ghi mốc giây cần sửa.
- Dự án sinh `hf/` bằng script: **dặn người dùng không sửa trong Studio**, vì lần dựng sau ghi đè. Muốn sửa thì sửa dữ liệu hoặc mã dựng.

## Chế độ gọi riêng: Voice → SRT

Khi người dùng chỉ cần phụ đề, ví dụ "chuyển file ghi âm này thành SRT" hay "làm phụ đề cho video workshop", thì đọc `references/voice-to-srt.md` và chỉ làm đúng việc đó.

## Giới hạn cần nói rõ với người dùng
- TTS có sẵn của HyperFrames **không có tiếng Việt**. Giọng tiếng Việt lấy từ file quay, file ghi âm, ElevenLabs, hoặc giọng AI qua `tts_vi.py` (edge-tts cần internet; giọng AI dùng tốt cho video nội bộ).
- Nhân vật **dẫn chuyện** (linh vật) chỉ dùng khi người dùng tự cung cấp. Nhân vật trong cảnh loại 2 thì dùng bộ minh họa có sẵn hoặc dựng 3D, không vẽ 2D bằng code.
- Video ghép cảnh thực tế chỉ dùng cảnh của công ty hoặc được phép dùng; cảnh có người nói không ghép được với lời mới (khẩu hình lệch).
- Một video 5 phút **render theo chương**. Sửa chương nào chỉ render lại chương đó.
- Logo: kit không kèm logo. Người dùng gửi file logo (PNG nền trong suốt hoặc SVG) một lần, lưu vào `03_series-kits/<series>/brand/`.
- Font DINRoundOT là font thương hiệu TH, chỉ dùng cho tài liệu nội bộ TH. Video ra ngoài thì chọn font khác trong F2–F8.
- Font ngoài danh sách F1–F8: kiểm đủ chữ có dấu tiếng Việt và giấy phép trước khi dùng (Lato, Bahnschrift đã bị loại vì thiếu chữ).

## Tài nguyên trong skill
- `CAI-DAT.md`: cài đặt cho máy mới, không cần quyền admin
- `CHANGELOG.md`: số bản và thay đổi từng bản
- `references/`: hướng dẫn chi tiết cho từng bước, `quality-standards.md` (chuẩn bóc từ video mẫu), `motion-rules.md`, `series-kit-spec.md`
- `assets/series-kits/th-default/`: Series Kit mặc định TH BlueGold, có `blocks/` (7 khung cảnh dựng sẵn) và `brand/` (chỗ đặt logo)
- `assets/series-kits/dark-studio/`: Series Kit **Dark Studio · Nắng sớm** (đã duyệt hình): `styleframes/`, nhạc, SFX, `engine/` (mã dựng theo dữ liệu + ví dụ video báo cáo)
- `assets/kit.lock.json`: phiên bản công cụ đã ghim (HyperFrames, GSAP, edge-tts)
- `assets/vendor/gsap.min.js`: GSAP chạy tại chỗ, không phụ thuộc CDN (mạng công ty hay chặn)
- `assets/templates/`: mẫu `brief.md`, `shot-list.md`, `progress.md`
- `assets/styles/`: **8 phong cách + 8 font** người dùng chọn khi bắt đầu (ảnh chọn trong `preview/`, `theme.css`, `tao_mau.py` để áp vào dự án)
- `assets/palettes.md`: mã màu của từng phong cách và cách làm bảng màu riêng
- `references/audio-sources.md`: 5 lựa chọn giọng, nhạc và SFX (AI tạo hoặc nguồn miễn phí)
- `scripts/tts_vi.py`: giọng AI tiếng Việt theo chương, có sẵn mốc từng từ
- `scripts/make_audio.py`: tự tạo nhạc nền (lặp liền mạch) + bộ SFX, không vướng bản quyền
- `scripts/to_srt.py`: transcript/VTT → SRT, căn chữ theo kịch bản
- `scripts/mix_audio.py`: trộn giọng + nhạc (giữ một mức; `--duck` để tự hạ khi có lời) + SFX thành một file
- `scripts/join_chapters.py`: ghép các chương không cần encode lại, thay audio
- `scripts/qc_probe.py`: kiểm tra kỹ thuật theo kênh phát (LMS, Zalo, Teams…)
- `scripts/make_storyboard.py`: gộp `shot-list.md` và ảnh `storyboard/` thành một trang `storyboard.html` đầy đủ để người duyệt xem
- `scripts/doctor.py`: kiểm tra môi trường và phiên bản ghim, chỉ đưa cách sửa không cần quyền admin
- `scripts/snap_cuts.py`: cắt đoạn thừa trong file quay tại khoảng lặng thật, không rơi chữ, có kiểm lại bằng nhận dạng giọng
- `assets/engines/nguoi-that-v3/`: mã dựng mẫu video người thật + minh họa (3 kiểu khung, bản đồ hành trình, chuyển động liền mạch)
- `assets/engines/ghep-canh-ab/`: mã dựng video **ghép cảnh thực tế A/B roll** (`tach_canh.py`, `cat_canh.py`, `dung_ab.py`, cấu hình mẫu); chuẩn ở `references/ghep-canh-thuc-te.md`
