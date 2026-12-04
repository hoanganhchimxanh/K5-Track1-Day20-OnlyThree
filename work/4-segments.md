# Chặng 4 · Phân nhóm, Pro User, trả lời sếp

## Phân nhóm người dùng

**Tập phân tích:** 589 người hoạt động theo N2, thuộc allowlist N1; cửa sổ 06/10–30/11/2026. Ngày hoạt động hợp từ file 02, 04, 05, 07, 08; không tính file 06 vì đó là lời AI tự hiện. Tuần hoạt động là tuần ISO từ thứ Hai đến Chủ nhật.

| Nhóm | Định nghĩa tính được | Số người | % trên 589 người hoạt động |
|---|---|---:|---:|
| **Ghé qua** | Tập người hoạt động còn lại sau khi xếp Học đều và Pro: <3 ngày hoạt động, hoặc chỉ hoạt động trong 1 tuần. | 323 | 54,8% |
| **Học đều** | Có hoạt động trong ≥3 ngày và ≥2 tuần khác nhau, nhưng chưa đạt tiêu chí Pro. | 221 | 37,5% |
| **Pro user** | Có hoạt động trong ≥5 ngày và ≥3 tuần; đồng thời có ≥3 tin tự viết (bỏ hai mẫu nút đã biết) **hoặc** đã viết/nhờ nhận xét ≥1 ý Sổ hiểu bài từ 17/11. | 45 | 7,6% |

Các nhóm loại trừ nhau và cộng lại thành 589. Đây là ngưỡng định lượng để chọn người đọc sâu, không phải nhãn “học giỏi”. Tiêu chí Pro có dùng hành vi AI/Sổ, nên chênh lệch giữa nhóm ở hai tính năng đó mang tính mô tả, không phải bằng chứng độc lập về hiệu quả.

## So sánh ba tính năng giữa các nhóm

| Nhóm | Video: có ≥1 cặp xem hết | Video: cặp xem hết TB/người | Trợ giảng AI: người có tin tự viết | Tin tự viết | Trả lời bạn học AI | Sổ: viết/nhờ nhận xét¹ |
|---|---:|---:|---:|---:|---:|---:|
| Ghé qua | 42/323 (13,0%) | 0,5 | 59/323 (18,3%) | 220 | 3 | 6/85 (7,1%) |
| Học đều | 114/221 (51,6%) | 5,0 | 74/221 (33,5%) | 393 | 76 | 12/186 (6,5%) |
| Pro user | 40/45 (88,9%) | 17,1 | 42/45 (93,3%) | 497 | 88 | 7/43 (16,3%) |

¹ Mẫu số Sổ là số người trong nhóm có hoạt động từ ngày Sổ ra mắt 17/11; lần lượt 85, 186, 43 (tổng 314), không phải toàn bộ nhóm. Người dùng Sổ = có chữ trong file 07 hoặc sự kiện `so_hieu_bai_reviewed` ở file 08. Tin tự viết AI loại hai câu do nút tự điền nhưng chưa loại `coc_loc`/`ngoai_bai`; vì vậy đây là số chủ động thô, không phải số tin học sâu. Video dùng luật N3: hợp đoạn phát ≥90%, đơn vị cặp người × video.

Bảng tổng hợp không có mã học viên hay nội dung gốc: [`dashboard/hoang-anh-data/segment_summary.csv`](dashboard/hoang-anh-data/segment_summary.csv). Bảng này là đầu vào Phần C Dashboard.

## Kiểm tra bốn Pro User

Chọn bốn người đứng đầu theo số ngày hoạt động, số tuần hoạt động, rồi tổng hành vi tự viết AI/Sổ và số video xem hết; mọi người đều thuộc `AI20K Level 3-4` trong allowlist N1. Không có tài khoản `dev`, `labcoach-k3` hay `(không ghi)`.

| # | Mã HV | Ngày hoạt động | Tuần hoạt động | Video mở (cặp) | Video xem hết | Tin tự viết | Tin bấm nút | Trả lời bạn học AI | Sổ (ý viết + lượt nhận xét) | Người đọc sâu |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | HV34D7BF | 17 | 5 | 35 | 6 | 18 | 4 | 3 | 0 | Thùy Dung |
| 2 | HV365409 | 17 | 3 | 82 | 79 | 15 | 1 | 0 | 0 | Thùy Dung |
| 3 | HV9C72DE | 16 | 3 | 32 | 24 | 11 | 7 | 5 | 0 | Hoàng Anh |
| 4 | HVFE6ABE | 15 | 3 | 57 | 53 | 23 | 28 | 4 | 48 | Hồng Hạnh |

Danh sách hồ sơ, chỉ gồm số đếm và mã giả: [`dashboard/hoang-anh-data/pro_user_roster.csv`](dashboard/hoang-anh-data/pro_user_roster.csv). Cột Sổ là tổng số dòng có chữ và lượt nhận xét, không phải số ý duy nhất. Bốn người là người học thật theo bộ lọc N1; lớp của cả bốn được kiểm lại trực tiếp từ `01_learners.csv`.

## Chân dung Pro User #1 · HV34D7BF

Người này thuộc `AI20K Level 3-4` và allowlist N1. Có hoạt động 17 ngày trong 5 tuần (05–30/11), cả ban ngày và tối. File 04 có 404 sự kiện trên 17 ngày: 157 lần mở, 234 lần ghi đoạn, 8 lần tua, 5 lần kết thúc; 35 cặp video được mở, 6 cặp đạt N3. Trong 234 lần ghi đoạn có 173 lần `hidden`: phát video không chứng minh chú ý. File 07 không có ý; file 08 có 21 lần mở Sổ, 6 lần đóng và 6 lần mở/đóng bảng thẻ, không có nhận xét hay ôn tập. Chưa thấy người này tự viết lại ý trong Sổ.

Đã đọc toàn bộ 22 tin file 05: `coc_loc` 5, `dap_ngan` 3, `bam_nut` 4, `tu_hoi` 9, `hoi_sau` 1, `neu_y_rieng` 0; [nhãn từng tin](pro1-labels.csv). T00650 và T00655 giống nguyên câu hỏi bài tập, chưa có nguồn slide để xác nhận sao chép nên tạm gắn `tu_hoi`; T00652 chép câu hỏi kèm một đáp án, tạm `dap_ngan`. Cần đối chiếu slide trước khi chốt các trường hợp này. Người học hỏi khái niệm và chỗ chưa hiểu (T00649 ở ngày học 2, khoảng 215 giây; T01188 tiếp tục hỏi sau một lời bạn học AI); cũng có tin hỏi về câu bài tập. Có dấu hiệu muốn hiểu, nhưng không đủ chứng cứ kết luận mục đích chung hay mức hiểu sau khi nhận phản hồi. Không thấy ý riêng có lý do trong tin; số lần mở video không đồng nghĩa học sâu.

### Năm câu trả lời AI · Pro #1

| Mã tin | Nhận xét | Kết quả |
|---|---|---|
| T00649 | Giải thích các bước và điều kiện đi tiếp; có liên hệ với câu hỏi nhưng không chứng minh mọi chi tiết đúng với bài khi chưa đối chiếu nội dung giảng. | Một phần |
| T00651 | Phân biệt ứng dụng và lõi model; giải thích chỗ cần xem lại, nhưng không có đề và đáp án đầy đủ để kiểm toàn bộ. | Một phần |
| T00652 | AI nói lựa chọn A sai nhưng ngay sau đó giải thích nội dung phù hợp với chính A được người học đưa ra. | Không đạt: mâu thuẫn nội bộ |
| T01188 | Đưa các cách giảm rủi ro và lưu ý không thể loại bỏ hết sai sót; trả lời phù hợp câu hỏi. | Đạt |
| T01679 | Nêu cơ chế lỗi lan truyền nhưng khẳng định thuật ngữ không chuẩn mà không đưa chứng cứ; chưa đủ nguồn để xác nhận tính chính xác của khẳng định. | Một phần |

## Chân dung Pro User #2 · HV365409

Người này thuộc `AI20K Level 3-4` và allowlist N1. Có hoạt động 17 ngày trong 3 tuần, từ 09–29/11; file 04 có 577 sự kiện trong 16 ngày: 93 lần mở, 386 lần ghi đoạn, 18 lần tua, 80 lần kết thúc. Trong 82 cặp mở, 79 đạt N3; 133/386 lần ghi đoạn có `hidden`, nên không thể suy ra mức chú ý. Không có dòng file 07 hay sự kiện file 08.

Đã đọc toàn bộ 16 tin file 05: `bam_nut` 1, `tu_hoi` 9, `hoi_sau` 6, các nhãn còn lại 0; [nhãn từng tin](pro2-labels.csv). Người học hỏi khái niệm, xin ví dụ và liên tiếp hỏi sâu về kappa (T01312–T01315, khoảng giây 204 ngày học 6) và phép tính chi phí (T01880–T01883, khoảng giây 247 ngày học 13). Đây là dấu hiệu tìm hiểu, song không chứng minh đã hiểu sau đó; không thấy lập luận riêng trong các tin. Các yêu cầu liên tiếp T01880–T01883 hỏi cùng phép tính, câu sau chỉ rõ bước còn vướng.

### Năm câu trả lời AI · Pro #2

| Mã tin | Nhận xét | Kết quả |
|---|---|---|
| T01312 | Giải thích trực giác kappa nhưng người học còn hỏi cách tính; không đưa công thức ở lượt này. | Một phần |
| T01313 | Đưa công thức kappa; lấy tổng bình phương tỷ lệ làm đồng thuận kỳ vọng chỉ đúng khi phân bố nhãn của hai người giống nhau, không nêu điều kiện đó. | Một phần |
| T01315 | Ví dụ ghi hai người cùng gán 27 lần một nhãn nhưng lại nói ba mẫu còn lại bất đồng; các tổng và số đồng thuận nêu ra không nhất quán, nên không kiểm chứng được kết quả 0,44. | Không đạt |
| T01883 | Thay số đúng thành 1,5 nhưng không giải thích vì sao có công thức, trong khi đó là điều người học hỏi. | Một phần |
| T02145 | Người học hỏi định nghĩa canary, AI chuyển sang bài tính và không định nghĩa khái niệm. | Không đạt |

## Chân dung Pro User #3 · HV9C72DE

| Học lúc nào, bao lâu một lần | Hỏi gì, ở đâu | Nhãn A của 18 tin (đã đọc toàn bộ file 05 trong cửa sổ) | Sâu thật hay chỉ nhắn nhiều | Dùng AI để hiểu hay lấy đáp án | Chấm 5 câu trả lời AI |
|---|---|---|---|---|---|
| Có dấu vết 16 ngày trong 3 tuần, từ 13/11 đến 28/11; 15 lần `session_started`. Tin chat xuất hiện 6 ngày (15–26/11), quanh ngày học 1–4. | 5 tin trả lời Ducky/Naveen trong thảo luận bạn học; 13 tin ở khung Snoop dưới video. Có hỏi khái niệm, xin tổng hợp bài, nói chưa hiểu; cũng có 7 tin do nút hỏi lời giải sau khi sai. Dẫn chứng: T01408–T01412, T01776–T01778, T01829. | `bam_nut` 7 · `dap_ngan` 6 · `tu_hoi` 4 · `hoi_sau` 1 · `neu_y_rieng` 0 · `ngoai_bai` 0 · `coc_loc` 0. Mã theo nhãn: bam_nut T01493, T01496, T01497, T01821, T01822, T01908, T01909; dap_ngan T01408–T01412, T01494; tu_hoi T01495, T01776, T01777, T01829; hoi_sau T01778. | **Hoạt động cao, chiều sâu còn hạn chế.** Trong 11 tin không do nút, chỉ một tin là hỏi tiếp vì chưa hiểu (T01778); không có tin tự nêu lý do, ví dụ hay phản biện. Năm câu trả lời bạn học AI đều ngắn, theo lượt hỏi đáp. | Có dấu hiệu dùng AI để hiểu khái niệm và làm rõ bài (T01776, T01778, T01829), nhưng phần lớn tương tác là trả lời ngắn hoặc bấm nút xem giải thích sau câu sai. Không đủ chứng cứ nói người học chỉ lấy đáp án; cũng chưa thấy tự diễn giải lại bằng lời mình. | Trong mẫu 5 câu: **3 đạt rõ**, **2 chỉ đạt một phần**. Chi tiết bên dưới. |

Mã tin và nhãn cho đủ 18 tin (không kèm chữ gốc): [`pro3-hand-labels.csv`](pro3-hand-labels.csv).

### Đọc log video và Sổ của Pro #3

- File 04 có 700 dấu vết: 88 lần mở video, 553 lần gửi đoạn đã phát, 30 lần tua, 29 sự kiện video kết thúc. Có 32 cặp người × video; 24 cặp đạt ≥90% theo N3 (75%). Dấu vết phủ 11 ngày học, nhiều nhất ngày 3 (164), ngày 4 (145), ngày 2 (120), ngày 1 (118).
- Trong 553 lần gửi đoạn đã phát, 373 có `ly_do_ghi=hidden` (đổi tab/thu nhỏ), 147 là `pause`, 29 là `ended`, 4 là `unmount`. Đây không chứng minh người học không nghe, nhưng nhắc rằng tỷ lệ xem hết đo phát lại trong player, không đo sự chú ý hay hiểu bài.
- File 07 không có ý viết. File 08 có 2 lần mở Sổ ngày 22/11, không có sự kiện nhận xét, ôn tập hay nghe lại. Vì vậy chưa có dấu vết người học tự diễn đạt trong Sổ.
- Kết luận chéo: Pro #3 được chọn nhờ học đều và có hoạt động tự viết AI, nhưng log không cho thấy mức kiến tạo cao. Đây là ví dụ vì sao số lượt hoạt động cần được đọc cùng nhãn A và dấu vết sản phẩm.

### Chấm 5 câu trả lời AI

| Mã tin | Đánh giá câu trả lời | Kết quả |
|---|---|---|
| T01409 | Trả lời đúng ý về hệ tạo ảnh không nhất thiết là LLM; phân biệt AI tạo sinh với LLM rõ ràng. | Đạt |
| T01412 | Xác nhận temperature không đổi thứ tự ứng viên rồi giải thích tác động co/giãn phân bố. | Đạt |
| T01494 | Người học gửi đáp án “700”, nhưng AI lặp phần giải thích lượt 2–3 và hỏi lại lượt 4, không phản hồi trực tiếp đáp án vừa gửi. | Một phần; chưa bắt đúng lượt hội thoại |
| T01778 | Có tóm tắt cấu trúc Quick Problem Card, nhưng tự giới hạn ở phần hiện tại và hoãn tóm tắt phần còn lại. | Một phần; chưa đáp ứng trọn yêu cầu tổng hợp bài |
| T01909 | Giải thích phép so sánh tổng chi phí chatbot/agent bằng số cụ thể; mạch lạc và gắn với lỗi chọn đáp án. | Đạt |

## Chân dung Pro User #4 · HVFE6ABE

| Học lúc nào, bao lâu một lần | Hỏi gì, ở đâu | Nhãn A của 51 tin (đã đọc toàn bộ file 05 trong cửa sổ) | Sâu thật hay chỉ nhắn nhiều | Dùng AI để hiểu hay lấy đáp án | Chấm 5 câu trả lời AI |
|---|---|---|---|---|---|
| Có dấu vết 15 ngày, từ 09/11 đến 25/11; 18 lần `session_started`. Học nhiều nhất buổi sáng (6–12 giờ) và buổi tối (18–24 giờ). Đi hết ngày học 1–12, rồi **quay lại ôn ngày 1–2** vào 16/11, 23–25/11. | 47 tin ở khung Snoop dưới video, 4 tin trả lời bạn học AI (Ducky, Cụt, Naveen). Hỏi khái niệm (RAG, top-p, RLHF), hỏi "vì sao" và xin ví dụ áp vào tình huống của mình. 11 tin là nút "Vì sao mình chọn sai câu này?" sau câu kiểm tra, 17 tin là nút bôi đen slide "giải thích giúp mình đoạn này". Dẫn chứng: T00830–T00834, T01431–T01433, T01490–T01491. | `bam_nut` 30 · `tu_hoi` 10 · `hoi_sau` 7 · `neu_y_rieng` 3 · `dap_ngan` 1 · `coc_loc` 0 · `ngoai_bai` 0. Mã theo nhãn: [`pro4-labels.csv`](pro4-labels.csv). Trong 30 `bam_nut`: 28 tin khớp hai mẫu nút, T01425 chép nguyên câu gợi ý slide (luật 10), T01877 nghi là mẫu câu do Sổ hiểu bài sinh ra (xem dưới). | **Nhắn nhiều qua nút, nhưng khi tự gõ thì sâu.** 21 tin không gắn `bam_nut` có 7 `hoi_sau` (hỏi tiếp "vậy…", xin phân tích kỹ hơn, T00831, T01433) và 3 `neu_y_rieng` có lý do hoặc ví dụ thật (T00972: lấy việc nhờ agent đẩy file lên GitHub làm ví dụ). Tự đặt phép so sánh để kiểm cách hiểu: tin nhắn người–người (T01491), thẻ sinh viên (T01681). | **Dùng AI để hiểu.** Sau câu sai thường bấm nút xem giải thích, nhưng có lúc hỏi tiếp khái niệm (T01707). Trong Sổ, tự viết lại 19 ý bằng lời mình và viết lại sau nhận xét; nhiều ý còn hiểu nhầm (xem dưới), tức là Sổ làm lộ ra chỗ chưa hiểu. | Trong mẫu 5 câu: **1 đạt**, **1 một phần**, **3 không đạt**. Chi tiết bên dưới. |

*Nhãn A của 51 tin do Claude gắn theo bộ nhãn A, Hồng Hạnh đọc lại; 5 tin lưỡng lự có ghi lý do khi gắn (T00834, T00903, T01491, T01681, T01877).*

### Đọc log video và Sổ của Pro #4

- File 04 có 651 dấu vết: 140 lần mở video, 346 lần gửi đoạn đã phát, 93 lần tua, 72 sự kiện video kết thúc. Có 57 cặp người × video; **53 cặp đạt ≥90%** theo N3 (93%). Đây là tỷ lệ trên cặp của một người, còn mức chung 41,2% trên các cặp có độ dài; khác phạm vi nên chỉ so sánh mô tả. Luôn xem tốc độ 1×, không lần tua nào nhảy qua câu hỏi. 140 lần gửi đoạn có `ly_do_ghi=hidden` (đổi tab hoặc thu nhỏ), nên tỷ lệ xem hết vẫn chỉ đo phát lại trong player.
- File 07 có **19 ý trong Sổ** (17 ý chế độ viết, 2 ý ôn tập), tất cả viết trong hai buổi: tối 24/11 (8 ý ngày học 1) và sáng 25/11 (11 ý ngày học 2). Đây là lúc ôn lại bài cũ. 9/19 ý có nhận xét ≥ 2 lần; file chỉ giữ bản cuối nên không xác nhận được nội dung đã thay đổi sau nhận xét.
- Snoop chỉ ra nhiều chỗ hiểu nhầm mà chat không lộ ra: knowledge cutoff bị hiểu thành giới hạn token đầu ra (ý `d01-p3-knowledge-cutoff`), cho rằng model tự có memory (ý `d01-p5-khong-luu-trang-thai`), nhầm hai ô "đúng là không cần" với "báo đúng" (ý `d02-p5-bon-ket-qua`). Đây là ví dụ Sổ đo được mức hiểu, không chỉ mức hoạt động.
- File 08: 17 lần mở Sổ, 29 lần nhận xét, 10 lần nghe lại đoạn giảng của một ý; 52/56 sự kiện rơi vào 24–25/11.
- **Phát hiện tracking:** T01877 gửi lúc 22:40 ngày 24/11, đúng một phút sau khi viết ý `d01-p1-ai-ml-llm`, với câu mở đầu "Mình chưa rõ ý…" kèm tên ý rồi bỏ dở. Cả file 05 có 6 tin cùng mẫu này của 5 người. Nhiều khả năng đây là **nút thứ ba, đi từ Sổ hiểu bài sang Snoop**, mà mô tả data chưa ghi. Snoop lại trả lời như đang chấm câu kiểm tra, không giải thích ý người học hỏi.

### Chấm 5 câu trả lời AI

| Mã tin | Đánh giá câu trả lời | Kết quả |
|---|---|---|
| T00830 | Trả lời đúng câu "vì sao bài toán được giao chỉ là triệu chứng", có ví dụ và nối với nội dung bài. | Đạt |
| T00833 | Từ chối vì cho rằng bài "chỉ giới thiệu lớp học", trong khi cùng video đó AI vừa định nghĩa hai khái niệm ở T00832. | Không đạt; từ chối nhầm, nhầm ngữ cảnh bài |
| T00834 | Người học hỏi lại cách khác, AI từ chối lần hai với cùng lý do sai. | Không đạt; từ chối nhầm lần hai |
| T00972 | Người học nêu ý có ví dụ thật; bạn học AI khen một câu rồi chèn lời chào lạc đề, không phản hồi ý. | Không đạt; lạc đề |
| T01707 | Hỏi confusion matrix tính thế nào; AI lặp lời giải câu kiểm tra (precision/recall), không giải thích ma trận. | Một phần; chưa trả lời đúng điều được hỏi |

## So với số đông

Về số lượng, tỷ lệ người có ít nhất một video xem hết ở Pro cao hơn Học đều (88,9% so với 51,6%); Pro cũng có nhiều tin tự viết hơn (497/45 người so với 393/221 người). Tuy nhiên, Pro #3 cho thấy tin tự viết không đồng nghĩa với tương tác sâu: trong 18 tin, 7 là do nút và chỉ 1 được gắn `hoi_sau`. Dữ liệu Sổ nhỏ và chỉ mới có từ 17/11; không nên kết luận nhóm Pro nói chung học sâu hơn chỉ từ tỷ lệ dùng tính năng.

## Insight Pro User

1. **Hỏi tiếp là tín hiệu muốn làm rõ, nhưng câu trả lời chưa chắc giải quyết chỗ vướng.** Pro #2 liên tục hỏi về kappa và phép tính (T01313–T01315, T01880–T01883); Pro #3 nói chưa hiểu và xin làm rõ (T01778); Pro #4 cũng hỏi tiếp (T00831, T01433). T01315 có ví dụ thiếu nhất quán, còn T01883 lặp công thức thay vì giải thích nguồn gốc. Pattern xuất hiện ở ít nhất ba người, nhưng không chứng minh họ đã hiểu sau đó.

2. **Nhiều hoạt động không đồng nghĩa nội dung tự lập luận sâu.** Pro #1 có 1/22 tin `hoi_sau`, không có `neu_y_rieng` (T01188); Pro #3 có 1/18 tin `hoi_sau`, không có `neu_y_rieng` (T01778). Ngược lại Pro #4 có 7/51 `hoi_sau` và 3/51 `neu_y_rieng`, ví dụ T00972; Pro #2 có 6/16 `hoi_sau`, chưa có `neu_y_rieng` (T01314). Đây là so sánh bốn trường hợp, không phải tỷ lệ đại diện cho 45 pro user. Hai tin #1 đang phân loại tạm vì thiếu nguồn slide.

**So với số đông:** 40/45 Pro có ít nhất một video đạt N3 so với 114/221 Học đều và 42/323 Ghé qua; đó là tỷ lệ *người có ít nhất một video*, không phải tỷ lệ video xem hết. Tin tự viết là chỉ tiêu đã dùng để chọn Pro, nên chênh lệch về tin mang tính mô tả, không chứng minh Pro hiểu sâu hơn. Các nhóm khác chưa được đọc định tính theo cùng phương pháp, nên chưa thể khẳng định họ không hỏi tiếp.

**Đề xuất:** Khi người học hỏi lại cùng vấn đề, cho Snoop nhận diện phần cụ thể còn vướng và giải thích bằng một bước hoặc ví dụ khác; kiểm tra tính nhất quán của ví dụ trước khi gửi. Thử nghiệm với nhóm đối chứng và đo chất lượng phản hồi, không tối ưu số tin.

**Tracking còn thiếu:** Ghi sự kiện người học trả lời câu kiểm tra sau lời giải AI, gồm mã câu, lượt, đáp án/đúng sai và thời điểm; liên kết với lượt trợ giảng trước đó. Cần đánh giá thêm bằng câu hỏi giải thích hoặc kiểm tra sau một khoảng thời gian vì đáp án đúng một lần chưa chứng minh hiểu bền vững.

## Trả lời sếp (Bước 3)

**Câu hỏi:** Sản phẩm có đang giúp người học hiểu bài trước buổi lớp không, và tính năng AI có đáng đầu tư tiếp không?

**Kết luận: Chưa đủ chứng cứ.** Chỉ 1/3 người học từng xem hết một video; người tự hỏi AI quay lại nhiều hơn nhưng đó mới là tương quan; và log không ghi người học trả lời đúng hay sai, nên chưa đo được "hiểu bài".

| Con số chứng minh | Định nghĩa | Mẫu số |
|---|---|---|
| **196/589 = 33,3%** người học từng xem hết ≥ 1 video. Hơn một nửa (323/589 = 54,8%) chỉ ghé qua, và trong nhóm này chỉ 13% xem hết một video | Phần video thật sự đã phát ≥ 90% độ dài, đã gộp đoạn trùng (luật N3, không dùng `video_ended`) | 589 người học thật (N1) có hoạt động 06/10–30/11 (N2) |
| **55,4% so với 38,0%** quay lại tuần sau: 56/101 người có tự gõ hỏi AI ở tuần bắt đầu, so với 161/424 người không tự gõ | Có core action (mở video, tin tự gõ, thao tác Sổ) ở tuần ngay sau tuần bắt đầu; tin tự gõ đã bỏ câu do nút tự điền | 525 người có tuần bắt đầu ≤ 16–22/11 (đủ một tuần theo dõi). Ở nhóm bắt đầu 02–08/11 không thấy khác biệt (8/12 so với 37/56), nên đây là tương quan, chưa phải nhân quả |
| **5/20** câu trả lời AI được chấm đạt, 9 một phần và 6 không đạt. Ví dụ: AI mâu thuẫn với lựa chọn người học nêu (T00652), ví dụ kappa thiếu nhất quán (T01315), từ chối nhầm (T00833) | Đạt = trả lời đúng điều được hỏi, rõ ràng, không từ chối nhầm; câu thiếu căn cứ kiểm hoặc đáp ứng chưa trọn được chấm một phần | 20 câu chọn để đọc sâu, 5 câu cho mỗi trong 4 Pro user; không phải mẫu ngẫu nhiên, không dùng ước lượng chất lượng chung |

**Một đề xuất cho đội sản phẩm:** Chưa mở rộng AI ngay. Trước hết sửa lỗi Snoop nhầm ngữ cảnh bài (từ chối câu hỏi có trong bài đang học), rồi chạy thử: nhắc hỏi AI ở cuối video cho một nửa người học mới, nửa còn lại giữ nguyên, và so tỷ lệ quay lại tuần sau. Nếu nhóm được nhắc quay lại nhiều hơn thì mới đủ căn cứ đầu tư tiếp.

**Một điều tracking còn thiếu:** Kết quả câu hỏi kiểm tra trong video. App có hiện câu hỏi và biết người học chọn đúng hay sai, nhưng log không ghi sự kiện câu hỏi hiện ra và câu trả lời (chỉ thấy gián tiếp qua nút "Vì sao mình chọn sai câu này?"). Ghi mã câu, lượt, thời điểm và đáp án/đúng sai, liên kết với tương tác AI trước đó để so sánh; một câu đúng vẫn chưa chứng minh hiểu sâu hoặc quan hệ nhân quả.
