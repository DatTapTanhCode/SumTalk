"""Số liệu cho mục 5.5, Chương 7 và slide Part 3 của báo cáo cuối kỳ.

Nguồn: bản xuất Azure Boards (data/azure-devops-2026-11-30.tsv), danh sách pull request GitHub
(data/github-prs-2026-12-01.tsv) và lịch sử git của nhánh main. Ghi CSV vào data/part3/.

    python docs/project/tools/retro_stats.py
"""
import subprocess
import sys
from pathlib import Path

import pandas as pd

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "part3"
OUT.mkdir(parents=True, exist_ok=True)
REV = "9504f4b"  # main ngày 30/11/2026, cố định để chạy lại ra cùng kết quả
SPRINTS = {
    "Sprint 1": ("2026-09-11", "2026-09-25"),
    "Sprint 2": ("2026-09-25", "2026-10-09"),
    "Sprint 3": ("2026-10-19", "2026-10-30"),
    "Sprint 4": ("2026-11-02", "2026-11-12"),
    "Sprint 5": ("2026-11-13", "2026-11-27"),
}

d = pd.read_csv(ROOT / "data" / "azure-devops-2026-11-30.tsv", sep="\t")
for c in ["astart", "aend", "act", "closed", "created"]:
    d[c] = pd.to_datetime(d[c], errors="coerce")
tasks = d[(d.type == "Task") & (d.state != "Removed")].copy()
stories = d[d.type == "User Story"].copy()


def save(df, name):
    df.to_csv(OUT / f"{name}.csv", index=False, encoding="utf-8-sig")
    print(f"\n== {name}\n{df.to_string(index=False)}")


# 1. Task được đóng thế nào: rải đều hay dồn vào một ngày
rows = []
for s, (a, b) in SPRINTS.items():
    t = tasks[tasks.sprint == s]
    end = pd.Timestamp(b)
    done = t[t.state == "Done"]
    rows.append(dict(sprint=s, tasks=len(t), done=len(done), distinct_close_days=done.closed.nunique(),
                     largest_day=int(done.closed.value_counts().max()),
                     largest_day_pct=round(100 * done.closed.value_counts().max() / len(t), 1),
                     closed_on_last_day=int((done.closed == end).sum()),
                     closed_after_end=int((done.closed > end).sum()), not_done=len(t) - len(done),
                     missing_actual_start=int(t.astart.isna().sum()), missing_actual_end=int(t.aend.isna().sum())))
save(pd.DataFrame(rows), "task_closing")

# 2. Thứ tự AC -> code -> test của mỗi story từ Sprint 3 (Actual Start/End, thiếu thì Activated/Closed)
tasks["start"] = tasks.astart.fillna(tasks.act)
tasks["end"] = tasks.aend.fillna(tasks.closed)
rows = []
for _, s in stories.iterrows():
    ch = tasks[tasks.parent == s.id]
    ac = ch[(ch.activity == "Requirements") & ch.title.str.contains("acceptance criteria")]
    if ac.empty:
        continue
    dev = ch[ch.activity == "Development"]
    test = ch[ch.activity == "Testing"]
    open_dev = dev.end.isna().any()
    rows.append(dict(story=int(s.id), sprint=s.sprint, ac_done=ac.end.max().date(), first_dev_start=dev.start.min().date(),
                     ac_before_dev=bool(ac.end.notna().all() and ac.end.max() < dev.start.min()),
                     last_dev_end="open" if open_dev else dev.end.max().date(),
                     first_test_end=test.end.min().date(),
                     test_task_ended_before_dev=int((test.end < dev.end.max()).sum()) if not open_dev else int(test.end.notna().sum())))
save(pd.DataFrame(rows), "ac_dev_test_order")

# 3. Pull request
p = pd.read_csv(ROOT / "data" / "github-prs-2026-12-01.tsv", sep="\t", parse_dates=["created_utc", "merged_utc"])
p["open_minutes"] = ((p.merged_utc - p.created_utc).dt.total_seconds() / 60).round(1)
p["self_merged"] = p.author == p.merged_by
save(p[["pr", "created_utc", "open_minutes", "reviews", "comments", "self_merged", "additions"]], "pull_requests")
print("PR:", len(p), "| có review trên GitHub:", int((p.reviews > 0).sum()), "| tự merge:", int(p.self_merged.sum()),
      "| mở dưới 30 phút:", int((p.open_minutes < 30).sum()), "| trung vị dòng thêm:", p.additions.median())

# 4. Tài khoản git có commit (không tính merge) trong từng giai đoạn
log = subprocess.run(["git", "log", REV, "--no-merges", "--format=%ad\t%an", "--date=short"], cwd=ROOT,
                     capture_output=True, text=True, encoding="utf-8", check=True).stdout
g = pd.DataFrame([x.split("\t") for x in log.strip().splitlines()], columns=["date", "author"])
g["date"] = pd.to_datetime(g.date)
rows = []
for s, (a, b) in SPRINTS.items():
    # ngày 25/09 thuộc Sprint 2
    lo, hi = pd.Timestamp(a), pd.Timestamp("2026-09-24" if s == "Sprint 1" else b)
    x = g[(g.date >= lo) & (g.date <= hi)]
    rows.append(dict(sprint=s, commits=len(x), accounts=x.author.nunique(), days_with_commits=x.date.nunique(),
                     first=x.date.min().date() if len(x) else "", last=x.date.max().date() if len(x) else ""))
save(pd.DataFrame(rows), "git_activity")
