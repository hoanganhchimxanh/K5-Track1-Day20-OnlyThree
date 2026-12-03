# Chặng 2 · Đo và dựng dashboard

## Bộ metric (Bước 1)

| # | Metric | Định nghĩa | Tính từ file và cột nào | Output hay outcome | Vì sao chọn |
|---|---|---|---|---|---|
| 1 | | | | | |

**Activation:** sự kiện bắt đầu · sự kiện activation · khung thời gian

**Retention (6 thành phần):**
1. Ai:
2. Mốc bắt đầu:
3. Hành vi tính là quay lại:
4. Nhịp:
5. Kỳ đo:
6. Mẫu số:

**North Star:**  · **Chỉ báo sớm:**  · **Chỉ số canh chừng:**

## Ba giả thuyết
1. Người học … thì … nhiều hơn, vì ….
2.
3.

## Lọc tài khoản (Bước 2)

> Người làm: Hoàng Anh · Code tái lập: [`clean/n1_filter.py`](clean/n1_filter.py) · Danh sách dùng chung cho Chặng 2–4: [`clean/valid_learners.csv`](clean/valid_learners.csv) (**2.036 tài khoản**, chỉ có mã học viên và nhóm lớp, không có chữ người học).

**Luật lọc:** bỏ mọi tài khoản có `nhom_lop` thuộc `dev`, `labcoach-k3`, `(không ghi)` trong `01_learners.csv`. Lọc theo cột, nhưng mỗi nhóm đều được kiểm thêm bằng hành vi:

| Nhóm (`nhom_lop`) | Tài khoản / có hoạt động | Bằng chứng từ cột | Bằng chứng từ hành vi | Quyết định |
|---|---|---|---|---|
| `dev` | 5 / 3 | Tên nhóm là đội phát triển. Gắn nhãn khoá `K4` nhưng không thuộc lớp 3A/3B | **44,7 tin/người** (lớp học ≈ 3,3) và **426 dấu vết video/người** (lớp học ≈ 90). Hoạt động **19–33 ngày**, kéo dài 16/09 → 26/11, xuyên qua đợt của cả 3A/3B lẫn AI20K. Vào nhiều màn `assessment`, `progress`, `sandbox`. Có tin kiểu thử hệ thống ("tóm tắt bài này đi", hỏi chuyện ngoài bài). Riêng `HV11B9E8` là tài khoản nhắn nhiều nhất cả data (81 tin) | **Bỏ** |
| `labcoach-k3` | 21 / 0 | Tên nhóm là coach / người hỗ trợ lab | Không có dấu vết nào | **Bỏ**: không đổi tử số, nhưng làm phồng mẫu số "tổng tài khoản" |
| `(không ghi)` | 53 / 9 | Không có lớp, không có khoá. **47/53 tài khoản tạo cùng ngày 15/09**, khác cả hai đợt nhập danh sách lớp (10/09 cho 2A/2B/3A/3B, 05/11 cho AI20K). 5 tài khoản còn lại tạo lẻ từng cái (13/10, 17/11, 26/11, 29/11) | 26,7% tin khớp từ khoá chào/thử (lớp học: 4,5–11,7%). Có tin hỏi về người làm slide (`HV730E6C`, `HV5C2EE7`), giống người xem thử hay người trong đội hơn là người học. Nhưng vẫn có 1–2 tài khoản hỏi về bài thật (`HV28D59A`) | **Bỏ**, vì không xác minh được là học viên. Phương án giữ lại được tính ở bảng dưới |

**Những gì chúng tôi cố ý KHÔNG lọc** (để tránh lọc theo cảm tính):
- **`HV0C9965` (AI20K Level 3-4)**: tài khoản nhiều dấu vết video nhất (2.221, có ngày 1.226 dòng) và nhắn AI nhiều thứ hai (72 tin). Đã kiểm: giờ hoạt động giống người thật (8h–23h, có nghỉ trưa), tốc độ phát luôn là 1, không có tin trùng lặp, khoảng cách trung vị giữa hai tin là 65 giây. Vì vậy **giữ lại**. Nhưng **cả 72/72 tin đều do bấm nút** "giải thích giúp mình đoạn này…", và 1.325/1.576 lần ghi đoạn xem có lý do `hidden`. Đây là ví dụ "nhiều nhưng không sâu": **không được xếp làm pro user ở Chặng 4** chỉ vì số đếm cao.
- **Người học thử phá AI** (`HVEDABCD` 3B, `HV125A29` 3A, `HV669A20` 3A, `HVFF9D40` AI20K): có tin đòi in system prompt hay bảo AI bỏ qua hướng dẫn. Đây là **hành vi của người học thật trong lớp**, không phải tài khoản test. Xử lý ở mức **tin** (nhãn `ngoai_bai`, Chặng 3), không bỏ cả tài khoản.
- **`2A`, `2B`, `AI20K Level 2`**: danh sách lớp thật nhưng gần như không dùng (lần lượt 0, 1, 17 người hoạt động trên 148, 148, 362 tài khoản). Giữ lại vì đó là người học thật chưa vào app. Chọn mẫu số nào cho các tỷ lệ là việc của ngã rẽ N2.
- Không có tài khoản nào có hoạt động trước ngày tạo tài khoản.

**Các số chính đổi bao nhiêu** (hoạt động = có ≥1 dấu vết ở file 02, 04, 05, 07 hoặc 08; **không tính file 06** vì đó là lời AI tự hiện ra):

| Chỉ số | Gốc, không lọc | Chỉ bỏ `dev` + `labcoach-k3` | **Chọn: bỏ thêm `(không ghi)`** |
|---|---:|---:|---:|
| Tài khoản | 2.115 | 2.089 | **2.036** |
| Người hoạt động | 686 | 683 | **674** |
| Tin nhắn gửi AI (file 05) | 2.213 | 2.079 | **2.049** |
| Người có ≥1 tin gửi AI | 299 | 297 | **291** |
| % người hoạt động có nhắn AI | 43,6% | 43,5% | **43,2%** |
| % người hoạt động có ≥1 tin tự viết (bỏ tin bấm nút, lọc thô theo câu mở đầu) | 39,2% | 39,1% | **38,7%** |
| Tin / người có nhắn AI | 7,40 | 7,00 | **7,04** |
| Tài khoản nhắn nhiều nhất | 81 tin (`dev`) | 72 tin | **72 tin** |
| Dấu vết video / người hoạt động | 69,5 | 67,9 | **68,6** |
| Người viết Sổ hiểu bài (file 07) | 28 | 27 | **25** |

**Đọc bảng:**
- Lọc chỉ bỏ **12 người hoạt động** (1,7%), nhưng bỏ **164 tin nhắn** (7,4% số tin gửi AI). Riêng 3 tài khoản `dev` đã chiếm 134 tin. Số đếm tin nhắn nhạy với lọc hơn nhiều so với số người.
- Với **Sổ hiểu bài**, tính năng mới, mẫu rất nhỏ: lọc làm số người viết giảm **28 → 25 (−11%)**. Nếu không lọc, tỷ lệ dùng sổ bị thổi phồng rõ rệt.
- Tài khoản "tích cực nhất" trong data gốc là tài khoản `dev`. Nếu không lọc, mọi bảng xếp hạng người dùng (Chặng 4) sẽ đứng đầu bằng kỹ sư của đội.
- Các tỷ lệ tính trên người hoạt động gần như không đổi (43,6% → 43,2%), vì số tài khoản bị bỏ có hoạt động ít. **Vì vậy lọc quan trọng nhất cho số đếm tuyệt đối, xếp hạng và tính năng mẫu nhỏ.**

## Năm ngã rẽ (Bước 3)

| # | Ngã rẽ | Phương án chọn | Số | Phương án bỏ | Số | Vì sao chọn |
|---|---|---|---|---|---|---|
| N1 | Lọc tài khoản | Bỏ `dev`, `labcoach-k3`, `(không ghi)` theo cột `nhom_lop`, có kiểm bằng hành vi. Giữ người học thật dù hành vi lạ (tài khoản bấm nút nhiều, người thử phá AI) | 2.036 tài khoản · 674 hoạt động · 2.049 tin · 25 người viết sổ | Chỉ bỏ `dev` + `labcoach-k3`, giữ `(không ghi)` vì có vài tài khoản hỏi bài thật | 2.089 tài khoản · 683 hoạt động · 2.079 tin · 27 người viết sổ | `(không ghi)` không thuộc lớp/khoá nào. 47/53 tài khoản tạo cùng ngày 15/09, khác cả hai đợt nhập danh sách lớp. Tỷ lệ tin chào/thử là 26,7%, gấp 2–6 lần lớp học. Vì không xác minh được là học viên, chúng tôi bỏ cả nhóm. Cái giá: mất 9 người hoạt động (1,3%), trong đó có 1–2 người có thể là học viên thật |
| N2 | Ai là người hoạt động, trong khoảng thời gian nào | | | | | |
| N3 | Thế nào là xem hết (và một lượt xem là gì) | | | | | |
| N4 | Ai dùng Sổ hiểu bài, mẫu số | | | | | |
| N5 | Thế nào là quay lại | | | | | |

## Kiểm tay 10 cặp người × video (Bước 4)
Khớp … / 10. Những trường hợp lệch và vì sao:

## Đối chiếu với AI (Bước 4)
**Câu hỏi 1:** "Bao nhiêu % người học xem hết video?"
- Câu trả lời của AI (dán nguyên):
- Số của chúng tôi:
- Khác ở đâu, vì sao, bên nào đúng hơn theo tiêu chí nào:

**Câu hỏi 2:** "Bao nhiêu % người học dùng trợ giảng AI?"
- Câu trả lời của AI:
- Số của chúng tôi:
- Khác ở đâu, vì sao:

## Dashboard (Bước 5)

**Ảnh dashboard:** `dashboard/dashboard.png` · **Nguồn:** link Sheets hoặc Looker Studio (quyền xem), hoặc file trong `dashboard/`

### A. Tổng quan (tối đa 6 thẻ)

| Thẻ | Con số | Định nghĩa | Mẫu số | Output hay outcome |
|---|---|---|---|---|
| | | | | |

### B. Theo tính năng
- **Video:**
- **Trợ giảng AI:**
- **Sổ hiểu bài:**

### C. Phân nhóm người dùng (điền ở Chặng 4)

### Ba insight

| # | Điều thấy (có số) | Vì sao có thể như vậy | Nên làm gì hoặc kiểm gì tiếp |
|---|---|---|---|
| 1 | | | |
| 2 | | | |
| 3 | | | |

Giả thuyết ở Bước 1 được kiểm: đúng, sai, hay chưa đủ data?
