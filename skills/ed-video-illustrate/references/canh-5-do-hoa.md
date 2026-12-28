# Loại 5: Đồ họa giải thích

**Là gì:** chữ, biểu đồ, sơ đồ, icon, thẻ, đồ vật tượng trưng được làm ra để giải thích một ý. Gồm cả thẻ tiêu đề và thẻ số liệu.

**Dùng khi:** so sánh, quy trình, số liệu, khái niệm khó hình dung.

**Không dùng khi:** cần cảm xúc hoặc bằng chứng thật. Đồ họa giải thích tốt nhưng ít khi làm người ta tin.

## Tiêu chuẩn
| Mặt | Yêu cầu | Nguồn |
|---|---|---|
| Mô phỏng ý | Hình diễn lại ý bằng hành động, không phải icon đứng cạnh chữ | ED |
| Icon, hình minh họa | Mỗi hình có một việc và làm việc đó trên màn hình; cả video một kiểu vẽ (`hinh-minh-hoa.md`) | Người dùng đã chốt yêu cầu; cách làm là mới |
| Trọng tâm | Mỗi lúc một điểm nhìn, to và sáng nhất | ED |
| Chữ | Mỗi mục tối đa 5 từ, tiêu đề tối đa 8 từ. Không chép lời đọc lên hình | ED |
| Cỡ chữ | Tối thiểu 28px, nên từ 36px; từ khóa từ 60px (khung 1920×1080) | ED |
| Thứ tự | Từng phần hiện theo lời, không hiện cùng lúc | ED |
| Nhịp | Không đứng yên hoàn toàn quá 3 giây, trừ câu chốt. Có thở nhẹ mà 10 giây không có gì mới thì thêm đổi nhỏ hoặc tách ý | ED |
| Nhân vật | Là phụ, chỉ làm điểm nhấn nhỏ. Nội dung là chính | Người dùng đã chốt |
| Chuyển động | Vào êm, dừng hẳn. Không nảy, không rung | Người dùng đã chốt |
| Bố cục | Không quá 2 cảnh liền cùng một bố cục. Vật dẫn được tối đa 3 cảnh liền nếu đủ điều kiện (`nhip-va-man-moc.md` mục 8) | ED; phần vật dẫn là mới |
| Đủ thời gian xem | Mỗi thứ cần hiểu khoảng 1 giây (`nhip-va-man-moc.md` mục 6) | Mới |
| Số liệu | Ghi nguồn; phân biệt số đo thật, dự báo và ví dụ minh họa | Theo phim HR |

## Lỗi hay gặp
- Khối chữ chạy vào kèm icon, đổi hình thức mà không đổi bản chất.
- Bánh răng, bóng đèn, quả địa cầu cho mọi ý.
- Cả video một khuôn: chữ bên trái, hình bên phải.
- Biểu đồ đẹp nhưng không nói kết luận.

## Chấm
1. **(Bắt buộc)** Tắt tiếng, có đoán được ý chính không?
2. Có một điểm nhìn rõ ràng?
3. Hình có hành động, không chỉ hiện ra?
4. Bố cục khác cảnh liền trước, hoặc là vật dẫn đang nói thêm điều mới?
5. Số liệu có nguồn và đúng nghĩa?

## Dựng bằng gì
- Ưu tiên khung có sẵn trong `blocks/` của Series Kit. Cảnh cần nhiều hành động thì dùng `th-canvas` (`dsl.md`).
- Bí ý tưởng hình: bảng "ý → cảnh" và mẫu bố cục trong `scene-vocabulary.md`.
