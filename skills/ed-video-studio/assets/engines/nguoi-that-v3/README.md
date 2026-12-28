# Engine "người thật + minh họa" (v3, đã duyệt 12/2026)

Mã dựng video **người nói trước camera + minh họa**, xen kẽ 3 kiểu khung (người toàn khung · người một bên + hình một bên · minh họa toàn khung), chuyển cảnh liền mạch kiểu video mẫu Nhật Anh AI. Đọc chuẩn ở `ed-video-illustrate/references/nguoi-that-va-minh-hoa.md` trước khi dùng.

Đây là **mã của một video thật** ("Quy trình đào tạo", 3:13) để làm mẫu, không phải thư viện dùng ngay: chép vào dự án rồi thay nội dung.

## File
| File | Việc |
|---|---|
| `media.py` | Danh sách đoạn bỏ `CUTS` (giây gốc), hàm `M(t)` đổi giây gốc → giây sau cắt; chạy trực tiếp để xuất `face-v3.mp4` + nhạc. Lấy `CUTS` từ `scripts/snap_cuts.py` |
| `build3.py` | Khung chung: CSS nền giấy, khung người co giãn (`face(mode, giây)` với `full`, `L`, `R`, `hideL`, `hideR`), bản đồ 4 trạm (`mapTo`, `station`), trợ giúp chuyển động `IN`, `OUT`, `TYPE`, `DRAW`; phần 0–44 giây của video mẫu. `--pilot` chỉ dựng 44 giây đầu |
| `rest.py` | Phần còn lại của video mẫu (chạy bằng `exec` trong `build3.py`), cho thấy cách viết từng đoạn: thẻ hai bên, lịch tuần, vòng Thử–Sai–Sửa, xoắn ốc đi lên, ba vai trò… |

## Cách dùng
1. Chép 3 file vào `<dự án>/v3/`; dự án có `hf/` (HyperFrames), `source/` (file quay), `audio/transcript.json` (mốc từng từ).
2. `python snap_cuts.py source/quay.mov --cuts "..." --end ... --dry` → dán `CUTS`, `END` vào `media.py` → `python v3/media.py`.
3. Tải hình Icons8 Notion Line Art (PNG standard) vào `hf/assets/i8/`.
4. Viết lại các đoạn trong `build3.py`/`rest.py` theo kịch bản: mỗi đoạn chọn kiểu khung, mốc giờ là **giây gốc** của lời nói (tự cộng `LAG`, tự đổi qua `M`).
5. `python v3/build3.py --pilot` → `npx -y hyperframes@0.9.84 check` → `snapshot` → render thử, gửi duyệt; duyệt xong bỏ `--pilot`.

## Ghi chú kỹ thuật
- Mọi phần tử là `div.el` (mặc định `opacity:0`) trong `#stage`; chỉ nền, video, nhạc là `clip` của HyperFrames.
- `IN`/`OUT` đặt `x,y` về 0: phần tử cần di chuyển sau đó thì đặt vị trí bằng `left/top`, rồi tween `x,y` là độ lệch.
- Khung người: `#fw` dùng `clip-path: inset(...)`, video bên trong 1920×1280 thu/dịch bằng `x,y,scale` (transformOrigin 0 0).
- Ảnh Icons8 miễn phí ~450px: phóng quá 1,5 lần sẽ mờ; bộ hình và cỡ chọn theo `ed-video-illustrate/references/hinh-minh-hoa.md`.
