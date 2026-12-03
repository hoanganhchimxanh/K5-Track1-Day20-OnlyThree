# Trình tự làm việc nhóm OnlyThree (3 thành viên)

Tài liệu này quy định lộ trình thực hiện tuần tự qua **5 Giai đoạn** (bám sát 4 Chặng và 4 Gate kiểm soát của đề bài tại [`../README.md`](../README.md)), đảm bảo không nghẽn dữ liệu giữa các thành viên và cả 3 người đều nắm vững toàn bộ bài để bảo vệ.

---

## Định vị vai trò xuyên suốt

| Thành viên | Vai trò điều phối chính | Trọng tâm |
|---|---|---|
| **Nguyễn Hoàng Anh** | *Data & Segmentation Lead* | Làm sạch dữ liệu (lọc test/UAT), tính số liệu 2 phương án cho 5 ngã rẽ, phân nhóm định lượng ở Chặng 4 |
| **Nguyễn Thị Hồng Hạnh** | *Product, Metric & Dashboard Lead* | Khung sản phẩm & bộ Metric, kiểm tay/kiểm AI, dựng Dashboard (A–B–C) và tổng hợp câu trả lời cho sếp |
| **Nguyễn Thị Thùy Dung** | *AI Labeling, Qualitative & QA Lead* | Luồng gắn nhãn Chặng 3 (Codebook B, Prompt 2 vòng, độ khớp), tổng hợp chân dung Pro User và quản lý `AI_SUPPORT_LOG.md` |

---

## Lộ trình thực hiện tuần tự 5 Giai đoạn (~3 giờ)

### Giai đoạn 1 · Chặng 1: Hiểu sản phẩm & Chốt Nhịp đo (~30 phút → Chốt GATE 1)
*(Bắt buộc đi đầu tiên vì Core Action và Nhịp đo là nền tảng để viết Metric ở Chặng 2 — xem [`../docs/1-understand-product.md`](../docs/1-understand-product.md))*

1. **10 phút đầu (Cả 3 cùng làm độc lập):**
   - Đăng nhập Preclass, thực hiện đủ 6 bước trải nghiệm: xem video ≥3 phút, trả lời câu hỏi giữa video, hỏi Snoop + chụp màn hình, trả lời bạn học AI, viết Sổ hiểu bài.
2. **15 phút tiếp (Chia 3 mục ghi vào [`1-product.md`](1-product.md)):**
   - **Hồng Hạnh:** Đối chiếu [`../docs/data-dictionary.md`](../docs/data-dictionary.md) lập *Bản đồ dấu vết* (≥5 dòng, chỉ rõ thao tác không để lại dấu vết hoặc dấu vết dễ gây hiểu sai) + chèn ảnh hỏi Snoop và nhận xét.
   - **Thùy Dung:** Điền *Core Action Card* cho cả Preclass và 3 tính năng (phân biệt rõ thao tác giao diện *output* và giá trị *outcome*).
   - **Hoàng Anh:** Soi nhanh `02_app_sessions.csv` và `04_video_events.csv` tìm quy luật ngày/giờ học để viết *Kết luận nhịp tự nhiên* kèm dẫn chứng từ data.
3. **5 phút cuối (Cả 3):**
   - Họp nhanh thống nhất **Core Action** và **Nhịp đo** để qua **Gate 1**.

---

### Giai đoạn 2 · Chặng 2 (Nửa đầu): Lọc Test/UAT, Bộ Metric & 5 Ngã rẽ (~45 phút)
*(Ưu tiên chốt **Ngã rẽ N1 – Lọc tài khoản** đầu tiên để có tập dữ liệu sạch dùng chung cho cả Chặng 2, 3, 4 — xem [`../docs/2-measure-and-dashboard.md`](../docs/2-measure-and-dashboard.md))*

1. **15 phút đầu (Mở khóa dữ liệu sạch):**
   - **Hoàng Anh:** Soi `01_learners.csv` + hành vi bất thường ở các bảng log để chốt luật lọc tài khoản test, UAT, nội bộ, người hỗ trợ (**Ngã rẽ N1**: ghi rõ số trước & sau lọc) → xuất danh sách `learner_id` hợp lệ cho cả nhóm dùng chung.
   - **Hồng Hạnh:** Thiết kế bảng 6–8 Metric (Activation, Engagement, Retention đủ 6 thành phần, North Star, Guardrail, đủ 3 tính năng) + 3 giả thuyết vào [`2-metrics-dashboard.md`](2-metrics-dashboard.md).
   - **Thùy Dung:** Mở [`../data/hand_label_sheet.csv`](../data/hand_label_sheet.csv) gắn nhãn tay độc lập 30 tin vào cột `nhan_nguoi_1` (**tuyệt đối không dùng AI**).
2. **30 phút tiếp (Tính ngã rẽ & Kiểm chứng):**
   - **Hoàng Anh:** Viết luật chữ và tính số liệu theo **cả 2 phương án** cho 4 ngã rẽ còn lại:
     - **N2:** Người hoạt động & lệch mốc thời gian ghi log giữa các file.
     - **N3:** Luật "xem hết" & khử trùng đoạn tua lại.
     - **N4:** Người dùng Sổ hiểu bài & mẫu số từ ngày ra mắt 17/11.
     - **N5:** "Quay lại" tính theo phiên hay theo ngày có hoạt động.
   - **Hồng Hạnh:**
     - Lấy ngẫu nhiên 10 cặp `người × video` trong `04_video_events.csv` **kiểm tay** luật "xem hết" (chấm độ khớp `/10`).
     - Hỏi AI nguyên văn 2 câu của đề bài, dán kết quả vào [`2-metrics-dashboard.md`](2-metrics-dashboard.md) để bắt lỗi/ngã rẽ AI bỏ qua.
     - Sau đó gắn nhãn tay độc lập 30 tin vào cột `nhan_nguoi_2` trên [`../data/hand_label_sheet.csv`](../data/hand_label_sheet.csv).

---

### Giai đoạn 3 · Chặng 3: Gắn nhãn Chat // Hoàn thiện Dashboard A–B (~45 phút → Chốt GATE 2 & GATE 3)
*(Tận dụng lợi thế 3 người: người thứ 3 làm trọng tài phân xử nhãn tay, đồng thời chạy song song Chặng 3 và dựng Dashboard Chặng 2 — xem [`../docs/3-chat-labeling.md`](../docs/3-chat-labeling.md))*

1. **10 phút đầu (Chốt 30 nhãn tay):**
   - **Thùy Dung & Hồng Hạnh** so cột `nhan_nguoi_1` và `nhan_nguoi_2` (tính độ khớp người–người `/30`).
   - **Hoàng Anh (Trọng tài):** Cùng phân xử các tin lệch theo 11 luật Bộ nhãn A để điền `nhan_chot` & `ghi_chu`, rồi chép sang [`3-labeling/hand-labels.csv`](3-labeling/hand-labels.csv) (giữ đúng cấu trúc cột chuẩn của đề, không chép chữ của người học).
2. **35 phút tiếp (Chạy 2 nhánh song song):**
   - **Nhánh Gắn nhãn AI (Thùy Dung làm chính, Hoàng Anh hỗ trợ chạy script nếu cần):**
     - Lấy mẫu 50 tin (sau lọc test/UAT) → dựng **Bộ nhãn B** (5–8 nhãn nhu cầu, đủ định nghĩa, 2 mã tin ví dụ, 1 ca dễ nhầm) vào [`3-labeling/codebook-B.md`](3-labeling/codebook-B.md).
     - Viết Prompt v1 (có câu chặn prompt injection) → chạy trên 30 tin tay → **chia đôi 15 tin đầu để xem lỗi sửa thành Prompt v2, rồi đo khách quan trên 15 tin sau** → lưu 2 bản vào [`3-labeling/prompt.md`](3-labeling/prompt.md) và lập bảng nhầm lẫn + 3 tin model sai vào [`3-labeling/agreement.md`](3-labeling/agreement.md).
     - Chạy model trên **300 tin ngẫu nhiên** (lưu seed & tên model), xuất [`3-labeling/labels.csv`](3-labeling/labels.csv) (chỉ mã tin + nhãn).
   - **Nhánh Dashboard A–B & Insight Chặng 2 (Hồng Hạnh & Hoàng Anh):**
     - **Hoàng Anh:** Xuất bảng số liệu đã tổng hợp (không chứa text gốc) cho KPI tổng quan và 3 biểu đồ tính năng.
     - **Hồng Hạnh:** Dựng Dashboard **Phần A** (≤6 thẻ KPI, rõ mẫu số, có outcome) và **Phần B** (Video drop-off, Scatter vị trí hỏi AI, Sổ hiểu bài từ 17/11); cập nhật thẻ "Dùng trợ giảng AI" (tách rõ `bam_nut` / `coc_loc`) và viết **3 Insight** vào [`2-metrics-dashboard.md`](2-metrics-dashboard.md).

---

### Giai đoạn 4 · Chặng 4: Phân nhóm, Đào sâu 4 Pro User & Trả lời sếp (~35 phút → Chốt GATE 4)
*(Xem [`../docs/4-segments-and-pro-users.md`](../docs/4-segments-and-pro-users.md))*

1. **10 phút đầu — Phân nhóm định lượng:**
   - **Hoàng Anh:** Đặt ngưỡng trên 2–3 trục đếm hành vi (tránh lỗi vòng lặp và kiểm kỹ không lọt tài khoản test/UAT), chia nhóm (*Ghé qua / Học đều / Pro user*), lập bảng so sánh 3 tính năng giữa các nhóm, xuất bảng cho **Phần C Dashboard** và chọn ra **4 Pro User**.
2. **15 phút tiếp — Chia nhau đọc sâu 4 Pro User (để cả 3 đều nắm sát log thật):**
   - **Thùy Dung:** Đọc toàn bộ log (`04, 05, 07, 08`), gắn nhãn A mọi tin và chấm 5 câu trả lời AI của **Pro User #1 & #2**.
   - **Hoàng Anh:** Đọc toàn bộ log, gắn nhãn A và chấm 5 câu trả lời AI của **Pro User #3**.
   - **Hồng Hạnh:** Đọc toàn bộ log, gắn nhãn A và chấm 5 câu trả lời AI của **Pro User #4**, đồng thời ghép **Phần C** vào Dashboard và chụp ảnh toàn cảnh lưu tại `dashboard/dashboard.png`.
3. **10 phút cuối — Tổng hợp vào [`4-segments.md`](4-segments.md):**
   - **Thùy Dung:** Đối chiếu 4 chân dung (chỉ rút ra pattern xuất hiện ở ≥2–3 người), viết 2 insight (mỗi insight dẫn ≥2 mã tin `T…`, trích dẫn <20 chữ), so với số đông, 1 đề xuất sản phẩm, 1 tracking còn thiếu.
   - **Hồng Hạnh:** Viết mục **Trả lời sếp** ở cuối file (≤1 trang: Kết luận 1 câu, 3 con số kèm định nghĩa + mẫu số, 1 đề xuất, 1 tracking còn thiếu).

---

### Giai đoạn 5 · Rà soát 8 câu tự kiểm & Luyện Bảo vệ 5 phút (~20 phút cuối)

- [ ] **Thùy Dung:** Hoàn thiện [`AI_SUPPORT_LOG.md`](AI_SUPPORT_LOG.md) cho cả 4 chặng; kiểm tra không lộ chữ người học dài ≥20 chữ trong `work/` và file nguồn dashboard; kiểm tra `data/` không bị sửa ngoài `hand_label_sheet.csv`.
- [ ] **Hoàng Anh:** Soát toàn bộ tử số, mẫu số và khoảng thời gian nhất quán giữa các file Markdown và ảnh `dashboard/dashboard.png`.
- [ ] **Cả 3 thành viên (10 phút hỏi chéo trước khi nộp):** Cùng điểm lại 3 câu hỏi tủ để ai bị gọi cũng trả lời được ngay:
  1. Mỗi con số trên Dashboard lấy từ file nào, luật nào, đổi sang phương án kia thì lệch bao nhiêu?
  2. Lý do chọn từng ngã rẽ từ N1 đến N5?
  3. Mã tin dẫn chứng cho 3 ca model gắn sai và các insight của Pro User?
