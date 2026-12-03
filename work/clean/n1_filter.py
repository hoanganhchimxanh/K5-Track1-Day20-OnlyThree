"""Ngã rẽ N1 · Lọc tài khoản không phải người học thật.

Chạy:  python work/clean/n1_filter.py   (từ thư mục gốc repo)
Đầu ra: work/clean/valid_learners.csv  (chỉ mã học viên + nhóm lớp, không có chữ người học)
In ra:  bảng số trước/sau lọc theo 3 phương án để ghi vào 2-metrics-dashboard.md
"""
import csv, os, statistics
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA = os.path.join(ROOT, "data")
OUT = os.path.join(ROOT, "work", "clean", "valid_learners.csv")

# ---- LUẬT LỌC (phương án chọn) --------------------------------------------
# Lọc theo cột nhom_lop trong 01_learners.csv, có kiểm chứng bằng hành vi:
#   dev          : tài khoản đội phát triển (hoạt động xuyên mọi đợt lớp, lượng log gấp hàng chục lần)
#   labcoach-k3  : tài khoản coach / người hỗ trợ (không phải người học)
#   (không ghi)  : không thuộc lớp/khoá nào, tạo ngoài các đợt nhập danh sách lớp
EXCLUDE = {"dev", "labcoach-k3", "(không ghi)"}
# ---------------------------------------------------------------------------

def rd(name):
    with open(os.path.join(DATA, name), encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

L = rd("01_learners.csv")
S = rd("02_app_sessions.csv"); V = rd("04_video_events.csv"); C = rd("05_tutor_chat.csv")
NE = rd("07_notebook_entries.csv"); NV = rd("08_notebook_events.csv")
grp = {r["ma_hv"]: r["nhom_lop"] for r in L}

# Hoạt động = có ít nhất 1 dấu vết do người học tự làm (02, 04, 05, 07, 08).
# Bỏ file 06 vì đó là lời AI tự hiện ra, không phải hành động của người học.
days = defaultdict(set)
for rows, col in [(S, "thoi_diem_vn"), (V, "thoi_diem_vn"), (C, "thoi_diem_vn"),
                  (NE, "tao_luc_vn"), (NV, "thoi_diem_vn")]:
    for r in rows:
        if r[col]:
            days[r["ma_hv"]].add(r[col][:10])

BUTTON = ("giải thích giúp mình đoạn này trong bài giảng", "Vì sao mình chọn sai câu này")

def stats(keep):
    acc = [h for h in grp if keep(h)]
    act = [h for h in acc if days[h]]
    chat = [r for r in C if keep(r["ma_hv"])]
    chatters = {r["ma_hv"] for r in chat}
    self_ = [r for r in chat if not r["cau_hoc_vien_viet"].strip().startswith(BUTTON)]
    self_users = {r["ma_hv"] for r in self_}
    per = defaultdict(int)
    for r in chat: per[r["ma_hv"]] += 1
    vids = sum(1 for r in V if keep(r["ma_hv"]))
    nb = {r["ma_hv"] for r in NE if keep(r["ma_hv"])}
    return {
        "Tài khoản": len(acc),
        "Người hoạt động (02/04/05/07/08)": len(act),
        "% tài khoản có hoạt động": f"{len(act)/len(acc)*100:.1f}%",
        "Tin nhắn gửi AI (file 05)": len(chat),
        "Người có ≥1 tin gửi AI": len(chatters),
        "% người hoạt động có nhắn AI": f"{len(chatters)/len(act)*100:.1f}%",
        "Người có ≥1 tin tự viết (bỏ tin bấm nút)": len(self_users),
        "% người hoạt động tự viết tin": f"{len(self_users)/len(act)*100:.1f}%",
        "Tin / người có nhắn AI": f"{len(chat)/len(chatters):.2f}",
        "Tài khoản nhắn nhiều nhất (tin)": max(per.values()),
        "Dấu vết video / người hoạt động": f"{vids/len(act):.1f}",
        "Người viết Sổ hiểu bài (file 07)": len(nb),
        "Trung vị số ngày hoạt động": statistics.median([len(days[h]) for h in act]),
    }

options = {
    "Gốc (không lọc)": lambda h: True,
    "Chỉ bỏ dev + labcoach-k3": lambda h: grp[h] not in {"dev", "labcoach-k3"},
    "CHỌN: bỏ dev + labcoach-k3 + (không ghi)": lambda h: grp[h] not in EXCLUDE,
}
res = {k: stats(f) for k, f in options.items()}
keys = list(next(iter(res.values())).keys())
print("| Chỉ số | " + " | ".join(res) + " |")
print("|---|" + "---|" * len(res))
for k in keys:
    print(f"| {k} | " + " | ".join(str(res[o][k]) for o in res) + " |")

os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["ma_hv", "nhom_lop", "khoa", "ngay_tao_tai_khoan", "co_hoat_dong", "so_ngay_hoat_dong"])
    n = 0
    for r in L:
        if r["nhom_lop"] in EXCLUDE:
            continue
        h = r["ma_hv"]
        w.writerow([h, r["nhom_lop"], r["khoa"], r["ngay_tao_tai_khoan"][:10],
                    1 if days[h] else 0, len(days[h])])
        n += 1
print(f"\nĐã ghi {n} tài khoản hợp lệ -> {OUT}")
