# Chặng 2 · Đo và dựng dashboard

## Bộ metric (Bước 1)

> **Nháp v1 (Hạnh).** Số trong cột "Số nháp" tính tạm với bộ lọc: bỏ `dev`, `labcoach-k3`, `(không ghi)` (còn 2.036 tài khoản, trong đó 674 có hoạt động). Khi Hoàng Anh chốt N1–N5 thì chạy lại số. Định nghĩa dùng chung trong bảng:
> - **Người hoạt động:** có ít nhất 1 dòng ở file 02, 04, 05 hoặc 08. **Không** tính file 06 vì đó là AI tự nói.
> - **Xem hết:** phần video đã thật sự phát ≥ 90% `do_dai_giay`, sau khi gộp đoạn trùng. **Không** dùng `video_ended`.
> - **Tin tự viết:** tin trong file 05, bỏ hai câu do nút tự điền.

| # | Metric | Định nghĩa | Tính từ file và cột nào | Output hay outcome | Số nháp | Vì sao chọn |
|---|---|---|---|---|---|---|
| 1 | **North Star · Người học hiểu bài mỗi tuần** | Số người trong tuần vừa **xem hết ≥ 1 video** VÀ có **≥ 1 hành động tự tạo ý**: tin tự viết cho AI, hoặc 1 ý viết trong Sổ hiểu bài | 04 (`cac_doan_da_xem`) + 03 (`do_dai_giay`); 05 (`cau_hoc_vien_viet`, bỏ câu do nút); 07 (`tao_luc_vn`) | Outcome (gần nhất có thể đo) | Tuần 09–15/11: **55**; 16–22/11: **45**; 23–29/11: **26** | Ghép "tiếp nhận bài" với "tự xử lý bài", là hai vế của core action. Không gian được bằng cách bấm nút hỏi hay để video chạy, vì cả hai vế đều đã lọc hai kiểu đó |
| 2 | **Activation** | % người hoạt động có video xem hết đầu tiên trong vòng **7 ngày** kể từ dấu vết đầu tiên | 02/04/05/08 (`thoi_diem_vn` sớm nhất) → 04 + 03 | Outcome (giá trị đầu tiên) | **150/619 = 24%**. Mẫu số là người có dấu vết đầu tiên ≤ 23/11, để ai cũng đủ 7 ngày quan sát | Không dùng `ngay_tao_tai_khoan` làm mốc vì tài khoản được tạo hàng loạt. "Mở video" chưa phải giá trị, phải xem hết mới tính |
| 3 | **Retention tuần kỳ 1** (đủ 6 thành phần ở dưới) | % người có core action ở tuần T+1, trong số người có core action đầu tiên ở tuần T | 04 (`video_opened`), 05 (tin tự viết), 08 | Outcome trung gian | **216/601 = 36%** | Nhịp học theo đợt mở bài, đã thấy ở Chặng 1. Đo theo tuần thì người học "đúng nhịp", ví dụ vào 2 buổi mỗi tuần, không bị tính là rời bỏ |
| 4 | **Video · Tỷ lệ xem hết** | Số cặp người × video xem hết / số cặp người × video có mở | 04 + 03 | Output (mức tiếp nhận) | **2.032/4.962 = 41%**. Nếu dùng `video_ended` thì ra 1.977/4.962 = 40%. Hai con số gần nhau nhưng tập người lệch: 97 cặp có `video_ended` mà chưa phát tới 90%; 152 cặp xem ≥ 90% mà không có `video_ended` | Mỗi cặp người × video tính một lượt. Đây là metric chính của tính năng Video, và Phần B dùng nó để vẽ đường "bỏ dở ở đâu" |
| 5 | **Trợ giảng AI · Tỷ lệ người tự hỏi AI** | % người hoạt động có ≥ 1 tin tự viết (bỏ câu do nút) | 05 | Output (mức chủ động) | **261/674 = 39%**. Nếu tính cả tin bấm nút thì 291/674 = 43% | Tách người chủ động khỏi người chỉ bấm nút: 24% số tin là câu do nút sinh. Chặng 3 sẽ bỏ thêm tin cộc lốc/ngoài bài |
| 6 | **Sổ hiểu bài · Tỷ lệ viết ý** | % người hoạt động **từ 17/11** đã viết ≥ 1 ý trong sổ | 07 (`ma_hv`), mẫu số từ 02/04/05/08 với `thoi_diem_vn ≥ 2026-11-17` | Outcome (tự diễn đạt lại bài) | **25/314 = 8%**. Nếu tính người chỉ mở sổ thì 113/314 = 36% | Mẫu số công bằng với tính năng mới, không chia cho người đã nghỉ trước 17/11. Phải viết mới tính, mở tab không tính |
| 7 | **Sổ hiểu bài · Tỷ lệ viết lại sau nhận xét** | % ý có `so_lan_nho_nhan_xet ≥ 2` | 07 | Outcome (học từ phản hồi) | **36/101 ý = 36%** (16 người) | Viết lại sau khi Snoop nhận xét là dấu hiệu người học tiếp thu phản hồi chứ không viết cho xong |
| 8 | **Canh chừng · Hỏi lại cùng câu và độ trễ AI** | (a) % tin đang làm bài có `lan_hoi_thu_ve_cung_cau ≥ 2`; (b) p90 của `do_tre_ms` | 05 | Guardrail | (a) **26/219 = 12%**; (b) p90 = **4,7 giây** | Nếu đội được thưởng theo North Star và cố đẩy số tin với AI lên, thì số tin tăng cũng có thể do AI trả lời chưa trúng ý, người học phải hỏi lại. Hai chỉ số này bắt được chuyện đó |

**Activation:** sự kiện bắt đầu = dấu vết đầu tiên của người học ở file 02/04/05/08, không dùng ngày tạo tài khoản · sự kiện activation = video xem hết đầu tiên (≥ 90% phần video đã phát, đã gộp đoạn trùng) · khung thời gian = 7 ngày.
*Phương án đối chiếu:* khung 1 ngày cho 75/619 = 12%, khung 3 ngày cho 108/619 = 17%. Chọn 7 ngày vì nội dung mở theo tuần.

**Retention (6 thành phần):**
1. **Ai:** người học thật, đã bỏ `dev`, `labcoach-k3`, `(không ghi)` (chờ N1 chốt), và có ≥ 1 core action.
2. **Mốc bắt đầu:** tuần có core action đầu tiên, không phải ngày tạo tài khoản.
3. **Hành vi tính là quay lại:** có core action trong tuần đó: mở video (`video_opened`), gửi tin tự viết, hoặc thao tác trong Sổ hiểu bài. Đăng nhập (`logged_in`) và lời AI tự hiện (file 06) **không** tính.
4. **Nhịp:** tuần (thứ Hai đến Chủ nhật), theo kết luận nhịp ở Chặng 1.
5. **Kỳ đo:** kỳ 1 = tuần ngay sau tuần bắt đầu. Báo thêm kỳ 2, kỳ 3 cho nhóm bắt đầu tuần 09–15/11.
6. **Mẫu số:** người có tuần bắt đầu ≤ 16–22/11, tức là đủ một tuần trọn để quan sát kỳ 1. Hiện có 601 người.
*Đối chiếu:* nếu tính "quay lại" bằng mọi dấu vết, kể cả đăng nhập, thì ra 226/616 = 37%. Gần như không đổi, vì người đã vào app thì hầu hết có mở video.

**North Star:** số người học hiểu bài mỗi tuần (metric 1) · **Chỉ báo sớm:** activation 7 ngày (metric 2), vì người chưa từng xem hết một video thì không thể vào North Star · **Chỉ số canh chừng:** hỏi lại cùng câu và độ trễ AI (metric 8), cộng thêm tỷ lệ `video_ended` mà phần đã phát < 90%, để biết người học có đang tua cho "xong".

## Ba giả thuyết
1. **Người học tự gõ câu hỏi cho AI thì quay lại tuần sau nhiều hơn người chỉ xem video, vì AI gỡ được chỗ vướng nên họ học tiếp được bài sau.** Kiểm: so retention kỳ 1 của nhóm có ≥ 1 tin tự viết ở tuần đầu với nhóm không có. Lưu ý: đây là tương quan. Người chăm thì vừa hỏi nhiều vừa quay lại, nên cần so trong cùng nhóm lớp và cùng tuần bắt đầu.
2. **Người học viết ít nhất 1 ý trong Sổ hiểu bài thì xem hết nhiều video hơn ở tuần sau, vì tự diễn đạt lại ý làm lộ ra chỗ chưa hiểu, nên họ quay lại xem.** Kiểm: so số video xem hết ở tuần sau giữa người viết sổ và người chỉ mở sổ, cả hai nhóm đều hoạt động từ 17/11. Rủi ro: hiện mới có 25 người viết, mẫu quá nhỏ.
3. **Người học bỏ dở video nhiều nhất ở những đoạn mà tin hỏi AI cũng dồn lại, vì đó là đoạn khó. Hỏi AI xong thì họ xem tiếp nhiều hơn so với người không hỏi.** Kiểm: chồng đường "còn đang xem theo % video" (Phần B, Video) lên biểu đồ chấm vị trí hỏi AI (Phần B, Trợ giảng AI), nối qua `ngay_hoc`. Rồi so phần video đã xem của người có hỏi ở đoạn đó với người không hỏi.

## Lọc tài khoản (Bước 2)
Lọc những nhóm nào, dựa vào cột hay hành vi nào, bao nhiêu tài khoản, các số chính đổi bao nhiêu:

## Năm ngã rẽ (Bước 3)

| # | Ngã rẽ | Phương án chọn | Số | Phương án bỏ | Số | Vì sao chọn |
|---|---|---|---|---|---|---|
| N1 | Lọc tài khoản | | | | | |
| N2 | Ai là người hoạt động, trong khoảng thời gian nào | | | | | |
| N3 | Thế nào là xem hết (và một lượt xem là gì) | | | | | |
| N4 | Ai dùng Sổ hiểu bài, mẫu số | | | | | |
| N5 | Thế nào là quay lại | | | | | |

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
- **Số của chúng tôi:** **41%** lượt người × video được xem hết (2.032/4.962). Theo người thì là 196/674 = 29% người hoạt động.
- **Giống nhau:** cách tính "xem hết" trùng với luật của nhóm: gộp đoạn trùng, ngưỡng 90%, không dùng `video_ended`. Theo lượt thì AI ra 41%, gần như bằng số của nhóm. AI cũng tự nêu được nhiều mẫu số, nên **AI có thấy ngã rẽ N3 và ngã rẽ mẫu số**.
- **Khác ở đâu:**
  1. **AI chọn con số chính khác.** AI đưa 33% theo người lên đầu, còn nhóm chọn 41% theo lượt. Câu hỏi "bao nhiêu % người học xem hết video" có thể hiểu theo cả hai cách. Nhóm chọn đơn vị lượt cho thẻ Video vì thẻ này đo **chất lượng nội dung video** (video có giữ được người xem không). Mức độ của từng người thì nằm ở activation và North Star.
  2. **AI giữ nhóm `(không ghi)`.** AI chỉ bỏ `dev` và `labcoach-k3`. Nhóm `(không ghi)` có 47 tài khoản tạo tay cùng ngày 15/09 và có hành vi giống thử hệ thống. AI không xét nhóm này nên mẫu số lệch 9 người (683 so với 674). Đây là **ngã rẽ N1 mà AI bỏ qua**.
  3. **AI có một khẳng định chưa có bằng chứng:** "một số ngày đầu chưa ghi đủ các đoạn đã xem". AI không đưa số nào để chứng minh, nên nhóm không dùng câu này.
- **Bên nào đúng hơn:** về cách tính "xem hết" thì hai bên tương đương. Nhóm đúng hơn ở **lọc tài khoản**. Ngoài ra, nhóm đã **kiểm tay 10/10** để chứng minh luật, còn AI không kiểm tay.

**Câu hỏi 2:** "Bao nhiêu % người học dùng trợ giảng AI?"
- **AI trả lời:** **43%** (297/683 người hoạt động có nhắn AI ≥ 1 lần).
- **Số của chúng tôi:** **39%** (261/674 người hoạt động có ≥ 1 **tin tự viết**). Nếu tính cả tin bấm nút thì 291/674 = 43%.
- **Khác ở đâu:**
  1. **AI không tách tin do bấm nút.** Câu "giải thích giúp mình đoạn này…" và "Vì sao mình chọn sai câu này?" là do app tự điền, chiếm 24% số tin. Nhóm kiểm lại trên cùng tập tài khoản của AI: **30/297 người chỉ có tin bấm nút**, chưa từng tự gõ câu nào. AI vẫn tính họ là "dùng trợ giảng AI". Đây là **lỗi lớn nhất**: AI đếm output (có tin gửi đi) chứ không đếm hành vi chủ động.
  2. **AI giữ nhóm `(không ghi)`**, giống câu 1.
  3. **AI nói đúng một điểm:** AI tự loại file 06 khỏi "dùng AI" vì đó là lời AI tự nói. Nhóm kiểm lại: kể cả khi tính file 06 vào mẫu số "người hoạt động" thì vẫn là 683, vì không ai chỉ có dấu vết ở file 06. Chỗ này AI không sai.
- **Bên nào đúng hơn:** nhóm đúng hơn, theo tiêu chí *"dùng" phải là người học chủ động*. Đề cũng yêu cầu thẻ "dùng trợ giảng AI" ghi rõ có tính tin bấm nút hay không. Ở Chặng 3, nhóm sẽ dùng bộ nhãn A để bỏ thêm tin `coc_loc` (chào, "ok"), nên con số có thể còn giảm.

**Nhận xét chung:** AI giỏi hơn nhóm nghĩ. AI tự nêu được nhiều mẫu số, tự gộp đoạn trùng, tự bỏ file 06. Nhưng AI **chỉ thấy những ngã rẽ lộ ra trong cấu trúc data** (cột, file, mốc thời gian). AI **không thấy những ngã rẽ phải đọc nội dung mới biết**: câu nào là do bấm nút, nhóm tài khoản nào có hành vi giống thử hệ thống. Đó là phần nhóm phải tự quyết.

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
