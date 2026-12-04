"""N4 segmentation and dashboard group aggregates (N1 allowlist only).

Run from repository root: python work/clean/n4_segmentation.py
Exports aggregate group statistics and a text-free roster of the four selected
Pro Users; no learner message or notebook text is written.
"""
import csv
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data"
OUT = ROOT / "work" / "dashboard" / "hoang-anh-data"
START, END, LAUNCH = "2026-10-06", "2026-11-30", "2026-11-17"
BUTTON_PREFIXES = (
    "giải thích giúp mình đoạn này trong bài giảng",
    "vì sao mình chọn sai câu này",
)


def read(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def write(name, fields, rows):
    with (OUT / name).open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)


def pct(a, b):
    return round(a * 100 / b, 1) if b else ""


valid_rows = read(ROOT / "work" / "clean" / "valid_learners.csv")
valid = {r["ma_hv"] for r in valid_rows}
learners = {r["ma_hv"]: r for r in read(DATA / "01_learners.csv") if r["ma_hv"] in valid}
days, weeks, post_days = defaultdict(set), defaultdict(set), defaultdict(set)
typed, buttons, class_replies = Counter(), Counter(), Counter()
notes = Counter()
opened, completed = defaultdict(set), defaultdict(set)


def record_activity(h, timestamp):
    if h not in valid or not timestamp:
        return
    day = timestamp[:10]
    if START <= day <= END:
        days[h].add(day)
        weeks[h].add(date.fromisoformat(day).isocalendar()[:2])
    if LAUNCH <= day <= END:
        post_days[h].add(day)


for filename, time_column in [
    ("02_app_sessions.csv", "thoi_diem_vn"),
    ("04_video_events.csv", "thoi_diem_vn"),
    ("05_tutor_chat.csv", "thoi_diem_vn"),
    ("07_notebook_entries.csv", "tao_luc_vn"),
    ("08_notebook_events.csv", "thoi_diem_vn"),
]:
    for row in read(DATA / filename):
        record_activity(row["ma_hv"], row[time_column])

for row in read(DATA / "04_video_events.csv"):
    h, day = row["ma_hv"], row["thoi_diem_vn"][:10]
    if h in valid and START <= day <= END and row["su_kien"] == "video_opened":
        opened[h].add(row["video"])

# The shared N3 table has one row per measurable learner × video pair and the
# selected completion decision; only counts, not row-level IDs, leave this script.
for row in read(ROOT / "work" / "clean" / "n3_pair_coverage.csv"):
    if row["ma_hv"] in valid and row["xem_het_luat_chon"] == "1":
        completed[row["ma_hv"]].add(row["video"])

for row in read(DATA / "05_tutor_chat.csv"):
    h, day = row["ma_hv"], row["thoi_diem_vn"][:10]
    if h not in valid or not START <= day <= END:
        continue
    text = row["cau_hoc_vien_viet"].strip().lower()
    if text.startswith(BUTTON_PREFIXES):
        buttons[h] += 1
    else:
        typed[h] += 1
    if row["kenh"] == "video_discussion_reply":
        class_replies[h] += 1

for row in read(DATA / "07_notebook_entries.csv"):
    h = row["ma_hv"]
    if h in valid and LAUNCH <= row["tao_luc_vn"][:10] <= END and row["hoc_vien_viet"].strip():
        notes[h] += 1
for row in read(DATA / "08_notebook_events.csv"):
    h = row["ma_hv"]
    if h in valid and LAUNCH <= row["thoi_diem_vn"][:10] <= END and row["su_kien"] == "so_hieu_bai_reviewed":
        notes[h] += 1

active = set(days)
# Pro requires repeated study, active user-authored AI activity or meaningful
# notebook activity. The feature behavior is a selection criterion, so group
# differences on AI/notebook are descriptive and not independent evidence.
pro = {
    h for h in active
    if len(days[h]) >= 5 and len(weeks[h]) >= 3 and (typed[h] >= 3 or notes[h] >= 1)
}
steady = {
    h for h in active
    if len(days[h]) >= 3 and len(weeks[h]) >= 2 and h not in pro
}
visited = active - pro - steady
groups = [("Ghé qua", visited), ("Học đều", steady), ("Pro user", pro)]

summary = []
for name, members in groups:
    member_list = sorted(members)
    post_cohort = members & set(post_days)
    writers = {h for h in post_cohort if notes[h] > 0}
    completed_users = sum(bool(completed[h]) for h in members)
    summary.append({
        "nhom": name,
        "so_nguoi": len(members),
        "ty_le_tren_589_pct": pct(len(members), len(active)),
        "so_ngay_hoat_dong_tb": round(sum(len(days[h]) for h in members) / len(members), 1),
        "nguoi_co_video_xem_het": completed_users,
        "ty_le_co_video_xem_het_pct": pct(completed_users, len(members)),
        "so_video_xem_het_tb_moi_nguoi": round(sum(len(completed[h]) for h in members) / len(members), 1),
        "nguoi_co_tin_tu_viet": sum(typed[h] > 0 for h in members),
        "so_tin_tu_viet": sum(typed[h] for h in members),
        "tin_tra_loi_ban_hoc_ai": sum(class_replies[h] for h in members),
        "mau_so_hoat_dong_tu_17_11": len(post_cohort),
        "nguoi_viet_so_hoac_nho_nhan_xet": len(writers),
        "ty_le_so_tren_hoat_dong_sau_ra_mat_pct": pct(len(writers), len(post_cohort)),
    })
write("segment_summary.csv", list(summary[0]), summary)

selected = sorted(pro, key=lambda h: (len(days[h]), len(weeks[h]), typed[h] + notes[h], len(completed[h])), reverse=True)[:4]
roster = []
for rank, h in enumerate(selected, 1):
    roster.append({
        "pro_rank": rank,
        "ma_hv": h,
        "nhom_lop": learners[h]["nhom_lop"],
        "ngay_hoat_dong": len(days[h]),
        "tuan_hoat_dong": len(weeks[h]),
        "video_mo": len(opened[h]),
        "video_xem_het": len(completed[h]),
        "tin_tu_viet": typed[h],
        "tin_bam_nut": buttons[h],
        "tin_tra_loi_ban_hoc_ai": class_replies[h],
        "so_y_viet_cong_lan_nho_nhan_xet": notes[h],
    })
write("pro_user_roster.csv", list(roster[0]), roster)
print(f"Active learners: {len(active)}; segments: " + ", ".join(f"{r['nhom']}={r['so_nguoi']}" for r in summary))
print("Selected roster: " + ", ".join(r["ma_hv"] for r in roster))
