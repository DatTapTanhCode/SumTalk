"""Thống kê Azure Boards cho mục 4.1, 4.2, 5.2, 5.3 của báo cáo cuối kỳ.

Đọc bản xuất work item (data/azure-devops-<ngày>.tsv), in các bảng chính và ghi
CSV vào data/part2/ để làm slide Part 2.

    python docs/project/tools/devops_stats.py [đường_dẫn_tsv]
"""
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
SRC = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "data" / "azure-devops-2026-11-30.tsv"
OUT = ROOT / "data" / "part2"
RATE = 100_000  # VND / giờ, như tài liệu 03 và 06
SPRINTS = {  # ngày bắt đầu, ngày kết thúc (Azure Boards)
    "Sprint 1": ("2026-09-11", "2026-09-25"),
    "Sprint 2": ("2026-09-25", "2026-10-09"),
    "Sprint 3": ("2026-10-19", "2026-10-30"),
    "Sprint 4": ("2026-11-02", "2026-11-12"),
    "Sprint 5": ("2026-11-13", "2026-11-27"),
}
DONE = {"Done"}

d = pd.read_csv(SRC, sep="\t")
for c in ["oe", "cw", "rw", "task_sp", "story_sp", "effort"]:
    d[c] = pd.to_numeric(d[c], errors="coerce")
for c in ["astart", "aend", "act", "closed", "created"]:
    d[c] = pd.to_datetime(d[c], errors="coerce")
d["tags"] = d["tags"].fillna("")
stories = d[d.type == "User Story"].copy()
tasks = d[(d.type == "Task") & (d.state != "Removed")].copy()
OUT.mkdir(parents=True, exist_ok=True)


def save(df, name):
    df.to_csv(OUT / f"{name}.csv", index=False, encoding="utf-8-sig")
    print(f"\n== {name}\n{df.to_string(index=False)}")


# 0. Cấu trúc board
print("Loại work item:", d.type.value_counts().to_dict(), "| trạng thái:", d.state.value_counts().to_dict())

# 1. Story point: cam kết / hoàn thành / chuyển sprint
rows = []
for s in SPRINTS:
    st = stories[stories.sprint == s]
    carried_out = stories[(stories.sprint != s) & stories.tags.str.contains(s.lower().replace(" ", "-"))]
    carried_in = st[st.tags.str.contains("carry-over")]
    committed = st.story_sp.sum() + carried_out.story_sp.sum()
    completed = st[st.state.isin(DONE)].story_sp.sum()
    open_sp = st[~st.state.isin(DONE)].story_sp.sum()
    rows.append(dict(sprint=s, stories=len(st) + len(carried_out), sp_committed=committed,
                     sp_carried_in=carried_in.story_sp.sum(), sp_completed=completed,
                     sp_carried_out=carried_out.story_sp.sum() + open_sp,
                     effort_initial=st.effort.sum() + carried_out.effort.sum()))
sp = pd.DataFrame(rows)
sp["completion_pct"] = (100 * sp.sp_completed / sp.sp_committed).round(1)
save(sp, "story_points_by_sprint")

# 2. Giờ: ước lượng / thực tế / chi phí / velocity
rows = []
for s, (a, b) in SPRINTS.items():
    t = tasks[tasks.sprint == s]
    days = (pd.Timestamp(b) - pd.Timestamp(a)).days
    done_sp = sp.loc[sp.sprint == s, "sp_completed"].item()
    oe = t.oe.sum()
    cw = t.cw.sum()
    rows.append(dict(sprint=s, days=days, tasks=len(t), tasks_done=int(t.state.isin(DONE).sum()),
                     hours_estimated=oe if oe else None, hours_actual=cw,
                     actual_over_estimate=round(cw / oe, 2) if oe else None,
                     cost_vnd=int(cw * RATE), velocity_sp=done_sp,
                     hours_per_sp=round(cw / done_sp, 2) if done_sp else None))
hours = pd.DataFrame(rows)
save(hours, "hours_velocity_cost_by_sprint")

# 3. Độ chính xác ước lượng theo task (Sprint 2-5, task có cả ước lượng và thực tế)
e = tasks.dropna(subset=["oe", "cw"])
e = e[(e.oe > 0) & e.state.isin(DONE | {"Ready for Release", "Testing"})].copy()
e["ratio"] = e.cw / e.oe
e["band"] = pd.cut(e.ratio, [0, 0.75, 1.25, 10], labels=["thấp hơn >25%", "trong ±25%", "vượt >25%"])
print("\nSố task có ước lượng:", len(e), "| khớp chính xác:", int((e.cw == e.oe).sum()),
      "| MAPE:", round(100 * (abs(e.cw - e.oe) / e.oe).mean(), 1), "%")
save(e.band.value_counts().rename_axis("band").reset_index(name="tasks"), "estimate_accuracy_bands")
acc = e.groupby("activity").agg(tasks=("id", "size"), estimated=("oe", "sum"), actual=("cw", "sum")).reset_index()
acc["actual_over_estimate"] = (acc.actual / acc.estimated).round(2)
save(acc, "estimate_accuracy_by_activity")
save(e.sort_values("ratio", ascending=False).head(8)[["id", "sprint", "who", "title", "oe", "cw"]],
     "largest_overruns")

# 4. Effort theo hoạt động và loại công việc
act = tasks.groupby("activity").cw.sum().reset_index(name="hours")
act["share_pct"] = (100 * act.hours / act.hours.sum()).round(1)
save(act.sort_values("hours", ascending=False), "effort_by_activity")
ovh = tasks[tasks.parent.isna() & tasks.cw.notna()]
print("\nTask không gắn story (quản lý/điều phối/regression):", len(ovh), "task,", ovh.cw.sum(), "giờ")

# 5. Đóng góp theo người và sprint
pv = tasks[tasks.sprint != "Backlog"].pivot_table(index="who", columns="sprint", values="cw", aggfunc="sum", fill_value=0)
pv["total"] = pv.sum(axis=1)
pv["share_pct"] = (100 * pv.total / pv.total.sum()).round(1)
pv["tasks"] = tasks.groupby("who").size()
save(pv.sort_values("total", ascending=False).reset_index(), "contribution_by_member")

# 6. Chi phí theo story (giờ thực tế của các task con x đơn giá)
cost = tasks.dropna(subset=["parent"]).groupby("parent").agg(tasks=("id", "size"), estimated=("oe", "sum"),
                                                              actual=("cw", "sum")).reset_index()
cost = cost.merge(stories[["id", "sprint", "title", "story_sp", "state"]], left_on="parent", right_on="id")
cost["cost_vnd"] = (cost.actual * RATE).astype(int)
cost["hours_per_sp"] = (cost.actual / cost.story_sp).round(2)
save(cost[["parent", "sprint", "title", "story_sp", "tasks", "estimated", "actual", "hours_per_sp", "cost_vnd", "state"]],
     "cost_by_story")

# 7. Truy vết requirement -> test (task Requirements/Testing dưới mỗi story)
tr = []
for _, s in stories.iterrows():
    ch = tasks[tasks.parent == s.id]
    tr.append(dict(story=s.id, sprint=s.sprint, title=s.title,
                   ac_tasks=int(((ch.activity == "Requirements") & ch.title.str.contains("acceptance criteria")).sum()),
                   test_tasks=int((ch.activity == "Testing").sum()),
                   e2e_vs_ac=int(ch.title.str.contains("against the acceptance criteria").sum())))
save(pd.DataFrame(tr), "requirement_test_traceability")

# 7b. Board có được lập trước khi sprint chạy không (ngày tạo work item so với ngày bắt đầu sprint)
rows = []
for s, (a, b) in SPRINTS.items():
    x = d[d.sprint == s]
    lag = (x.created - pd.Timestamp(a)).dt.days
    rows.append(dict(sprint=s, items=len(x), created_by_day1=int((lag <= 1).sum()),
                     pct_by_day1=round(100 * (lag <= 1).mean(), 1), max_lag_days=int(lag.max())))
save(pd.DataFrame(rows), "board_timeliness")

# 8. Burndown giờ theo ngày (dựng lại từ ngày hoàn thành thực tế của task)
bd = []
for s, (a, b) in SPRINTS.items():
    t = tasks[tasks.sprint == s].copy()
    size = t.oe.where(t.oe > 0, t.cw).fillna(0)  # Sprint 1 không có ước lượng: dùng giờ thực tế
    fin = t.aend.where(t.aend.notna(), t.closed.where(t.state.isin(DONE)))
    total = size.sum()
    days = pd.date_range(a, b)
    for i, day in enumerate(days):
        bd.append(dict(sprint=s, day=i, date=day.date(), ideal=round(total * (1 - i / (len(days) - 1)), 2),
                       remaining=total - size[fin <= day].sum()))
save(pd.DataFrame(bd), "burndown_hours")

# 9. Release burndown theo story point
total = stories.story_sp.sum()
rel = [dict(after="Bắt đầu", sp_done_cum=0, sp_remaining=total)]
cum = 0
for s in SPRINTS:
    cum += sp.loc[sp.sprint == s, "sp_completed"].item()
    rel.append(dict(after=s, sp_done_cum=cum, sp_remaining=total - cum))
save(pd.DataFrame(rel), "release_burndown_sp")
