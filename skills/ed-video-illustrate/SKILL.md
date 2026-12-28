---
name: ed-video-illustrate
description: Làm storyboard cho video TH sau khi duyệt kịch bản và trước khi tạo giọng, dựng. Xếp từng cảnh vào 5 loại (người nói, nhân vật tương tác, bối cảnh, màn hình và tài liệu, đồ họa giải thích), chọn quay thật, 2D hay 3D, áp tiêu chuẩn riêng của từng loại, lập quy ước hình, bản đồ nhịp, màn mốc và chuyển cảnh. Dùng cả khi chỉ cần góp ý, sửa hoặc chấm storyboard, và cho video dọc TikTok, Reels, Shorts.
---

# ED_Video Kit: Storyboard

**Ý chính:** một video là sự kết hợp của nhiều loại cảnh, nên **tiêu chuẩn gắn với từng cảnh, không gắn với cả video**. Nội dung quyết định khi nào đổi cảnh; vai trò của ý quyết định đổi sang gì.

**Mục tiêu:** cuốn hút mà không rối, không chuyển quá nhiều, đồng bộ từ đầu tới cuối, có nhịp theo nội dung.

**Vị trí:** bước 3 của `ed-video-studio`. Skill này lo *cảnh gì, đạt chuẩn nào, nối ra sao*. Cách ghi `shot-list.md`, mốc giây, trang `storyboard.html` và điểm duyệt nằm ở `ed-video-studio/references/04-shot-list.md`.

**Không thuộc skill này:** mục đích, mạch chuyện, lời đọc, kiểu dẫn chuyện (`ed-video-script`). Thấy kịch bản chưa ổn thì nói rõ chỗ nào và quay lại bước 2, không dùng hình để che lời yếu.

## Năm loại cảnh
Hỏi: **người xem cần nhìn thứ gì nhất lúc này?**

| Loại | Người xem nhìn | Tiêu chuẩn |
|---|---|---|
| **1. Người nói với người xem** | Người đang nói với mình | `references/canh-1-nguoi-noi.md` |
| **2. Nhân vật tương tác** | Ai đó đang làm, phản ứng với người, bối cảnh, đồ vật | `references/canh-2-nhan-vat.md` |
| **3. Bối cảnh, đồ vật, hoạt động** | Nơi chốn, đồ vật, việc đang diễn ra | `references/canh-3-boi-canh.md` |
| **4. Màn hình và tài liệu** | Phần mềm, chat, website, dashboard, giấy tờ cần đọc | `references/canh-4-man-hinh-tai-lieu.md` |
| **5. Đồ họa giải thích** | Chữ, biểu đồ, sơ đồ, icon, thẻ số liệu | `references/canh-5-do-hoa.md` |

Khi phân vân:
| Phân vân | Cách chọn |
|---|---|
| 1 hay 2 | Nói với người xem: 1. Nói với người trong cảnh: 2 |
| 2 hay 3 | Có nhân vật để theo dõi: 2. Không có: 3 |
| 3 hay 4 | Cần đọc nội dung: 4. Chỉ cần thấy là có: 3 |
| 4 hay 5 | Giao diện, giấy tờ cần đọc hoặc làm theo: 4. Hình làm ra để giải thích: 5 |
| Nghe người nói nhưng thấy thứ khác | Xếp theo hình đang thấy |
| Khung chia đôi | Xếp theo phần lời đang nói tới |

**Lời người nói có ba cách biểu diễn:** A. hình chèn cùng khung (bên cạnh, khoảng trống, sau lưng, theo tay chỉ) · B. màn riêng 2D hoặc 3D · C. nhân vật diễn lại chuyện đang kể, có bối cảnh riêng. Chi tiết ở `canh-1-nguoi-noi.md`.

**Mỗi cảnh ghi thêm cách thể hiện:** quay thật, 2D hoặc 3D (`references/cach-the-hien.md`).

Kịch bản đang ghi `title`, `point`, `list`, `data`... thì đó là **khung dựng sẵn**, không phải loại cảnh. Hầu hết là loại 5; `talking` là loại 1, `screen` là loại 4.

## Quy trình
1. **Chia kịch bản thành ý.** Mỗi ý ghi: ý là gì, vai trò (câu hỏi, số liệu, kể chuyện, chốt ý...), từ khóa làm mốc.
2. **Xếp loại và chọn cách thể hiện** cho từng cảnh. Mỗi ý khó hoặc quan trọng thì nghĩ 2–3 cách rồi chọn, ghi lý do một dòng. Chỉ mở file tiêu chuẩn của các loại có trong video.
3. **Lập bảng quy ước hình:** cùng vai trò thì cùng cách thể hiện, giữ tới hết video (`references/nhip-va-man-moc.md` mục 1). Có icon hoặc hình minh họa thì **tự đánh giá các bộ miễn phí theo tiêu chuẩn icon, chọn bộ phù hợp nhất và hoàn thiện luôn** hình cùng bảng hình cho mọi cảnh; người dùng nói trước bộ nào thì theo bộ đó, xem xong muốn đổi thì đổi cả bộ (`references/hinh-minh-hoa.md` mục 7 và 9). Ký hiệu dùng chung (mũi tên, khoanh, gạch chân, đúng, sai) thì **đề xuất luôn trên storyboard, không hỏi** (mục 8).
4. **Chọn màn mốc** nếu video có nhiều phần lớn: màn giới thiệu phần, bản đồ các mốc có chuyển động, hoặc màn chốt đặc trưng (mục 5 cùng file).
5. **Lập bản đồ nhịp:** mức 1–3, đổi lớn hay nhỏ, giữ lại gì (mục 7 cùng file). Chọn kiểu chuyển theo **quan hệ giữa hai ý** (`references/chuyen-canh.md`).
6. **Thiết kế từng cảnh** theo tiêu chuẩn của loại:
   - Loại 5 và loại 2 dạng 2D: viết brief hình và motion script (`references/brief-and-motion-templates.md`). Ý tưởng hình: `references/scene-vocabulary.md`. Khối `th-canvas`: `references/dsl.md`.
   - Loại 1 quay thật: `references/nguoi-that-va-minh-hoa.md`.
   - 3D: danh sách vật và ảnh tĩnh từng cảnh trước khi cho chuyển động.
   - Phải quay mới: giao danh sách cảnh quay, chỗ nối, người và địa điểm cần chuẩn bị.
7. **Ghi `shot-list.md`**, dựng ảnh từng cảnh, tạo `storyboard.html`, tự chấm theo `references/cham-storyboard.md`, sửa rồi gửi duyệt.

**Video dọc** (TikTok, Reels, Shorts): đọc thêm `references/video-doc.md`. File này thắng khi trái với các file khác.

## Luật chung cho mọi cảnh
- **Đổi lớn khi đổi ý, đổi nhỏ trong cùng một ý.** Chưa hết ý thì chưa đổi loại cảnh, trừ khi có lý do ghi ra được.
- **Mỗi lần đổi lớn giữ lại ít nhất hai** trong năm thứ: lời đang chạy, màu chủ đạo, một vật đang có, chỗ mắt đang nhìn, hướng chuyển động.
- **Hình phải đẹp như bản sẽ phát**, không dừng ở mức đúng luật: xem lại ảnh từng cảnh, nâng cảnh còn đơn giản, sơ sài rồi mới gửi. Nâng bằng bố cục, ánh sáng, chi tiết của nội dung, không bằng cách thêm nhiều đồ.
- **Mỗi lúc một điểm nhìn**, một chuyển động chính. Lời khó thì hình đơn giản.
- **Đủ thời gian để xem:** mỗi thứ cần hiểu khoảng 1 giây; quá dày thì bớt, không thu nhỏ chữ (`references/nhip-va-man-moc.md` mục 6).
- **Hiện nội dung thật:** câu thoại thật, số thật, giao diện thật. Không dùng icon chung chung để tượng trưng, không chép lời đọc lên hình.
- **Chuyển động vào êm, dừng hẳn.** Không nảy, không rung, không nhún lặp (người dùng chê "giật").
- **Chữ** tối thiểu 28px, nên từ 36px; từ khóa từ 60px (khung 1920×1080). Đọc được trên điện thoại.
- **Không vẽ người hay bộ phận cơ thể bằng code** trong hình 2D.
- Màu, font, bo góc, bóng theo Series Kit.
- **Icon và hình minh họa:** sinh động, hiện đại, đồng bộ, có mục đích, đa dạng. Khóa kiểu vẽ, đổi điều hình đang làm (`references/hinh-minh-hoa.md`).

## Gửi duyệt
Gửi một trang `storyboard.html` đủ mọi cảnh, đầu trang có bảng quy ước hình, bảng hình, bảng ký hiệu và bản đồ nhịp, kèm một lời nhắn ngắn. Người duyệt ok thì đi tiếp. Có góp ý thì sửa theo mã cảnh. Góp ý làm rối nhịp hoặc hỏng tiêu chuẩn thì nói thẳng, đề xuất cách khác, để họ quyết.

## Độ chắc của các luật
Cột "Nguồn" trong các file: **ED** là luật đã dùng; **Theo video…** rút từ video đã làm; **Mới** là chưa thử trên video thật. Luật "Mới" không hợp với cảnh cụ thể thì được làm khác, ghi lý do vào `storyboard-feedback.md` để chỉnh lại skill.

## Lỗi đã gặp
- Khối chữ chạy vào kèm icon cho mọi cảnh: bị chê "chỉ đổi hình thức".
- Nhân vật vẽ bằng code: thô, trẻ con.
- Icon sơ sài, không đồng bộ: cùng bộ nhưng nét dày mỏng khác nhau, lẫn đồ vật vẽ bằng code.
- Nảy, rung, nhún liên tục: "giật".
- Đoán chuyển động của video mẫu từ ảnh rời. Phải xem 5–8 khung mỗi giây ở chỗ chuyển.
- Cảnh 2,2 giây chứa tám món đồ, tờ danh sách và nhân vật: từng mục đều đúng luật chữ nhưng không ai xem kịp.
- Chữ sau lưng nhìn ổn ở một khung, thử cả đoạn mới thấy đầu che chữ.
- Cảnh liệt kê đứng yên sau khi ý cuối hiện ra: thêm đổi nhỏ hoặc tách cảnh.
