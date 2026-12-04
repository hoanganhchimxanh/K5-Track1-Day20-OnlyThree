# Bảng tổng hợp cho Dashboard A–B · Hoàng Anh

Các bảng tổng hợp không chứa mã học viên, mã tin hay chữ người học. Riêng `pro_user_roster.csv` có mã học viên giả danh và nhóm lớp để kiểm tra bốn trường hợp được chọn; không có nội dung log. Nguồn tính được tái tạo từ allowlist N1 và log gốc.

| Tệp | Dùng để dựng |
|---|---|
| `kpi_summary.csv` | KPI tổng quan, gồm tử số, mẫu số, kỳ đo, định nghĩa và nguồn. Hồng Hạnh chọn tối đa 6 thẻ theo bố cục dashboard. |
| `video_dropoff.csv` | Đường tỷ lệ cặp người × video còn đạt tới từng ngưỡng 0–100% tiến độ. Phần trăm xem dùng hợp đoạn đã khử tua lại; mẫu gồm video có độ dài. |
| `ai_question_positions.csv` | Scatter/bubble vị trí hỏi theo `ngay_hoc`, gom vào khoảng 30 giây; tách tin khớp mẫu nút tự điền và tin khác. Đây là phân loại theo tiền tố mẫu, chưa thay cho nhãn tay/model. |
| `notebook_daily.csv` | Hoạt động Sổ hiểu bài theo ngày từ 17/11: người hoạt động, người viết, số ý có chữ, lượt mở, nhận xét, nghe lại và thao tác khác. |
| `segment_summary.csv` | Phần C Dashboard: số người, % trên 589, hành vi video/AI và tỷ lệ Sổ với mẫu số sau ngày ra mắt. |
| `pro_user_roster.csv` | Bốn Pro User được chọn, mã giả, nhóm lớp và số đếm hành vi để kiểm tra tiêu chí; không có nội dung tin nhắn. |

## Cách chạy lại

Từ thư mục gốc repo, chạy từng script:

```powershell
python work/dashboard/hoang-anh-data/build_aggregates.py
python work/clean/n4_segmentation.py
```

KPI lấy theo định nghĩa và số đã thống nhất trong `work/2-metrics-dashboard.md`. Bảng vị trí chat chỉ gồm kênh `video_question`, có vị trí giây và thuộc 06/10–30/11; `ngay_hoc` được giữ để có thể tô màu theo bài. `tin_khac` không mặc định đồng nghĩa với tin tự gõ có nội dung học tập. Số người hoạt động theo ngày trong Sổ là số người mở hoặc có viết/nhận xét trong ngày, không phải mẫu số tỷ lệ dùng Sổ 314 người.
