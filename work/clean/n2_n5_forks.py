"""Ngã rẽ N2–N5 · tính số theo hai (hoặc nhiều) phương án.

Chạy:  python work/clean/n2_n5_forks.py   (từ thư mục gốc repo)
Dùng danh sách đã lọc ở N1: work/clean/valid_learners.csv
Chỉ in số tổng hợp, không in chữ người học.
"""
import csv, os, statistics
from collections import defaultdict, Counter
from datetime import date, datetime, timedelta

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA = os.path.join(ROOT, "data")

def rd(name, folder=DATA):
    with open(os.path.join(folder, name), encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

VALID = {r["ma_hv"] for r in rd("valid_learners.csv", os.path.join(ROOT, "work", "clean"))}
L = [r for r in rd("01_learners.csv") if r["ma_hv"] in VALID]
S = [r for r in rd("02_app_sessions.csv") if r["ma_hv"] in VALID]
VID = {r["video"]: r for r in rd("03_videos.csv")}
V = [r for r in rd("04_video_events.csv") if r["ma_hv"] in VALID]
C = [r for r in rd("05_tutor_chat.csv") if r["ma_hv"] in VALID]
A = [r for r in rd("06_ai_classmate_messages.csv") if r["ma_hv"] in VALID]
NE = [r for r in rd("07_notebook_entries.csv") if r["ma_hv"] in VALID]
NV = [r for r in rd("08_notebook_events.csv") if r["ma_hv"] in VALID]
pct = lambda a, b: f"{a}/{b} = {a / b * 100:.1f}%" if b else f"{a}/0"
d = lambda s: s[:10]

WIN_START = "2026-10-06"   # ngày đầu file 04 có ghi; từ đây 02, 04, 05 đều có ghi
LAUNCH = "2026-11-17"      # ngày Sổ hiểu bài ra mắt, file 08 bắt đầu ghi
END = "2026-11-30"

# ======================= N2 · Ai là người hoạt động =======================
print("=" * 30, "N2", "=" * 30)
SRC = {"02": (S, "thoi_diem_vn"), "04": (V, "thoi_diem_vn"), "05": (C, "thoi_diem_vn"),
       "06": (A, "thoi_diem_vn"), "07": (NE, "tao_luc_vn"), "08": (NV, "thoi_diem_vn")}
for k, (rows, col) in SRC.items():
    ts = [r[col] for r in rows if r[col]]
    print(f"  file {k}: {min(ts)[:10]} .. {max(ts)[:10]}  ({len(ts)} dòng)")

def active_set(files, start=None, end=END):
    out = defaultdict(set)
    for f in files:
        rows, col = SRC[f]
        for r in rows:
            t = r[col]
            if t and (start is None or d(t) >= start) and d(t) <= end:
                out[r["ma_hv"]].add(d(t))
    return out

USER_FILES = ["02", "04", "05", "07", "08"]
chat_users = lambda start: {r["ma_hv"] for r in C if start is None or d(r["thoi_diem_vn"]) >= start}

opts = {
    "A · CHỌN: dấu vết tự làm (02/04/05/07/08), từ 06/10": (USER_FILES, WIN_START),
    "B · dấu vết tự làm, toàn bộ data (từ 16/09)": (USER_FILES, None),
    "C · tính cả file 06 (lời AI tự hiện), từ 06/10": (USER_FILES + ["06"], WIN_START),
    "D · chỉ file 02 (có phiên dùng app), từ 06/10": (["02"], WIN_START),
}
N2 = {}
for name, (files, start) in opts.items():
    act = active_set(files, start)
    cu = chat_users(start) & set(act)
    N2[name] = act
    print(f"  {name}: người hoạt động = {len(act)} | % dùng trợ giảng AI (có ≥1 tin file 05) = {pct(len(cu), len(act))} | % trên 2.036 tài khoản = {len(act)/len(VALID)*100:.1f}%")

actA = N2["A · CHỌN: dấu vết tự làm (02/04/05/07/08), từ 06/10"]
actB = N2["B · dấu vết tự làm, toàn bộ data (từ 16/09)"]
before = set(actB) - set(actA)
grp = {r["ma_hv"]: r["nhom_lop"] for r in L}
print(f"  Người chỉ hoạt động trước 06/10 (rơi ra khi cắt cửa sổ): {len(before)} {Counter(grp[h] for h in before)}")
only_chat_before = [h for h in before if all(SRC['05'][1] for _ in [0])]
chat_pre = {r["ma_hv"] for r in C if d(r["thoi_diem_vn"]) < WIN_START}
print(f"  Số người có tin chat trước 06/10: {len(chat_pre)} (lúc đó chưa có log video 04 để so)")
s02 = {r["ma_hv"] for r in S if d(r["thoi_diem_vn"]) >= WIN_START}
c05 = {r["ma_hv"] for r in C if d(r["thoi_diem_vn"]) >= WIN_START}
v04 = {r["ma_hv"] for r in V}
print(f"  Từ 06/10: có chat nhưng KHÔNG có phiên 02 = {len(c05 - s02)}; có video 04 nhưng không có phiên 02 = {len(v04 - s02)}")
a06 = {r["ma_hv"] for r in A if d(r["thoi_diem_vn"]) >= WIN_START}
print(f"  Có lời AI hiện ra (06) nhưng không gửi tin nào (05): {len(a06 - c05)}")

# ======================= N3 · Thế nào là xem hết =======================
print("\n" + "=" * 30, "N3", "=" * 30)
def parse(segs):
    out = []
    for p in segs.split(";"):
        p = p.strip()
        if "-" in p:
            a, b = p.split("-", 1)
            try:
                a, b = float(a), float(b)
                if b > a: out.append((a, b))
            except ValueError:
                pass
    return out

def union_len(iv):
    tot, cur = 0.0, None
    for a, b in sorted(iv):
        if cur is None or a > cur[1]:
            if cur: tot += cur[1] - cur[0]
            cur = [a, b]
        else:
            cur[1] = max(cur[1], b)
    if cur: tot += cur[1] - cur[0]
    return tot

pair_iv = defaultdict(list); pair_ended = set(); pair_open = Counter(); open_rows = []
for r in V:
    key = (r["ma_hv"], r["video"])
    if r["su_kien"] == "video_segments_flushed" and r["cac_doan_da_xem"]:
        pair_iv[key] += parse(r["cac_doan_da_xem"])
    elif r["su_kien"] == "video_ended":
        pair_ended.add(key)
    elif r["su_kien"] == "video_opened":
        pair_open[key] += 1
pairs = set(pair_iv) | pair_ended | set(pair_open)
def dur(v):
    x = VID.get(v, {}).get("do_dai_giay", "")
    return float(x) if x else None
measurable = [p for p in pairs if dur(p[1])]
print(f"  Cặp người × video: {len(pairs)}, đo được (video có độ dài): {len(measurable)}, bỏ vì video thiếu độ dài: {len(pairs) - len(measurable)}")
cov_u = {p: min(union_len([(max(0, a), min(b, dur(p[1]))) for a, b in pair_iv[p]]) / dur(p[1]), 1.0) for p in measurable}
cov_s = {p: sum(b - a for a, b in pair_iv[p]) / dur(p[1]) for p in measurable}
n = len(measurable)
print(f"  Cộng thẳng >100% độ dài: {sum(1 for p in measurable if cov_s[p] > 1)} cặp")
for th in (0.8, 0.9, 0.95):
    print(f"  Hợp đoạn (khử trùng) ≥{int(th*100)}%: {pct(sum(cov_u[p] >= th for p in measurable), n)}")
print(f"  Cộng thẳng (không khử trùng) ≥90%: {pct(sum(cov_s[p] >= 0.9 for p in measurable), n)}")
ended = [p for p in measurable if p in pair_ended]
print(f"  Có video_ended: {pct(len(ended), n)}")
print(f"  video_ended nhưng hợp đoạn <90%: {sum(cov_u[p] < 0.9 for p in ended)} | ≥90% nhưng không có video_ended: {sum(cov_u[p] >= 0.9 and p not in pair_ended for p in measurable)}")
print(f"  Cộng thẳng ≥90% nhưng hợp đoạn <90% (bị thổi phồng do xem lại): {sum(cov_s[p] >= 0.9 and cov_u[p] < 0.9 for p in measurable)}")
# Theo lượt mở
opens = sum(pair_open[p] for p in measurable)
comp_pairs_opens = sum(pair_open[p] for p in measurable if cov_u[p] >= 0.9)
print(f"  Theo lượt mở: tổng lượt mở = {opens}; nếu mẫu số là lượt mở và mỗi cặp xem hết tính 1 lần: {pct(sum(cov_u[p]>=0.9 for p in measurable), opens)}")
viewers = {p[0] for p in measurable}
comp_users = {p[0] for p in measurable if cov_u[p] >= 0.9}
end_users = {p[0] for p in ended}
print(f"  Người có ≥1 video xem hết (hợp đoạn ≥90%): {pct(len(comp_users), len(viewers))} người xem | trên người hoạt động A: {pct(len(comp_users), len(actA))}")
print(f"  Người có ≥1 video_ended: {pct(len(end_users), len(viewers))} người xem | trên người hoạt động A: {pct(len(end_users), len(actA))}")
# lưu cho kiểm tay
with open(os.path.join(ROOT, "work", "clean", "n3_pair_coverage.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f); w.writerow(["ma_hv", "video", "do_dai_giay", "so_lan_mo", "phu_hop_doan", "cong_thang", "co_video_ended", "xem_het_luat_chon"])
    for p in sorted(measurable):
        w.writerow([p[0], p[1], dur(p[1]), pair_open[p], f"{cov_u[p]:.3f}", f"{cov_s[p]:.3f}", int(p in pair_ended), int(cov_u[p] >= 0.9)])

# ======================= N4 · Ai dùng Sổ hiểu bài =======================
print("\n" + "=" * 30, "N4", "=" * 30)
opened = {r["ma_hv"] for r in NV if r["su_kien"] == "so_hieu_bai_opened"}
wrote = {r["ma_hv"] for r in NE if r["hoc_vien_viet"].strip()} | {r["ma_hv"] for r in NV if r["su_kien"] == "so_hieu_bai_reviewed"}
reviewed2 = {r["ma_hv"] for r in NE if r["so_lan_nho_nhan_xet"] and int(r["so_lan_nho_nhan_xet"]) >= 2}
review_on = {r["ma_hv"] for r in NE if r["tra_loi_khi_on_tap"].strip()}
any_nb = opened | wrote | {r["ma_hv"] for r in NV}
print(f"  Có bất kỳ dấu vết sổ: {len(any_nb)} | mở tab: {len(opened)} | viết ≥1 ý (07 có chữ hoặc 08 reviewed): {len(wrote)} | nhờ nhận xét ≥2 lần: {len(reviewed2)} | có trả lời ôn tập: {len(review_on)}")
print(f"  Viết nhưng không có sự kiện mở: {len(wrote - opened)}; mở nhưng không viết: {len(opened - wrote)}")
act_post = active_set(USER_FILES, LAUNCH)
act_post_excl = active_set(["02", "04", "05"], LAUNCH)
dens = {"Tổng tài khoản (2.036)": len(VALID), "Người hoạt động A (từ 06/10)": len(actA),
        "Người hoạt động từ 17/11 (02/04/05/07/08)": len(act_post)}
for num_name, num in [("mở tab", opened), ("viết ≥1 ý", wrote)]:
    for dn, dv in dens.items():
        nn = len(num & set(act_post)) if "17/11" in dn else len(num)
        print(f"  {num_name:10} / {dn}: {pct(nn, dv)}")
cohort = Counter(grp[h] for h in act_post)
print(f"  Người hoạt động từ 17/11 theo nhóm: {dict(cohort)}")
print(f"  Người dùng sổ (viết) theo nhóm: {dict(Counter(grp[h] for h in wrote))}")

# ======================= N5 · Thế nào là quay lại =======================
print("\n" + "=" * 30, "N5", "=" * 30)
sess = defaultdict(list)
for r in S:
    if r["su_kien"] == "session_started" and d(r["thoi_diem_vn"]) >= WIN_START:
        sess[r["ma_hv"]].append(r["thoi_diem_vn"])
days = actA
u = list(actA)
n_sess = {h: len(sess[h]) for h in u}
n_days = {h: len(days[h]) for h in u}
print(f"  Người hoạt động A: {len(u)}; có ≥1 session_started: {sum(1 for h in u if n_sess[h])}; KHÔNG có session_started nào: {sum(1 for h in u if not n_sess[h])}")
print(f"  'Quay lại' = ≥2 phiên: {pct(sum(n_sess[h] >= 2 for h in u), len(u))}")
print(f"  'Quay lại' = ≥2 ngày hoạt động: {pct(sum(n_days[h] >= 2 for h in u), len(u))}")
print(f"  Trung vị phiên/người = {statistics.median(n_sess.values())}; trung vị ngày/người = {statistics.median(n_days.values())}")
one_sess_multi = [h for h in u if n_sess[h] == 1 and n_days[h] >= 2]
zero_sess_multi = [h for h in u if n_sess[h] == 0 and n_days[h] >= 2]
many_sess_one_day = [h for h in u if n_sess[h] >= 2 and n_days[h] == 1]
print(f"  1 phiên nhưng ≥2 ngày hoạt động (để tab mở / phiên không đóng): {len(one_sess_multi)}")
print(f"  0 phiên nhưng ≥2 ngày hoạt động: {len(zero_sess_multi)}")
print(f"  ≥2 phiên nhưng chỉ 1 ngày (mở lại nhiều lần trong 1 ngày, đếm phiên thổi phồng): {len(many_sess_one_day)}")
# ví dụ: phiên dài nhất (số ngày có video 04 sau 1 session_started duy nhất)
ex = sorted(one_sess_multi, key=lambda h: -n_days[h])[:3]
print(f"  Ví dụ 1 phiên nhiều ngày: {[(h, n_days[h]) for h in ex]}")

# Retention theo tuần (nhịp chốt ở Chặng 1)
def wk(s):
    x = date.fromisoformat(s); return x - timedelta(days=x.weekday())
last_full_w0 = wk("2026-11-23") - timedelta(days=7)  # W0 <= 16/11 để W1 (<=29/11) trọn tuần trong data
first_w = {h: wk(min(days[h])) for h in u}
cohort_u = [h for h in u if first_w[h] <= last_full_w0]
ret_days = [h for h in cohort_u if any(wk(x) == first_w[h] + timedelta(days=7) for x in days[h])]
ret_sess = [h for h in cohort_u if any(wk(d(t)) == first_w[h] + timedelta(days=7) for t in sess[h])]
print(f"\n  Retention tuần 1 (W0 = tuần hoạt động đầu tiên, W0 ≤ tuần 16/11): mẫu số = {len(cohort_u)}")
print(f"    quay lại = có ≥1 NGÀY hoạt động (02/04/05/07/08) ở tuần W0+1: {pct(len(ret_days), len(cohort_u))}")
print(f"    quay lại = có ≥1 session_started ở tuần W0+1: {pct(len(ret_sess), len(cohort_u))}")
# riêng AI20K Level 3-4 tuần 09/11
c911 = [h for h in cohort_u if first_w[h] == date(2026, 11, 9)]
r911 = [h for h in c911 if any(wk(x) == date(2026, 11, 16) for x in days[h])]
r911s = [h for h in c911 if any(wk(d(t)) == date(2026, 11, 16) for t in sess[h])]
print(f"    Cohort bắt đầu tuần 09/11: n = {len(c911)}; W1 theo ngày = {pct(len(r911), len(c911))}; W1 theo phiên = {pct(len(r911s), len(c911))}")
