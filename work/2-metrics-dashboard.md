# Chặng 2 · Đo và dựng dashboard

## Bộ metric (Bước 1)

> **Số đã khớp với N1–N5.** Tính trên [`clean/valid_learners.csv`](clean/valid_learners.csv) (2.036 tài khoản, N1) và cửa sổ **06/10–30/11** (N2): **589 người hoạt động** là mẫu số chính thức. Định nghĩa dùng chung trong bảng:
> - **Người hoạt động (N2):** có ít nhất 1 dòng ở file 02, 04, 05, 07 hoặc 08 trong cửa sổ 06/10–30/11. **Không** tính file 06 vì đó là AI tự nói.
> - **Xem hết:** phần video đã thật sự phát ≥ 90% `do_dai_giay`, sau khi gộp đoạn trùng. **Không** dùng `video_ended`.
> - **Tin tự viết:** tin trong file 05, bỏ hai câu do nút tự điền.

| # | Metric | Định nghĩa | Tính từ file và cột nào | Output hay outcome | Số | Vì sao chọn |
|---|---|---|---|---|---|---|
| 1 | **North Star · Người học hiểu bài mỗi tuần** | Số người trong tuần vừa **xem hết ≥ 1 video** VÀ có **≥ 1 hành động tự tạo ý**: tin tự viết cho AI, hoặc 1 ý viết trong Sổ hiểu bài | 04 (`cac_doan_da_xem`) + 03 (`do_dai_giay`); 05 (`cau_hoc_vien_viet`, bỏ câu do nút); 07 (`tao_luc_vn`) | Outcome (gần nhất có thể đo) | Tuần 09–15/11: **55**; 16–22/11: **45**; 23–29/11: **26** | Ghép "tiếp nhận bài" với "tự xử lý bài", là hai vế của core action. Không gian được bằng cách bấm nút hỏi hay để video chạy, vì cả hai vế đều đã lọc hai kiểu đó |
| 2 | **Activation** | % người hoạt động có video xem hết đầu tiên trong vòng **7 ngày** kể từ dấu vết đầu tiên | 02/04/05/07/08 (`thoi_diem_vn` sớm nhất trong cửa sổ N2) → 04 + 03 | Outcome (giá trị đầu tiên) | **154/534 = 28,8%**. Mẫu số là người hoạt động (N2) có dấu vết đầu tiên ≤ 23/11, để ai cũng đủ 7 ngày quan sát | Không dùng `ngay_tao_tai_khoan` làm mốc vì tài khoản được tạo hàng loạt. "Mở video" chưa phải giá trị, phải xem hết mới tính |
| 3 | **Retention tuần kỳ 1** (đủ 6 thành phần ở dưới) | % người có core action ở tuần T+1, trong số người có core action đầu tiên ở tuần T | 04 (`video_opened`), 05 (tin tự viết), 08 | Outcome trung gian | **217/525 = 41,3%**. Nếu tính quay lại bằng mọi dấu vết tự làm (đúng luật N5 của Hoàng Anh) thì ra 227/531 = 42,7% | Nhịp học theo đợt mở bài, đã thấy ở Chặng 1. Đo theo tuần thì người học "đúng nhịp", ví dụ vào 2 buổi mỗi tuần, không bị tính là rời bỏ |
| 4 | **Video · Tỷ lệ xem hết** | Số cặp người × video xem hết / số cặp người × video có mở | 04 + 03 | Output (mức tiếp nhận) | **2.032/4.931 = 41,2%** (bỏ 31 cặp thuộc video không có độ dài, như N3). Nếu dùng `video_ended` thì ra 1.977/4.931 = 40,1%. Hai con số gần nhau nhưng tập người lệch: 97 cặp có `video_ended` mà chưa phát tới 90%; 152 cặp xem ≥ 90% mà không có `video_ended` | Mỗi cặp người × video tính một lượt. Đây là metric chính của tính năng Video, và Phần B dùng nó để vẽ đường "bỏ dở ở đâu" |
| 5 | **Trợ giảng AI · Tỷ lệ người tự hỏi AI** | % người hoạt động có ≥ 1 tin tự viết (bỏ câu do nút) | 05 | Output (mức chủ động) | **175/589 = 29,7%**. Nếu tính cả tin bấm nút thì 205/589 = 34,8% (số ở N2): 30 người chỉ bấm nút, chưa từng tự gõ | Tách người chủ động khỏi người chỉ bấm nút: 24% số tin là câu do nút sinh. **Nhãn Chặng 3:** trong mẫu 300 tin của model (`3-labeling/labels.csv`), lấy 236 tin trong cửa sổ N2, bỏ 70 tin nút theo mẫu câu (không dùng nhãn `bam_nut` của model vì model bỏ sót 15/70 tin nút), còn 166 tin tự gõ: 28 tin (16,9%) là `coc_loc`/`ngoai_bai`, tức khoảng 83% tin tự gõ có nội dung học. Tỷ lệ này là theo tin trên mẫu, không đổi thành số người được |
| 6 | **Sổ hiểu bài · Tỷ lệ viết ý** | % người hoạt động **từ 17/11** đã viết ≥ 1 ý trong sổ | 07 (`ma_hv`), mẫu số từ 02/04/05/08 với `thoi_diem_vn ≥ 2026-11-17` | Outcome (tự diễn đạt lại bài) | **25/314 = 8%**. Nếu tính người chỉ mở sổ thì 113/314 = 36% | Mẫu số công bằng với tính năng mới, không chia cho người đã nghỉ trước 17/11. Phải viết mới tính, mở tab không tính |
| 7 | **Sổ hiểu bài · Tỷ lệ viết lại sau nhận xét** | % ý có `so_lan_nho_nhan_xet ≥ 2` | 07 | Outcome (học từ phản hồi) | **36/101 ý = 36%** (16 người) | Viết lại sau khi Snoop nhận xét là dấu hiệu người học tiếp thu phản hồi chứ không viết cho xong |
| 8 | **Canh chừng · Hỏi lại cùng câu và độ trễ AI** | (a) % tin đang làm bài có `lan_hoi_thu_ve_cung_cau ≥ 2`; (b) p90 của `do_tre_ms` | 05 | Guardrail | (a) **26/219 = 12%**; (b) p90 = **4,7 giây** | Nếu đội được thưởng theo North Star và cố đẩy số tin với AI lên, thì số tin tăng cũng có thể do AI trả lời chưa trúng ý, người học phải hỏi lại. Hai chỉ số này bắt được chuyện đó |

**Activation:** sự kiện bắt đầu = dấu vết đầu tiên của người học ở file 02/04/05/07/08 trong cửa sổ N2 (từ 06/10), không dùng ngày tạo tài khoản · sự kiện activation = video xem hết đầu tiên (≥ 90% phần video đã phát, đã gộp đoạn trùng) · khung thời gian = 7 ngày.
*Phương án đối chiếu:* khung 1 ngày cho 77/534 = 14,4%, khung 3 ngày cho 110/534 = 20,6%. Chọn 7 ngày vì nội dung mở theo tuần. Mốc "xem hết" lấy theo lần ghi đoạn xem **cuối cùng** của video đó. Nếu lấy đúng lúc phần đã phát vừa vượt 90% thì ra 163/534 = 30,5% (lệch 9 người, là người xem lại video sau khi đã xem hết). Giữ 154 để khớp bảng `kpi_summary.csv`.

**Retention (6 thành phần):**
1. **Ai:** người học thật theo N1 (bỏ `dev`, `labcoach-k3`, `(không ghi)`), có ≥ 1 core action trong cửa sổ N2 (06/10–30/11).
2. **Mốc bắt đầu:** tuần có core action đầu tiên, không phải ngày tạo tài khoản.
3. **Hành vi tính là quay lại:** có core action trong tuần đó: mở video (`video_opened`), gửi tin tự viết, hoặc thao tác trong Sổ hiểu bài. Đăng nhập (`logged_in`) và lời AI tự hiện (file 06) **không** tính.
4. **Nhịp:** tuần (thứ Hai đến Chủ nhật), theo kết luận nhịp ở Chặng 1.
5. **Kỳ đo:** kỳ 1 = tuần ngay sau tuần bắt đầu. Báo thêm kỳ 2, kỳ 3 cho nhóm bắt đầu tuần 09–15/11.
6. **Mẫu số:** người có tuần bắt đầu ≤ 16–22/11, tức là đủ một tuần trọn để quan sát kỳ 1: **525 người**. Kết quả **217/525 = 41,3%**.
*Đối chiếu:* N5 của Hoàng Anh tính "quay lại" bằng mọi dấu vết tự làm, kể cả đăng nhập (file 02), và ra 227/531 = 42,7%. Gần như không đổi, vì người đã vào app thì hầu hết có mở video. Nhóm chọn bản core action cho metric này vì đăng nhập chưa phải giá trị. Còn N5 trả lời câu hỏi khác: đếm theo phiên hay theo ngày (theo phiên chỉ ra 26,9%).

**North Star:** số người học hiểu bài mỗi tuần (metric 1) · **Chỉ báo sớm:** activation 7 ngày (metric 2), vì người chưa từng xem hết một video thì không thể vào North Star · **Chỉ số canh chừng:** hỏi lại cùng câu và độ trễ AI (metric 8), cộng thêm tỷ lệ `video_ended` mà phần đã phát < 90%, để biết người học có đang tua cho "xong".

## Ba giả thuyết
1. **Người học tự gõ câu hỏi cho AI thì quay lại tuần sau nhiều hơn người chỉ xem video, vì AI gỡ được chỗ vướng nên họ học tiếp được bài sau.** Kiểm: so retention kỳ 1 của nhóm có ≥ 1 tin tự viết ở tuần đầu với nhóm không có. Lưu ý: đây là tương quan. Người chăm thì vừa hỏi nhiều vừa quay lại, nên cần so trong cùng nhóm lớp và cùng tuần bắt đầu.
2. **Người học viết ít nhất 1 ý trong Sổ hiểu bài thì xem hết nhiều video hơn ở tuần sau, vì tự diễn đạt lại ý làm lộ ra chỗ chưa hiểu, nên họ quay lại xem.** Kiểm: so số video xem hết ở tuần sau giữa người viết sổ và người chỉ mở sổ, cả hai nhóm đều hoạt động từ 17/11. Rủi ro: hiện mới có 25 người viết, mẫu quá nhỏ.
3. **Người học bỏ dở video nhiều nhất ở những đoạn mà tin hỏi AI cũng dồn lại, vì đó là đoạn khó. Hỏi AI xong thì họ xem tiếp nhiều hơn so với người không hỏi.** Kiểm: chồng đường "còn đang xem theo % video" (Phần B, Video) lên biểu đồ chấm vị trí hỏi AI (Phần B, Trợ giảng AI), nối qua `ngay_hoc`. Rồi so phần video đã xem của người có hỏi ở đoạn đó với người không hỏi.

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
| N2 | Ai là người hoạt động, trong khoảng thời gian nào | Có ≥1 dấu vết **tự làm** (file 02, 04, 05, 07, 08; bỏ file 06), **trong cửa sổ 06/10–30/11**, lúc cả 02, 04, 05 đều đang ghi | **589** người hoạt động · dùng trợ giảng AI **205/589 = 34,8%** | Lấy toàn bộ data (từ 16/09), không cắt cửa sổ | 674 người · dùng trợ giảng AI 291/674 = **43,2%** | Trước 06/10 file video 04 chưa ghi. Khi đó người chỉ xem video không để lại dấu vết, chỉ người chat mới "hiện ra". Vì vậy tỷ lệ dùng AI bị thổi lên **8,4 điểm %**. Tử số và mẫu số phải cùng khoảng thời gian. Đã kiểm thêm: trong cửa sổ, tính cả file 06 hay chỉ file 02 đều ra đúng 589 người. **Vậy chọn cửa sổ quan trọng hơn chọn file** |
| N3 | Thế nào là xem hết (và một lượt xem là gì) | Đơn vị: **cặp người × video**. Xem hết khi **hợp các đoạn đã phát (đoạn trùng tính 1 lần) ≥ 90%** độ dài video ở file 03 | **2.032/4.931 = 41,2%** cặp · **196/589 = 33,3%** người hoạt động có ≥1 video xem hết | (a) Có sự kiện `video_ended` · (b) cộng thẳng các đoạn, không khử trùng · (c) mẫu số là từng lượt mở | (a) 1.977/4.931 = 40,1% · (b) 2.090/4.931 = 42,4% · (c) 2.032/9.628 = 21,1% | `video_ended` chỉ báo video chạy tới giây cuối. **97 cặp có `video_ended` mà phát chưa tới 90%** (tua tới cuối), và 152 cặp xem ≥ 90% mà không có `video_ended`. Tổng lại hai luật lệch nhau ở 249 cặp, dù tỷ lệ chung gần nhau. Cộng thẳng thì 946 cặp vượt 100%, và 58 cặp được tính "xem hết" chỉ nhờ xem đi xem lại. Theo lượt mở thì một người mở lại video 3 lần bị tính 2 lần "bỏ dở" |
| N4 | Ai dùng Sổ hiểu bài, mẫu số | Người dùng = **viết ≥1 ý** (file 07 có chữ, hoặc 08 có `so_hieu_bai_reviewed`). Mẫu số = **người hoạt động từ 17/11** | **25/314 = 8,0%** | (a) Mở tab là dùng · (b) mẫu số là người hoạt động cả kỳ hoặc tổng tài khoản | Mở tab / hoạt động từ 17/11 = **113/314 = 36,0%** · viết / hoạt động cả kỳ = 25/589 = 4,2% · viết / tổng tài khoản = 25/2.036 = 1,2% | **88/113 người mở sổ không viết ý nào**: mở tab là output, viết lại ý mới gần core action. Người chỉ hoạt động trước 17/11 chưa từng thấy sổ, nên đưa họ vào mẫu số là phạt oan tính năng mới. Cùng một tính năng, con số đi từ 1,2% tới 36%, gấp 30 lần |
| N5 | Thế nào là quay lại | Đếm **số ngày có hoạt động** (02/04/05/07/08). Retention tuần 1 = có ≥1 ngày hoạt động ở tuần ngay sau tuần hoạt động đầu tiên | Retention tuần 1: **227/531 = 42,7%** · ≥2 ngày hoạt động: 400/589 = 67,9% | Đếm **số phiên** (`session_started`, file 02) | Retention tuần 1: **143/531 = 26,9%** · ≥2 phiên: 327/589 = 55,5% | Phiên không có điểm kết thúc: 75 `logged_out` trên 1.850 `logged_in`. **91 người chỉ có 1 phiên nhưng hoạt động ≥2 ngày**, tức để tab mở rồi quay lại học tiếp (có người 1 phiên mà học 9 ngày). 16 người hoạt động không có phiên nào. Ngược lại, 22 người có ≥2 phiên mà chỉ trong 1 ngày. Đếm phiên vừa bỏ sót vừa đếm thừa, và làm retention thấp đi **15,8 điểm %** |

> Lưu ý: dòng N1 ghi 674 người hoạt động là số **trên toàn bộ data**. Từ N2 trở đi, **số người hoạt động chính thức là 589** (cửa sổ 06/10–30/11). Mọi tỷ lệ trên dashboard dùng mẫu số này, trừ khi ghi khác.

### Luật bằng chữ cho N2–N5 (viết trước khi tính)

> Code tái lập: [`clean/n2_n5_forks.py`](clean/n2_n5_forks.py) (chạy trên [`clean/valid_learners.csv`](clean/valid_learners.csv) của N1). Bảng tỷ lệ xem theo từng cặp người × video, dùng cho bước kiểm tay 10 dòng: [`clean/n3_pair_coverage.csv`](clean/n3_pair_coverage.csv).

**N2 · Người hoạt động**
- Mốc ghi của từng file (sau lọc N1): 05 từ 16/09 · 02 từ 25/09 · **04 từ 06/10** · 06 từ 08/10 · 07, 08 từ 17/11.
- **Luật:** một tài khoản hợp lệ (N1) là "hoạt động" nếu có ≥1 dòng ở file 02, 04, 05, 07 hoặc 08, với thời điểm trong khoảng **06/10–30/11**.
- **Không tính file 06:** đó là lời AI tự hiện ra. Có 191 người có lời AI hiện ra nhưng chưa từng gửi tin nào.
- **Ai rơi ra khi cắt cửa sổ:** 85 người chỉ hoạt động trước 06/10 (64 người lớp 3A, 20 người 3B, 1 người 2B). Đây là cái giá của phương án chọn: chúng tôi không đo những người này, thay vì đo lệch họ.
- Trong cửa sổ, **không có ai** có tin chat hay dấu vết video mà thiếu dòng ở file 02. Câu hỏi "người chỉ có tin chat, không có phiên thì sao" chỉ xảy ra trước 25/09.

**N3 · Xem hết**
- **Luật:**
  1. Gom mọi `video_segments_flushed` của cùng (`ma_hv`, `video`).
  2. Tách `cac_doan_da_xem` thành các đoạn.
  3. Cắt đoạn vào khoảng [0, `do_dai_giay`], rồi **hợp các đoạn chồng nhau** (đoạn xem lại chỉ tính 1 lần).
  4. Chia tổng độ dài sau khi hợp cho `do_dai_giay`. **≥ 0,9 là xem hết.**
- **Bỏ 31 cặp** thuộc các video không có `do_dai_giay`.
- **Độ nhạy theo ngưỡng:** 80% → 42,5% · **90% → 41,2%** · 95% → 39,6%. Ngưỡng ít ảnh hưởng. Định nghĩa đơn vị (cặp hay lượt mở) ảnh hưởng gấp đôi.
- **Vì sao chọn 90%, không chọn 100%:** phần cuối video thường là lời chào hoặc màn kết. Người tắt khi còn vài giây vẫn được coi là đã xem hết.

**N4 · Người dùng Sổ hiểu bài**
- **Luật:** người dùng = có ≥1 dòng file 07 với `hoc_vien_viet` khác rỗng, hoặc ≥1 sự kiện `so_hieu_bai_reviewed` ở file 08.
- **Mẫu số:** người hoạt động N2 có ≥1 ngày hoạt động **từ 17/11**: 314 người, trong đó 308 người thuộc `AI20K Level 3-4`.
- **Đi sâu hơn:** 16/25 người viết đã nhờ nhận xét ≥2 lần (viết lại sau góp ý). Chỉ 5/25 người có câu trả lời khi ôn tập.
- Cả 25 người dùng đều thuộc `AI20K Level 3-4`. Nếu dashboard so sánh giữa các lớp, chỉ lớp này có dữ liệu.

**N5 · Quay lại**
- **Luật:** dùng tập ngày hoạt động của N2. Theo nhịp tuần đã chốt ở Chặng 1:
  - W0 = tuần (thứ Hai–Chủ nhật) có ngày hoạt động đầu tiên.
  - "Quay lại kỳ 1" = có ≥1 ngày hoạt động trong tuần W0 + 1.
- **Mẫu số:** người có W0 ≤ tuần 16/11, để tuần W0 + 1 (muộn nhất 23–29/11) nằm trọn trong data. Được 531 người.
- **Với đợt chính** (bắt đầu tuần 09/11, 352 người): retention tuần 1 là **43,5%** nếu tính theo ngày, và **25,3%** nếu tính theo phiên.

## Kiểm tay 10 cặp người × video (Bước 4)
**Cách chọn mẫu:** lấy ngẫu nhiên 10 cặp người × video (`seed = 20`) từ file 04, sau khi bỏ nhóm `dev`, `labcoach-k3`, `(không ghi)` và bỏ 6 video không có độ dài. Hạnh đọc từng dòng dấu vết và tự kết luận **trước**, rồi mới so với luật.

**Luật đang kiểm:** xem hết = tổng phần video đã phát (gộp các đoạn trong `cac_doan_da_xem`, đoạn trùng chỉ tính một lần) ≥ 90% `do_dai_giay`.

| Cặp | Mã HV × video | Dài (s) | Đọc tay (Hạnh) | Lý do đọc tay | Cộng thẳng các đoạn | Gộp đoạn trùng | `video_ended` | Luật ≥ 90% | Khớp |
|---|---|---|---|---|---|---|---|---|---|
| 1 | HV683AD6 × d11-r1-v04 | 216 | **Có** (~100%) | Xem rải rác qua 2 ngày, tua tới tua lui nhiều lần, nhưng các đoạn nối liền tới cuối và có `video_ended` | 171% | 100% | có | Có | ✅ |
| 2 | HV510052 × d04-r3-v01 | 233 | **Không** (~70%) | Dừng ở giây 163 rồi không xem tiếp. Hai ngày sau mở lại nhưng không phát | 70% | 70% | không | Không | ✅ |
| 3 | HV29842F × d08-r1-v03 | 220 | **Có** (~93%) | Các đoạn nối liền từ 0 tới giây 205.8, chỉ bỏ khoảng 14 giây cuối rồi rời trang. **Không có** `video_ended` | 203% | 93% | không | Có | ✅ |
| 4 | HVE3FF21 × d14-r1-v01 | 268 | **Không** (0%) | Mở 3 lần từ giây 0, không có đoạn nào được phát | 0% | 0% | không | Không | ✅ |
| 5 | HVA9758D × d02-r2-v03 | 174 | **Có** (~100%) | Phát liền 0→174 giây, dừng 1 lần giữa chừng, có `video_ended` | 100% | 100% | có | Có | ✅ |
| 6 | HVFA5331 × d14-r1-v06 | 252 | **Có** (~100%) | Phát liền tới cuối, thời gian thực khớp với độ dài video, có `video_ended` | 100% | 100% | có | Có | ✅ |
| 7 | HV54D5F1 × d01-r1-v05 | 277 | **Có** (~100%) | Xem trọn **2 lần** ở 2 ngày cách nhau 1 tuần, lần nào cũng có `video_ended` | 200% | 100% | có | Có | ✅ |
| 8 | HV726E51 × d02-r2-v04 | 186 | **Không** (0%) | Chỉ mở 1 lần, không phát | 0% | 0% | không | Không | ✅ |
| 9 | HVAB72D7 × d05-r2-v03 | 225 | **Có** (~100%) | Tua lại xem đoạn giữa 2 lần rồi xem tới cuối, có `video_ended` | 153% | 100% | có | Có | ✅ |
| 10 | HVC28786 × d03-r2-v01 | 229 | **Không** (~15%) | Lần 1 phát tới giây 38. Một tuần sau mở lại nhưng không phát | 17% | 17% | không | Không | ✅ |

**Khớp 10/10.**

**Ca đáng chú ý, cặp 3:** luật và đọc tay cùng kết luận "xem hết", nhưng cặp này **không có `video_ended`**. Nếu dùng phương án "xem hết = có `video_ended`" thì cặp này bị tính là bỏ dở. Đây là bằng chứng chọn phần đã phát thay vì `video_ended` ở N3. Cặp này cũng cho thấy ngưỡng là một lựa chọn: với ngưỡng 95%, cặp 3 sẽ thành "không".

**Rút ra từ kiểm tay:**
1. **Phải gộp đoạn trùng.** 4/10 cặp (1, 3, 7, 9) sẽ ra trên 100% nếu cộng thẳng các đoạn. Cặp 7 lên tới 200% vì xem lại trọn bài lần hai.
2. **Một lượt xem là một cặp người × video**, không phải mỗi lần mở. Cặp 1, 4, 7, 10 mở video từ 2 tới 3 lần. Nếu đếm theo lần mở, cặp 4 sẽ thành 3 lượt "bỏ dở", dù thật ra người học chưa hề xem.
3. **Mở mà không phát là hiện tượng phổ biến** (cặp 4, 8, và một phần cặp 2, 10). Mẫu số "đã mở video" vì vậy làm tỷ lệ xem hết thấp hơn so với mẫu số "đã thật sự phát ≥ 1 giây". Đây là thêm một phương án cho ngã rẽ N3.
4. **Log không ghi vị trí câu hỏi bật lên.** Chỉ có `tua_qua_cau_hoi` khi người học tua vượt qua câu hỏi. Để biết người học dừng ở câu hỏi giữa video (cặp 2, 5, 7, 9), Hạnh phải **mở đúng video đó trên app** và đối chiếu giây dừng với lúc câu hỏi hiện ra. Ở quy mô toàn bộ data thì không làm tay được. Đây là một sự kiện còn thiếu: cần ghi `cau_hoi_hien_ra` (giây, mã câu hỏi) và `cau_hoi_tra_loi` (đáp án chọn, đúng/sai).

## Đối chiếu với AI (Bước 4)
**Cách hỏi:** một agent Claude mới (Claude Code, Opus 5.5) chạy trên máy, không có bối cảnh gì về bài và không biết luật của nhóm. Agent chỉ được đọc các file trong `data/` (không đọc `docs/`, `work/`), và nhận nguyên văn hai câu hỏi dưới đây, không có gợi ý thêm. Data không rời khỏi phiên làm việc. Ngày hỏi: 03/12/2026.

<details>
<summary><b>Câu trả lời của AI (dán nguyên văn), bấm để mở</b></summary>

> ## Tóm tắt nhanh
>
> Câu trả lời ngắn: **khoảng 1/3 số người có mở video đã xem hết ít nhất một video (33%)**, và **khoảng 43% số người có hoạt động trong app đã nhắn cho trợ giảng AI ít nhất một lần**. Hai con số này thay đổi nhiều tùy cách định nghĩa "người học", "xem hết" và "dùng", nên bên dưới mình ghi rõ cách tính và mẫu số.
>
> ---
>
> ## Cách tính
>
> **"Người học" là ai?**
> - File `01_learners.csv` có 2.115 tài khoản. Mình bỏ 26 tài khoản nội bộ (nhóm `dev` và `labcoach-k3`), còn **2.089 tài khoản**.
> - Trong số đó chỉ **683 người có ít nhất một dấu vết hoạt động** trong các file log 02, 04, 05, 06, 07, 08. Khoảng 2/3 số tài khoản được tạo ra nhưng không để lại dấu vết nào. Vì vậy, lấy mẫu số là "tất cả tài khoản" thì tỉ lệ sẽ thấp hơn nhiều.
>
> **"Xem hết video" là gì?**
> - Mình gộp các đoạn đã xem thật (cột `cac_doan_da_xem` của sự kiện `video_segments_flushed`) rồi so với độ dài video trong `03_videos.csv`. **Một video được tính là "xem hết" khi các đoạn đã xem phủ ≥ 90% độ dài video.** Tua qua thì không được tính là đã xem.
> - Sự kiện `video_ended` cho kết quả gần giống: những lượt có `video_ended` phủ trung bình 97% video. Đổi ngưỡng 80% / 90% / 95% thì số người đổi rất ít (211 / 197 / 194 người).
>
> **"Dùng trợ giảng AI" là gì?**
> - Là **tự gửi ít nhất một tin** cho AI trong `05_tutor_chat.csv`, gồm hỏi Snoop, trả lời hoặc gọi tên bạn học AI.
> - Mình **không** tính `06_ai_classmate_messages.csv`, vì file đó ghi lúc AI tự lên tiếng. Người học chỉ nhận tin chứ không chủ động dùng.
>
> ---
>
> ## 1. Bao nhiêu % người học xem hết video?
>
> | Mẫu số | Đã xem hết ≥ 1 video | Tỉ lệ |
> |---|---|---|
> | 2.089 tài khoản | 197 | **9,4%** |
> | 591 người có mở ít nhất 1 video | 197 | **33%** |
> | 424 người có bấm phát và xem được một đoạn | 197 | **46%** |
>
> Nếu tính theo **lượt (người × video)**:
> - Có 4.982 lượt mở video, trong đó 2.033 lượt được xem hết, tức **41%**.
> - Riêng những lượt đã thật sự phát (có đoạn đã xem), tỉ lệ xem hết là **69%** (2.033 / 2.945).
> - Phần lớn bị mất ngay từ đầu: khoảng 40% lượt mở video không có đoạn nào được phát.
>
> "Xem hết **mọi** video mình đã mở" thì gần như không có ai: **chỉ 3 người**. Một nửa số người mở video chưa xem hết video nào (trung vị là 0 video).
>
> ## 2. Bao nhiêu % người học dùng trợ giảng AI?
>
> | Mẫu số | Đã nhắn AI ≥ 1 lần | Tỉ lệ |
> |---|---|---|
> | 2.089 tài khoản | 297 | **14%** |
> | 683 người có hoạt động | 297 | **43%** |
> | 591 người có mở video | 218 | **37%** |
>
> Mức độ dùng chênh nhau nhiều:
> - **81 người chỉ nhắn đúng 1 tin** rồi thôi.
> - 216 người nhắn từ 2 tin trở lên, 179 người nhắn từ 3 tin trở lên.
> - Trung vị là 3 tin/người, nhưng có người nhắn tới 72 tin.
> - 288 trong 297 người có hỏi thẳng trợ giảng Snoop.
>
> ---
>
> ## Ba điểm cần lưu ý khi đọc số
>
> 1. **Các file bắt đầu ghi từ những ngày khác nhau.** Chat với AI có từ 16/09, phiên dùng app từ 25/09, còn sự kiện video từ 06/10 (và một số ngày đầu chưa ghi đủ các đoạn đã xem). Lớp cũ (3A/3B) có dữ liệu chat từ tháng 9 nhưng việc xem video trước 06/10 thì không thấy. Vì vậy, so trực tiếp hai con số trên toàn bộ người học là chưa công bằng.
> 2. **So công bằng hơn:** chỉ xét khóa AI20K (1.083 tài khoản tạo ngày 05/11, nằm trọn trong thời gian các file đều đã ghi). Kết quả:
>    - **37%** người mở video đã xem hết ít nhất 1 video (183/499).
>    - **38%** người có hoạt động đã dùng trợ giảng AI (192/504).
>    - Tính trên toàn bộ tài khoản thì hai tỉ lệ lần lượt là 17% và 18%.
> 3. **Còn một số chỗ dữ liệu chưa đủ.** Có 6 video trong danh mục không có độ dài, nhưng không có lượt xem nào có ghi đoạn đã xem rơi vào 6 video này, nên kết quả không bị ảnh hưởng. Ngoài ra, một số lần ghi khi chuyển tab không kèm đoạn đã xem. Vì vậy tỉ lệ xem hết có thể hơi thấp hơn thực tế, chứ không bị thổi lên.

</details>

**Câu hỏi 1:** "Bao nhiêu % người học xem hết video?"
- **AI trả lời:** **33%** (197/591 người có mở video đã xem hết ≥ 1 video). AI cũng đưa thêm 9,4%, 46% và 41% theo lượt.
- **Số của chúng tôi:** **41,2%** lượt người × video được xem hết (2.032/4.931). Theo người thì là 196/589 = 33,3% người hoạt động (N2).
- **Giống nhau:** cách tính "xem hết" trùng với luật của nhóm: gộp đoạn trùng, ngưỡng 90%, không dùng `video_ended`. Theo lượt thì AI ra 41%, gần như bằng số của nhóm. AI cũng tự nêu được nhiều mẫu số, nên **AI có thấy ngã rẽ N3 và ngã rẽ mẫu số**.
- **Khác ở đâu:**
  1. **AI chọn con số chính khác.** AI đưa 33% theo người lên đầu, còn nhóm chọn 41% theo lượt. Câu hỏi "bao nhiêu % người học xem hết video" có thể hiểu theo cả hai cách. Nhóm chọn đơn vị lượt cho thẻ Video vì thẻ này đo **chất lượng nội dung video** (video có giữ được người xem không). Mức độ của từng người thì nằm ở activation và North Star.
  2. **AI giữ nhóm `(không ghi)`.** AI chỉ bỏ `dev` và `labcoach-k3`. Nhóm `(không ghi)` có 47 tài khoản tạo tay cùng ngày 15/09 và có hành vi giống thử hệ thống. AI không xét nhóm này nên mẫu số lệch 9 người (683 so với 674). Đây là **ngã rẽ N1 mà AI bỏ qua**.
  3. **AI có một khẳng định chưa có bằng chứng:** "một số ngày đầu chưa ghi đủ các đoạn đã xem". AI không đưa số nào để chứng minh, nên nhóm không dùng câu này.
- **Bên nào đúng hơn:** về cách tính "xem hết" thì hai bên tương đương. Nhóm đúng hơn ở **lọc tài khoản**. Ngoài ra, nhóm đã **kiểm tay 10/10** để chứng minh luật, còn AI không kiểm tay.

**Câu hỏi 2:** "Bao nhiêu % người học dùng trợ giảng AI?"
- **AI trả lời:** **43%** (297/683 người hoạt động có nhắn AI ≥ 1 lần).
- **Số của chúng tôi:** **29,7%** (175/589 người hoạt động có ≥ 1 **tin tự viết**). Nếu tính cả tin bấm nút thì 205/589 = 34,8%.
- **Khác ở đâu:**
  1. **AI không tách tin do bấm nút.** Câu "giải thích giúp mình đoạn này…" và "Vì sao mình chọn sai câu này?" là do app tự điền, chiếm 24% số tin. Nhóm kiểm lại trên cùng tập tài khoản của AI: **30/297 người chỉ có tin bấm nút**, chưa từng tự gõ câu nào. AI vẫn tính họ là "dùng trợ giảng AI". Đây là **lỗi lớn nhất**: AI đếm output (có tin gửi đi) chứ không đếm hành vi chủ động.
  2. **AI giữ nhóm `(không ghi)`**, giống câu 1.
  3. **AI thấy ngã rẽ N2 nhưng không áp dụng.** AI tự nhắc rằng chat ghi từ 16/09 còn video từ 06/10, và nói "so trực tiếp là chưa công bằng". Nhưng con số chính vẫn tính trên toàn kỳ. Mẫu số 683 của AI có 87 người chỉ hoạt động trước 06/10 (còn 85 người sau khi bỏ `(không ghi)`, khớp N2): lúc đó chỉ người chat mới để lại dấu vết, nên tỷ lệ dùng AI bị thổi lên.
  4. **AI nói đúng một điểm:** AI tự loại file 06 khỏi "dùng AI" vì đó là lời AI tự nói. Nhóm kiểm lại: kể cả khi tính file 06 vào mẫu số "người hoạt động" thì vẫn là 683, vì không ai chỉ có dấu vết ở file 06. Chỗ này AI không sai.
- **Từ 43% của AI xuống 29,7% của nhóm, từng bước một:**

  | Bước | Người dùng AI / người hoạt động | Tỷ lệ |
  |---|---|---|
  | Số của AI (bỏ `dev`, `labcoach-k3`; toàn kỳ; tính cả tin bấm nút) | 297/683 | 43,5% |
  | + bỏ `(không ghi)` (N1) | 291/674 | 43,2% |
  | + chỉ tính trong cửa sổ 06/10–30/11 (N2) | 205/589 | 34,8% |
  | + bỏ người chỉ có tin bấm nút | **175/589** | **29,7%** |

  Bước làm số đổi nhiều nhất là **N2 (−8,4 điểm %)**, rồi tới **bỏ tin bấm nút (−5,1 điểm %)**. Lọc tài khoản gần như không đổi tỷ lệ.
- **Bên nào đúng hơn:** nhóm đúng hơn, theo tiêu chí *"dùng" phải là người học chủ động, tử số và mẫu số cùng một khoảng thời gian*. Đề cũng yêu cầu thẻ "dùng trợ giảng AI" ghi rõ có tính tin bấm nút hay không. Ở Chặng 3, nhóm sẽ dùng bộ nhãn A để bỏ thêm tin `coc_loc` (chào, "ok"), nên con số có thể còn giảm.

**Nhận xét chung:** AI giỏi hơn nhóm nghĩ. AI tự nêu được nhiều mẫu số, tự gộp đoạn trùng, tự bỏ file 06. Nhưng AI **chỉ thấy những ngã rẽ lộ ra trong cấu trúc data** (cột, file, mốc thời gian), và kể cả khi thấy (N2) thì AI cũng chỉ ghi chú chứ **không đổi con số chính**. AI **không thấy những ngã rẽ phải đọc nội dung mới biết**: câu nào là do bấm nút, nhóm tài khoản nào có hành vi giống thử hệ thống. Đó là phần nhóm phải tự quyết.

## Dashboard (Bước 5)

**Ảnh dashboard:** `dashboard/dashboard.png` · **Nguồn:** [`dashboard/dashboard.html`](dashboard/dashboard.html) (mở bằng trình duyệt; chỉ chứa số đã tổng hợp)

**Bảng tổng hợp đầu vào (Hoàng Anh):** [`dashboard/hoang-anh-data/README.md`](dashboard/hoang-anh-data/README.md) · CSV nguồn không chứa mã học viên hay văn bản gốc.

### A. Tổng quan (tối đa 6 thẻ)

| Thẻ | Con số | Định nghĩa | Mẫu số | Output hay outcome | So với gì |
|---|---|---|---|---|---|
| 1. Người học hiểu bài mỗi tuần (North Star) | **26 người** (23–29/11) | Trong tuần xem hết ≥ 1 video VÀ có ≥ 1 ý tự tạo (tin tự gõ hoặc ý trong Sổ) | Đếm người, không chia | Outcome | 3 tuần: 55 → 45 → 26, giảm 53% so với tuần 09–15/11 |
| 2. Kích hoạt 7 ngày | **154/534 = 28,8%** | Xem hết video đầu tiên trong 7 ngày kể từ dấu vết đầu tiên | Người hoạt động có dấu vết đầu tiên ≤ 23/11 | Outcome | Bắt đầu trước 17/11: 150/515 = 29,1% · bắt đầu 17–23/11: 4/19 = 21,1% (**mẫu nhỏ**, không kết luận) |
| 3. Quay lại tuần sau | **217/525 = 41,3%** | Có core action ở tuần ngay sau tuần bắt đầu | Người có tuần bắt đầu ≤ 16–22/11 | Outcome | Tuần bắt đầu đến 09–15/11: 204/500 = 40,8% · tuần 16–22/11: 13/25 = 52,0% (**mẫu nhỏ**, không kết luận) |
| 4. Video được xem hết | **2.032/4.931 = 41,2%** | Phần đã phát ≥ 90% độ dài, đã gộp đoạn trùng | Cặp người × video có mở, video có độ dài | Output | Cặp mở lần đầu trước 17/11: 1.290/3.366 = 38,3% · từ 17/11: 742/1.565 = 47,4% (+9,1 điểm) |
| 5. Tự gõ câu hỏi cho trợ giảng AI | **175/589 = 29,7%** | Có ≥ 1 tin tự gõ, bỏ câu do nút tự điền | 589 người hoạt động | Output | Trước 17/11: 116/515 = 22,5% · từ 17/11: 81/314 = 25,8% (+3,3 điểm), mỗi kỳ chia cho người hoạt động trong kỳ đó. Nhãn Chặng 3: 28/166 tin tự gõ trong mẫu (16,9%) là cộc lốc/ngoài bài |
| 6. Viết ý trong Sổ hiểu bài | **25/314 = 8%** | Viết ≥ 1 ý trong sổ | 314 người hoạt động từ 17/11 | Outcome | Mở sổ 113/314 = 36%: chỉ 1 trong 4 người mở có viết |

**Canh chừng** (dòng nhỏ dưới 6 thẻ): hỏi lại cùng câu 26/219 = 12% tin đang làm bài · độ trễ AI p90 = 4,7 giây.

**Đọc so sánh trước/từ 17/11:** 17/11 là ngày Sổ hiểu bài ra mắt. Chênh lệch là **tương quan**, chưa phải tác động của Sổ: người còn học sau 17/11 có thể là người chăm hơn. Thẻ 2 và 3 có mẫu sau 17/11 quá nhỏ (19 và 25 người) vì hầu hết người học bắt đầu từ trước. Cách chia: thẻ 2 theo ngày có dấu vết đầu tiên; thẻ 3 theo tuần bắt đầu; thẻ 4 theo ngày mở video lần đầu của cặp; thẻ 5 theo người hoạt động trong từng giai đoạn (06/10–16/11 và 17/11–30/11).

### B. Theo tính năng
- **Video · người học bỏ dở ở đâu?** Đường "% lượt còn đang phát tại từng mốc độ dài video", mẫu số 4.931 cặp người × video có mở (04 + 03, gộp đoạn trùng). Rơi nhiều nhất **ngay sau khi mở**: 1.996/4.931 (40%) mở mà không phát giây nào, chỉ 56% phát từ đầu video. Đã phát thì 10% đầu rơi thêm ~5 điểm (còn 51%), rồi gần như phẳng tới 90% (43%), vài % cuối rơi thêm ~3 điểm (40%). *Đối chiếu bảng Hoàng Anh* (`video_dropoff.csv`): bảng đó đếm cặp có **tổng phần đã xem ≥ X%** (cộng dồn, mốc 90% = 2.032 khớp thẻ 4); biểu đồ đếm cặp **đang phát tại vị trí X%**, trả lời thẳng câu "bỏ ở đâu". Hai cách khác định nghĩa, không mâu thuẫn.
- **Trợ giảng AI · hỏi ở đoạn nào của bài?** Biểu đồ chấm, mỗi chấm là 1 tin tự gõ (bỏ câu do nút), trục ngang % độ dài video, trục dọc ngày học: 838 tin của 155 người (05, kênh `video_question`, nối độ dài qua tên file lời giảng ↔ mã video ở 03). Tin dồn ở **hai đầu video**: 230 tin ở 0–10% (183 tin ở đúng giây 0) và 201 tin ở 90–100% (154 tin ở 94–98%); giữa bài mỗi khúc 10% chỉ 29–73 tin. Ngày 16–25 không có tin nào. *Đối chiếu* `ai_question_positions.csv`: 846 tin không phải nút, khớp số trước khi nối độ dài.
- **Sổ hiểu bài · từ 17/11 ai dùng, dùng tới đâu?** Cột theo ngày 17–30/11: người mở sổ (08), người viết ý và người viết lại sau nhận xét (07). Cả kỳ: 113 người mở → 25 viết → 16 viết lại, trên 314 người hoạt động từ 17/11. Mỗi ngày thường chỉ 4–10 người mở, 0–4 người viết; **ngày 27/11 vọt lên 45 người mở**, 9 viết, 7 viết lại (data không ghi lý do). Ai đã viết thì phần lớn viết lại: 16/25. *Đối chiếu* `notebook_daily.csv`: số người viết mỗi ngày khớp; số người mở lệch 0–2 vì bảng đó đếm cả người viết mà không có sự kiện mở.

### C. Phân nhóm người dùng (điền ở Chặng 4)

**Bảng tổng hợp của Hoàng Anh:** [`dashboard/hoang-anh-data/segment_summary.csv`](dashboard/hoang-anh-data/segment_summary.csv) · mã bốn Pro User và số đếm kiểm tra: [`dashboard/hoang-anh-data/pro_user_roster.csv`](dashboard/hoang-anh-data/pro_user_roster.csv).

### Ba insight

| # | Điều thấy (có số) | Vì sao có thể như vậy | Nên làm gì hoặc kiểm gì tiếp |
|---|---|---|---|
| 1 | **Chỗ rơi lớn nhất của video là trước khi xem:** 1.996/4.931 lượt mở (40%) không phát giây nào, trong khi người đã xem qua 10% đầu thì phần lớn xem gần hết (51% ở mốc 10% → 43% ở mốc 90%). | (a) Người học mở video để lướt danh sách hoặc xem slide, chưa định học; (b) app ghi `video_opened` cả khi chỉ chuyển trang, nên số "mở" bị thổi phồng; (c) học viên vào trễ, video cũ không còn cần. | **Kiểm trước:** `video_opened` có ghi khi người học tự bấm hay khi app tự chuyển trang (Chặng 1 đã thấy dấu vết có thể nói sai ở dòng 1a). Nếu là bấm thật: thử nút "xem 2 phút đầu" hoặc tóm tắt ngắn trước video, đo tỷ lệ phát trong lượt mở. |
| 2 | **Người tự gõ hỏi AI ngay tuần đầu quay lại tuần sau nhiều hơn:** 56/101 = 55,4% so với 161/424 = 38,0% ở người không tự gõ. Trong nhóm bắt đầu tuần 09–15/11 (nhóm lớn nhất): 46/76 = 60,5% so với 102/272 = 37,5%. | Hỏi AI gỡ được chỗ vướng nên học tiếp (giả thuyết 1), **hoặc** người chăm vốn vừa hỏi nhiều vừa quay lại. Ở nhóm bắt đầu 02–08/11 không thấy khác biệt (8/12 so với 37/56), nhóm 12–18/10 quá nhỏ. | **Giả thuyết 1: đúng một phần.** Tương quan có thật ở nhóm lớn nhất nhưng không đều giữa các nhóm, chưa phải nhân quả. Kiểm tiếp: so trong cùng nhóm lớp; thử nhắc hỏi AI ở cuối video cho một nửa người mới, so retention. |
| 3 | **Tin hỏi AI dồn ở hai đầu video, không ở giữa bài:** 230/838 tin ở 0–10% (183 tin ở đúng giây 0) và 154 tin ở 94–98% độ dài. Cụm cuối trùng đoạn biểu đồ video rơi thêm ~3 điểm. | Gần cuối video có câu hỏi kiểm tra hiện ra, người học hỏi AI khi làm câu đó; giây 0 có thể là hỏi trước khi phát, hoặc app ghi 0 khi không lấy được vị trí. | **Giả thuyết 3: chưa đủ data.** App có câu hỏi giữa/cuối video nhưng log **không ghi** sự kiện câu hỏi hiện ra và trả lời (thiếu `cau_hoi_hien_ra`, `cau_hoi_tra_loi`, đã nêu ở kiểm tay). Đề xuất thêm tracking này, và kiểm tin ở giây 0 có kèm `video_opened` ngay trước không. |

Giả thuyết ở Bước 1 được kiểm: **Giả thuyết 1 đúng một phần** (insight 2: tương quan có ở nhóm lớn nhất, không đều giữa các nhóm, chưa phải nhân quả). **Giả thuyết 3 chưa đủ data** (insight 3: thiếu sự kiện câu hỏi hiện ra). **Giả thuyết 2 chưa đủ data**: mới 25 người viết Sổ trong 14 ngày.
