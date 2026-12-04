"""Build text-free aggregate tables for Dashboard A–B.

Run from the repository root: python work/dashboard/hoang-anh-data/build_aggregates.py
The script reads the N1 learner allowlist and source logs, and writes only grouped totals.
"""
import csv
import math
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DATA = ROOT / "data"
OUT = Path(__file__).resolve().parent
START = "2026-10-06"
END = "2026-11-30"
LAUNCH = "2026-11-17"


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def write_csv(name, fields, rows):
    with (OUT / name).open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)


def pct(n, d):
    return round(100 * n / d, 1) if d else ""


valid = {r["ma_hv"] for r in read_csv(ROOT / "work" / "clean" / "valid_learners.csv")}

# Summary rows reflect the approved metric definitions and counts in
# work/2-metrics-dashboard.md. The dashboard builder can select up to six cards.
kpis = [
    {"metric": "North Star · Người học hiểu bài mỗi tuần", "ky": "2026-11-09–2026-11-15", "tu_so": 55, "mau_so": "", "gia_tri": 55, "don_vi": "người", "dinh_nghia_ngan": "Trong tuần có ≥1 video xem hết và ≥1 hành động tự tạo ý (tin tự viết hoặc ý trong Sổ).", "nguon": "04 + 03 + 05 + 07", "ghi_chu": ""},
    {"metric": "North Star · Người học hiểu bài mỗi tuần", "ky": "2026-11-16–2026-11-22", "tu_so": 45, "mau_so": "", "gia_tri": 45, "don_vi": "người", "dinh_nghia_ngan": "Trong tuần có ≥1 video xem hết và ≥1 hành động tự tạo ý (tin tự viết hoặc ý trong Sổ).", "nguon": "04 + 03 + 05 + 07", "ghi_chu": ""},
    {"metric": "North Star · Người học hiểu bài mỗi tuần", "ky": "2026-11-23–2026-11-29", "tu_so": 26, "mau_so": "", "gia_tri": 26, "don_vi": "người", "dinh_nghia_ngan": "Trong tuần có ≥1 video xem hết và ≥1 hành động tự tạo ý (tin tự viết hoặc ý trong Sổ).", "nguon": "04 + 03 + 05 + 07", "ghi_chu": ""},
    {"metric": "Activation 7 ngày", "ky": "06/10–30/11; đủ 7 ngày quan sát đến 23/11", "tu_so": 154, "mau_so": 534, "gia_tri": 28.8, "don_vi": "%", "dinh_nghia_ngan": "Người hoạt động có video đầu tiên xem hết trong 7 ngày từ dấu vết đầu tiên / người hoạt động đủ 7 ngày quan sát.", "nguon": "02 + 04 + 05 + 07 + 08 + 03", "ghi_chu": ""},
    {"metric": "Retention tuần kỳ 1 · core action", "ky": "06/10–29/11; W0 ≤ tuần 16/11", "tu_so": 217, "mau_so": 525, "gia_tri": 41.3, "don_vi": "%", "dinh_nghia_ngan": "Có core action ở tuần sau / người có core action đầu tiên ở tuần bắt đầu và đủ tuần theo dõi.", "nguon": "04 + 05 + 08", "ghi_chu": "Core action: mở video, gửi tin tự viết hoặc thao tác Sổ; không tính đăng nhập."},
    {"metric": "Video · Tỷ lệ cặp người × video xem hết", "ky": "06/10–30/11", "tu_so": 2032, "mau_so": 4931, "gia_tri": 41.2, "don_vi": "%", "dinh_nghia_ngan": "Cặp người × video có hợp đoạn phát ≥90% độ dài / cặp có mở và video có độ dài.", "nguon": "04 + 03", "ghi_chu": "Khử trùng đoạn tua lại; không dùng video_ended."},
    {"metric": "Trợ giảng AI · Có ít nhất một tin tự viết", "ky": "06/10–30/11", "tu_so": 175, "mau_so": 589, "gia_tri": 29.7, "don_vi": "%", "dinh_nghia_ngan": "Người hoạt động có ≥1 tin người học tự gõ / người hoạt động.", "nguon": "05 + 02/04/07/08", "ghi_chu": "Loại 2 mẫu câu do nút tự điền; chưa lọc nhãn coc_loc/ngoai_bai."},
    {"metric": "Trợ giảng AI · Có tin gửi (kể cả bấm nút)", "ky": "06/10–30/11", "tu_so": 205, "mau_so": 589, "gia_tri": 34.8, "don_vi": "%", "dinh_nghia_ngan": "Người hoạt động có ≥1 tin trong file 05 / người hoạt động.", "nguon": "05 + 02/04/07/08", "ghi_chu": "30 người chỉ có tin bấm nút, chưa từng tự gõ."},
    {"metric": "Sổ hiểu bài · Tỷ lệ viết ý", "ky": "17/11–30/11", "tu_so": 25, "mau_so": 314, "gia_tri": 8.0, "don_vi": "%", "dinh_nghia_ngan": "Người hoạt động từ ngày ra mắt có viết ≥1 ý / người hoạt động từ ngày ra mắt.", "nguon": "07 + 08 + 02/04/05", "ghi_chu": "Viết gồm ý có chữ trong 07 hoặc sự kiện reviewed trong 08."},
    {"metric": "Guardrail · Hỏi lại cùng câu ≥2 lần", "ky": "06/10–30/11; tin đang làm bài", "tu_so": 26, "mau_so": 219, "gia_tri": 11.9, "don_vi": "%", "dinh_nghia_ngan": "Tin đang làm bài có lan_hoi_thu_ve_cung_cau ≥2 / tin đang làm bài có dữ liệu trường này.", "nguon": "05", "ghi_chu": "Trong tài liệu metric làm tròn 12%."},
    {"metric": "Guardrail · P90 độ trễ AI", "ky": "06/10–30/11", "tu_so": "", "mau_so": "", "gia_tri": 4.7, "don_vi": "giây", "dinh_nghia_ngan": "Phân vị 90 của do_tre_ms.", "nguon": "05", "ghi_chu": "Theo giá trị đã tính trong work/2-metrics-dashboard.md."},
]
write_csv("kpi_summary.csv", ["metric", "ky", "tu_so", "mau_so", "gia_tri", "don_vi", "dinh_nghia_ngan", "nguon", "ghi_chu"], kpis)

# Video audience retention by percentage of video reached. Start with pair-level
# coverage, but export only totals—no learner or video identifiers.
coverage = read_csv(ROOT / "work" / "clean" / "n3_pair_coverage.csv")
denom = len(coverage)
video_curve = []
for threshold in range(0, 101, 10):
    n = sum(float(r["phu_hop_doan"]) * 100 >= threshold for r in coverage)
    video_curve.append({"nguong_tien_do_pct": threshold, "cap_nguoi_video_dat_nguong": n,
                        "tong_cap_co_the_do": denom, "ty_le_con_lai_pct": pct(n, denom)})
write_csv("video_dropoff.csv", ["nguong_tien_do_pct", "cap_nguoi_video_dat_nguong", "tong_cap_co_the_do", "ty_le_con_lai_pct"], video_curve)

# AI question positions: aggregate 30-second bins by lesson day and whether the
# message matches one of the two known app-generated templates. No text is exported.
chats = read_csv(DATA / "05_tutor_chat.csv")
ai_bins = Counter()
for r in chats:
    day = r["thoi_diem_vn"][:10]
    if r["ma_hv"] not in valid or not (START <= day <= END):
        continue
    if r["kenh"] != "video_question" or not r["vi_tri_trong_video_giay"].strip():
        continue
    try:
        pos = max(0, float(r["vi_tri_trong_video_giay"]))
    except ValueError:
        continue
    start = int(pos // 30) * 30
    msg = r["cau_hoc_vien_viet"].strip().lower()
    origin = "bam_nut" if msg.startswith("giải thích giúp mình đoạn này trong bài giảng") or msg.startswith("vì sao mình chọn sai câu này") else "tin_khac"
    ai_bins[(int(r["ngay_hoc"] or 0), start, origin)] += 1
ai_rows = [{"ngay_hoc": day, "vi_tri_tu_giay": pos, "vi_tri_den_giay": pos + 29,
            "nguon_tin": origin, "so_tin": count}
           for (day, pos, origin), count in sorted(ai_bins.items())]
write_csv("ai_question_positions.csv", ["ngay_hoc", "vi_tri_tu_giay", "vi_tri_den_giay", "nguon_tin", "so_tin"], ai_rows)

# Notebook activity by calendar day after launch. Only date-level counts are exported.
entries = read_csv(DATA / "07_notebook_entries.csv")
events = read_csv(DATA / "08_notebook_events.csv")
daily = defaultdict(lambda: {"writers": set(), "entries": 0, "opens": 0, "reviews": 0,
                             "rewinds": 0, "study_actions": 0, "active": set()})
for r in entries:
    date = r["tao_luc_vn"][:10]
    if r["ma_hv"] not in valid or not (LAUNCH <= date <= END) or not r["hoc_vien_viet"].strip():
        continue
    daily[date]["writers"].add(r["ma_hv"])
    daily[date]["active"].add(r["ma_hv"])
    daily[date]["entries"] += 1
for r in events:
    date = r["thoi_diem_vn"][:10]
    if r["ma_hv"] not in valid or not (LAUNCH <= date <= END):
        continue
    daily[date]["active"].add(r["ma_hv"])
    if r["su_kien"] == "so_hieu_bai_opened":
        daily[date]["opens"] += 1
    elif r["su_kien"] == "so_hieu_bai_reviewed":
        daily[date]["reviews"] += 1
    elif r["su_kien"] == "so_hieu_bai_nghe_lai":
        daily[date]["rewinds"] += 1
    else:
        daily[date]["study_actions"] += 1
notebook_rows = []
from datetime import date, timedelta
current = date.fromisoformat(LAUNCH)
last = date.fromisoformat(END)
while current <= last:
    day = current.isoformat()
    d = daily[day]
    notebook_rows.append({"ngay": day, "nguoi_co_hoat_dong_so": len(d["active"]),
                          "nguoi_viet_y_so": len(d["writers"]), "y_moi_co_chu_so": d["entries"],
                          "luot_mo_so": d["opens"], "luot_nhan_xet_so": d["reviews"],
                          "luot_nghe_lai": d["rewinds"], "luot_thao_tac_khac": d["study_actions"]})
    current += timedelta(days=1)
write_csv("notebook_daily.csv", ["ngay", "nguoi_co_hoat_dong_so", "nguoi_viet_y_so", "y_moi_co_chu_so", "luot_mo_so", "luot_nhan_xet_so", "luot_nghe_lai", "luot_thao_tac_khac"], notebook_rows)

print(f"Wrote {len(kpis)} KPI rows, {len(video_curve)} video curve points, {len(ai_rows)} AI position bins, and {len(notebook_rows)} notebook dates to {OUT}")
