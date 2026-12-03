# Chặng 1 · Hiểu sản phẩm

## Bản đồ dấu vết (Bước 1)

| Bước bạn làm | File và sự kiện | Cột quan trọng | Dấu vết này nói được gì, không nói được gì |
|---|---|---|---|
| 0. Đăng nhập, vào **Lớp học AI** | `02_app_sessions`: `logged_in`, `session_started`, `view_opened` (`man_hinh = classroom`) | `thoi_diem_vn`, `thiet_bi`, `man_hinh` | **Nói được:** có vào app, lúc nào, bằng máy gì (1.743/1.939 phiên là `computer`). **Không nói được:** phiên kết thúc lúc nào: chỉ có 75 dòng `logged_out` trên 1.850 `logged_in`. Để tab mở cả tuần thì vẫn chỉ là 1 phiên. Vì vậy **đếm phiên không đo được mức quay lại** (→ ngã rẽ N5). File này chỉ ghi từ 25/09 |
| 1a. Mở video, xem ≥ 3 phút | `04_video_events`: `video_opened` → `video_segments_flushed` (mỗi khi dừng, chuyển tab, rời trang, hết video) | `video`, `mo_tu_giay`, `cac_doan_da_xem`, `ly_do_ghi`, `so_lan_chuyen_tab` | **Nói được:** đoạn nào đã **phát**. **Không nói được:** người học có **nhìn** không. Video vẫn phát khi người học chuyển tab, và 18.197/29.373 lần ghi có lý do `hidden`. Đoạn xem lại bị ghi nhiều lần: 954/5.063 cặp người × video có tổng độ dài đoạn > 100% độ dài video nếu cộng thẳng |
| 1b. Xem tới cuối video | `04_video_events`: `video_ended` | `video`, `thoi_diem_vn` | **Dấu vết có thể nói sai:** `video_ended` chỉ báo video **chạy tới giây cuối**, không báo người học đã xem hết. Tua tới gần cuối là có `video_ended` (142 lần tua vào 5% cuối video). **115 cặp người × video có `video_ended` nhưng phần đã phát chưa tới 90%** (data gốc, chưa lọc tài khoản), thấp nhất là 0,9% (→ ngã rẽ N3) |
| 2. Trả lời câu hỏi bật lên giữa video | `04_video_events`: chỉ có `video_seeked` với `tua_qua_cau_hoi = 1` khi **tua vượt** câu hỏi | `tua_qua_cau_hoi` | **Không có dấu vết** việc người học trả lời câu hỏi, đúng hay sai. Khi dùng thử ([ảnh](./img/tra-loi-cau-hoi-giua-video.png)), app **biết** mình chọn đáp án B và báo "Chính xác!", kèm giải thích từng phương án, nhưng log không có cột nào ghi lại việc này. Chỉ biết gián tiếp: bấm nút "Vì sao mình chọn sai câu này?" sinh một tin trong file 05 (105 tin), nghĩa là người học đã trả lời **sai**. Nếu người học hỏi chat ngay sau câu hỏi (khung chat hiện "Đang hỏi về câu hỏi nhanh: …"), thì cột `dang_lam_bai` mới có giá trị, nhưng chỉ ở 219/2.213 tin. **Đây là lỗ hổng lớn nhất: hành vi gần với "hiểu bài" nhất lại không được ghi** |
| 3. Hỏi trợ giảng Snoop | `05_tutor_chat`: 1 dòng = tin người học kèm câu AI trả lời, `kenh = video_question`, `kieu = question` | `ma_tin`, `ngay_hoc`, `video` (tên bản lời giảng, **không** trùng mã video file 04), `vi_tri_trong_video_giay`, `cau_hoc_vien_viet`, `do_tre_ms` | **Nói được:** hỏi gì, ở giây nào của bài, AI trả lời gì, trả lời mất bao lâu. **Không nói được:** câu trả lời có giúp người học hiểu không. Không có nút đánh giá câu trả lời, cũng không có sự kiện "đã đọc". Câu trả lời của Snoop kèm các nút mốc thời gian ("Phần 2 · 01:58"…) để quay lại đoạn giảng, nhưng **bấm vào các nút đó không để lại dấu vết**. Gõ `@Snoop` vẫn được ghi `kieu = question`, vì `mention` chỉ dùng khi gọi 4 bạn học AI. `do_tre_ms` chỉ có từ 23/09 |
| 4. Bạn học AI lên tiếng, mình trả lời | Lời AI hiện ra: `06_ai_classmate_messages` (mỗi lần hiện 1 dòng). Mình trả lời: `05_tutor_chat`, `kenh = video_discussion_reply`, `kieu = reply` | `agent`, `loi_ai_ma` ↔ `dang_tra_loi_loi_ai_ma` | **Dấu vết có thể nói sai:** file 06 là **AI tự nói**, không phải người học làm gì. Lời AI tự hiện lại khi xem lại đoạn video đó. Nếu tính file 06 là "hoạt động" thì người chỉ để video chạy cũng thành "người dùng AI". Chỉ 223 tin trả lời trên 16.577 lời AI đã hiện. File 06 cũng không chỉ có bạn học AI: **7.095/16.577 dòng (43%) là Trợ giảng Snoop** (`loi_ai_ma` trống). Khi dùng thử, mình thấy Snoop trả lời Naveen, tức là AI nói với AI, và Dino tự hiện ghi chú "chốt lại ý chính" ([ảnh](./img/dino.png)). Người học không làm gì mà vẫn sinh ra dòng trong file 06 |
| 5. Bôi đen câu gợi ý trên slide, bấm hỏi | `05_tutor_chat`: câu tự điền "giải thích giúp mình đoạn này trong bài giảng: …" | `cau_hoc_vien_viet` | **Dấu vết có thể nói sai:** câu này nằm chung cột với câu người học tự gõ, không có cờ đánh dấu. Có 539/2.213 tin (24%) là câu do nút sinh ra, gồm cả nút "Vì sao mình chọn sai câu này?". Không tách ra thì đếm thừa "người học chủ động hỏi" |
| 6a. Mở tab **Sổ hiểu bài** | `08_notebook_events`: `so_hieu_bai_opened` / `closed` | `module`, `so_y_cua_phan`, `so_y_da_viet`, `so_giay` | **Không nói được:** mở tab chưa phải là dùng. Có 499 lần mở nhưng chỉ 19 lần `closed`, nên thời gian mở sổ gần như không đo được. Chỉ ghi từ 17/11 |
| 6b. Viết lại ý chính, nhờ Snoop nhận xét | `07_notebook_entries` (bản **cuối cùng**) và `08`: `so_hieu_bai_reviewed` (mỗi lần nhờ nhận xét) | `hoc_vien_viet`, `snoop_nhan_xet`, `so_lan_nho_nhan_xet`, `lan_nho_nhan_xet` | **Gần "hiểu bài" nhất** vì người học tự diễn đạt lại ý. **Không nói được:** các bản nháp trước. File 07 chỉ giữ bản cuối, nên không đo được bản viết lại có tốt hơn sau nhận xét hay không. Cũng không có điểm đúng/sai có cấu trúc, mà chỉ có nhận xét dạng chữ. Khi dùng thử ([ảnh](./img/so-hieu-bai-2.png)), Snoop có gắn **huy hiệu mức độ "Cần củng cố"**, nhưng data **không có cột nào** ghi huy hiệu này. Nút "Nghe lại 00:22 · đoạn nên xem lại" thì có dấu vết (`so_hieu_bai_nghe_lai`, `so_giay`) |
| 7. Những gì app có mà data không có | Không file nào | — | Thấy khi dùng thử, nhưng bản xuất 30/11 không có: **🔥 chuỗi ngày học** (tăng 0 → 1 sau khi mình học, [ảnh](./img/so-hieu-bai-2.png)); nút **"Tóm tắt"** trên trình phát; nút mốc thời gian trong câu trả lời Snoop; **chuông thông báo**; trình phát hiển thị số slide (9/30, 10/30) nhưng log chỉ ghi giây, không ghi slide. Đây là phát hiện để đưa vào mục "sự kiện còn thiếu" ở Chặng 4 |

**Câu hỏi Snoop và câu trả lời** (ảnh chụp): ![Câu hỏi Snoop và câu trả lời](./img/hoi-tro-giang-snoop.png)

Ảnh thêm: [trả lời câu hỏi giữa video](./img/tra-loi-cau-hoi-giua-video.png) · [Dino ghi chú](./img/dino.png) · [Snoop trả lời đầy đủ, kèm mốc thời gian](./img/so-hieu-bai-1.png) · [Sổ hiểu bài: Snoop nhận xét](./img/so-hieu-bai-2.png)

Câu trả lời đó có giúp bạn hiểu không, vì sao:

> **Có giúp.** Snoop không trả lời lan man. Snoop nói lại đúng chỗ khó của mình (hai chỉ số kéo ngược nhau), rồi dùng đúng khung trong slide đang xem: thời gian chờ là **kết quả**, khám nhanh hay khám lâu chỉ là **đòn bẩy**. Cuối cùng Snoop chốt rõ: "nên ưu tiên đo thời gian chờ, rồi kiểm tra đòn bẩy nào thật sự làm nó giảm", kèm 3 mốc thời gian trong bài để nghe lại. Nhờ vậy mình hiểu ý "đòn bẩy tăng chưa chắc kết quả tăng" qua chính ví dụ của mình.
>
> **Nhìn bằng mắt PM:** log chỉ ghi câu hỏi và câu trả lời (file 05). Không có dấu vết nào cho biết mình đã hiểu: không có nút đánh giá câu trả lời, không ghi việc bấm mốc thời gian để nghe lại. Nếu mình không gõ thêm câu nào, hệ thống không phân biệt được "đã hiểu" với "bỏ đi". **AI trả lời xong chưa phải là xong việc.**

## Core Action Card (Bước 2)

**Core job của người học:**

| | Core action (ai · làm gì · với cái gì · thế nào là xong) | Core value event | Vì sao không phải chỉ là thao tác |
|---|---|---|---|
| Cả Preclass | | | |
| Xem video | | | |
| Trợ giảng AI | | | |
| Sổ hiểu bài | | | |

## Kết luận nhịp (Bước 3)

> Với người học Preclass, core action … thường xảy ra …, vì …. Vì vậy nhịp đo hợp là …, không phải ….

**Quan sát từ `02_app_sessions.csv`:**

> *Nháp số liệu để Hoàng Anh dùng khi viết kết luận nhịp. Đã bỏ nhóm `dev`, `labcoach-k3`, `(không ghi)`; phần lọc chính thức do Hoàng Anh chốt ở N1.*
>
> - **Hoạt động đi theo đợt mở bài, không rải đều.** Nhóm `AI20K Level 3-4` (tài khoản tạo hàng loạt 05/11) có 59 người hoạt động tuần 02–08/11, rồi tăng lên **388 người** tuần 09–15/11, rồi còn 194 và 236 người ở hai tuần sau. Lớp `3A`/`3B` chỉ hoạt động mạnh đúng tuần 12–18/10 (41 và 32 người), các tuần khác gần như bằng 0.
> - **Nội dung ngày học N được xem dồn vào 1–2 ngày lịch.** Trong tuần 09–17/11, gần như mỗi ngày lịch mở thêm một ngày học mới. Ví dụ: ngày học 3 có 73 người mở vào 10/11; ngày học 5 có 79 người vào 12/11; ngày học 8 có 88 người vào 16/11. Sau đó lượng xem nội dung này tụt nhanh. Riêng ngày học 1 vẫn có người mở đều suốt khoảng này, nên có lẽ người mới tiếp tục vào học từ đầu.
> - **Mỗi người chỉ có ít ngày hoạt động:** trung vị là 2 ngày, 39% người (266/674) chỉ hoạt động đúng 1 ngày. Trung vị số phiên `session_started` mỗi người cũng là 2.
> - **Giờ học:** đỉnh lúc 9h sáng, và một đỉnh nữa lúc 22h–0h đêm. Thứ Hai đông nhất (11.509 dấu vết video, so với 3.639 ngày Chủ nhật).
> - **Gợi ý kết luận:** core action là xem hết video bài mới, rồi tự hỏi hoặc tự viết lại ý. Việc này xảy ra theo đợt mở nội dung ngày học mới, không phải ngày nào cũng có. Nhịp đo hợp là **theo tuần** (đối chiếu thêm theo từng ngày học), không phải DAU.
