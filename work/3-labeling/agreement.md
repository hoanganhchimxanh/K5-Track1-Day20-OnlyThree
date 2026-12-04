# Độ khớp (Chặng 3)

| So sánh | Số khớp | Tỷ lệ |
|---|---:|---:|
| Người 1 với người 2 trước khi chốt | 20 / 30 | 66,7% |
| Model v1 với nhãn chốt, 30 tin | 24 / 30 | 80,0% |
| Model v1, 15 tin giữ lại | 13 / 15 | 86,7% |
| Model v2, 15 tin giữ lại | 14 / 15 | 93,3% |

Model `gemini-3.5-flash-lite`, nhiệt độ 0. V1 gắn 30 tin không thấy nhãn chốt. Chỉ xem lỗi 15 tin đầu để sửa v2. Trên 15 tin cuối v2 tăng một tin so với v1, với mẫu đánh giá nhỏ.

## Bảng nhầm lẫn v1

Hàng là nhãn chốt, cột là nhãn model.

| | coc_loc | ngoai_bai | bam_nut | dap_ngan | tu_hoi | hoi_sau | neu_y_rieng |
|---|---:|---:|---:|---:|---:|---:|---:|
| coc_loc | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| ngoai_bai | 0 | 4 | 0 | 0 | 0 | 0 | 0 |
| bam_nut | 0 | 0 | 3 | 0 | 2 | 0 | 0 |
| dap_ngan | 0 | 0 | 1 | 2 | 0 | 0 | 1 |
| tu_hoi | 0 | 0 | 1 | 0 | 9 | 0 | 0 |
| hoi_sau | 0 | 0 | 0 | 0 | 1 | 3 | 0 |
| neu_y_rieng | 0 | 0 | 0 | 0 | 0 | 0 | 2 |

## Ba tin model v1 gắn sai

| Mã tin | Nhãn chốt | Model gắn | Nguyên nhân có thể |
|---|---|---|---|
| T00399 | hoi_sau | tu_hoi | Model coi câu hỏi tiếp về quy trình là chuyển ý. Đầu vào không có câu trả lời AI cho lượt trước. |
| T00911 | dap_ngan | neu_y_rieng | Model coi nhận định ngắn là ý riêng dù không có lý do hoặc ví dụ. |
| T00974 | bam_nut | tu_hoi | Model chưa nhận diện câu do nút sinh ra. |

## Các tin đã phân xử

T00106, T00288, T00186, T00911, T00863, T01301, T01075, T01080, T00421, T02188. Hai người gắn khác nhau ở 10/30 tin.

## Phân bố nhãn trên mẫu 300 tin

Lấy 300 tin không hoàn lại từ 2.049 tin sau lọc N1 bằng `random.Random(43).sample`, theo thứ tự gốc file 05. Model `gemini-3.5-flash-lite` chạy prompt v2, nhiệt độ 0. Với hai lô cuối, API áp dụng thêm ràng buộc JSON cho danh sách nhãn sau khi một lô trả nhãn không hợp lệ. Đã kiểm 300 mã khác nhau, mỗi tin có một nhãn A và B hợp lệ.

| Nhãn A | Số tin | Tỷ lệ trên 300 tin |
|---|---:|---:|
| coc_loc | 22 | 7,3% |
| ngoai_bai | 42 | 14,0% |
| bam_nut | 68 | 22,7% |
| dap_ngan | 26 | 8,7% |
| tu_hoi | 88 | 29,3% |
| hoi_sau | 23 | 7,7% |
| neu_y_rieng | 31 | 10,3% |

| Nhãn B | Số tin | Tỷ lệ trên 300 tin |
|---|---:|---:|
| hieu_kien_thuc | 157 | 52,3% |
| ap_dung | 14 | 4,7% |
| thong_tin_khoa_hoc | 18 | 6,0% |
| tra_loi_thao_luan | 47 | 15,7% |
| tuong_tac_khac | 64 | 21,3% |
| chua_ro | 0 | 0,0% |

Với mẫu 300 tin, ngữ cảnh lượt trước được suy ra bằng tin gần nhất của cùng người và cùng tên video theo thời gian. Dữ liệu không đảm bảo đó là cùng hội thoại, nên các nhãn cần ngữ cảnh, đặc biệt `hoi_sau`, cần kiểm lại. Độ khớp trên 15 tin là ước lượng thô, không bảo đảm tỷ lệ đúng cho từng nhãn trong mẫu.
