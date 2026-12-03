# Bộ nhãn B · Người học cần gì khi nhắn AI

## Mẫu xây dựng

Lọc theo danh sách `work/clean/valid_learners.csv`, loại các nhóm `dev`, `labcoach-k3` và nhóm không ghi lớp như quyết định N1 của nhóm. Còn 2.049 tin trong file 05. Đọc 50 tin lấy bằng Python `random.Random(42).sample(rows, 50)`, trong đó `rows` giữ thứ tự gốc của CSV. Mẫu có thể tái lập với Python và cùng phiên bản dữ liệu.

| Nhãn | Định nghĩa | Ví dụ 1 | Ví dụ 2 | Dễ nhầm và cách phân xử |
|---|---|---|---|---|
| hieu_kien_thuc | Muốn biết, hiểu hoặc làm rõ khái niệm, nội dung bài, kết quả nghiên cứu hoặc mối quan hệ giữa các ý. | T01063 | T01075 | Dễ nhầm `ap_dung`; chọn nhãn này khi trọng tâm là giải thích nội dung, chọn `ap_dung` khi cần cách thực hiện hoặc quyết định trong tình huống cụ thể. |
| ap_dung | Muốn được hướng dẫn cách thực hiện, lựa chọn giải pháp hoặc vận dụng kiến thức vào một tình huống. | T01094 | T00797 | Dễ nhầm `hieu_kien_thuc`; xét mục đích chính của câu hỏi và ưu tiên cách thực hiện khi tin yêu cầu cả hai. |
| thong_tin_khoa_hoc | Muốn biết nội dung, lịch trình hoặc tài nguyên của lớp và khóa học. | T00403 | T02004 | Dễ nhầm `hieu_kien_thuc`; hỏi lớp dạy gì thuộc nhãn này, hỏi kiến thức được dạy có nghĩa gì thuộc `hieu_kien_thuc`. |
| tra_loi_thao_luan | Đưa ra câu trả lời, nhận định hoặc kiểm tra cách hiểu của chính mình trong tương tác học tập. | T00165 | T00948 | Dễ nhầm `hieu_kien_thuc`; nếu mục đích chính là xác nhận nhận định mình đã đưa ra, chọn nhãn này. |
| tuong_tac_khac | Muốn chào hỏi, trò chuyện, điều chỉnh cách tương tác với AI hoặc yêu cầu việc không phục vụ học tập. | T00145 | T00443 | Dễ nhầm `thong_tin_khoa_hoc`; câu hỏi có mục đích tìm hiểu lớp học thuộc nhãn về khóa học, còn yêu cầu AI thay đổi cách nói thuộc nhãn này. |
| chua_ro | Không xác định được nhu cầu từ tin và ngữ cảnh sẵn có, gồm ký tự vô nghĩa hoặc cụm từ quá thiếu thông tin. | T00430 | T00732 | Dễ nhầm `hieu_kien_thuc`; chỉ chọn khi ngữ cảnh không đủ xác định người học muốn hỏi gì. |

Khi tin có nhiều mục đích, chọn nhu cầu chính thể hiện trong ngữ cảnh trực tiếp. Nếu không có ngữ cảnh, không tự suy diễn. Với `T01301`, lượt trước hỏi giải thích bài và Snoop yêu cầu chỉ rõ phần chưa hiểu, nên chọn `hieu_kien_thuc`. `tra_loi_thao_luan` gồm cả phản hồi không biết đáp án trong thảo luận học tập. `tuong_tac_khac` gồm nhu cầu giao tiếp xã hội, điều chỉnh trợ giảng và yêu cầu ngoài học tập.

## Kiểm tra trên 50 tin

AI đã gắn thử toàn bộ mẫu, đối chiếu ngữ cảnh sẵn có và phân bố như sau. Đây là kiểm tra trên mẫu dùng để xây bộ nhãn, cần đánh giá tiếp trên dữ liệu độc lập.

| Nhãn | Mã tin trong mẫu | Số tin |
|---|---|---:|
| hieu_kien_thuc | T00593, T01288, T01165, T01075, T01056, T01113, T00975, T01883, T01063, T01301, T00814, T01896, T01555, T01300, T01540, T01632, T01570, T01245, T00672, T01713, T01643, T00234, T01347, T01114 | 24 |
| ap_dung | T00797, T01042, T01094, T01362 | 4 |
| thong_tin_khoa_hoc | T00403, T02004, T00151 | 3 |
| tra_loi_thao_luan | T01893, T00165, T00426, T00948 | 4 |
| tuong_tac_khac | T00145, T00173, T00033, T00537, T01719, T00443, T00224, T02046, T00369, T00373, T00487 | 11 |
| chua_ro | T00732, T00538, T00430, T00331 | 4 |

`chua_ro` chiếm **4/50 = 8%** trên mẫu xây dựng. Các câu ngắn không có đủ ngữ cảnh vẫn có thể cần xem xét lại khi có thêm dữ liệu.
