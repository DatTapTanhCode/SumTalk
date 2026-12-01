"""Rebuild QC evidence using only Python's standard library.

Run from any directory: python3 docs/project/tools/qc_evidence.py
Workbook values are historical cached results, never new test executions.
"""

from __future__ import annotations

import csv
import hashlib
import json
import re
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path
from zipfile import ZipFile

PROJECT = Path(__file__).resolve().parents[1]
REPO = PROJECT.parents[1]
OUT = PROJECT / "data" / "qc"
BOARD = PROJECT / "data" / "azure-devops-2026-11-30.tsv"
BOOK = REPO / "TEST_SUMMARY_13112026_SumTalk_v2.xlsx"
CASE_SPEC = REPO / "docs" / "testing" / "sprint3-test-cases.md"
TRANSLATIONS = Path(__file__).with_name("qc_case_translations.en.json")
QUALITY_REPORT = PROJECT / "04-quality-and-test.md"
CLOSURE_REPORT = PROJECT / "06-project-closure-report.md"
NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
FEATURES_EN = {
    "1": "1. Meeting recording", "2": "2. Audio upload", "3": "3. Live transcription",
    "4": "4. Meeting summary", "5": "5. Transcript translation", "6": "6. Desktop application",
    "7": "7. Web and cloud storage", "8": "8. Other devices and UAT",
}
LABELS_EN = {
    "Đạt": "Passed", "Không đạt": "Failed", "Đang chờ": "Pending",
    "Cần chạy lại": "Rerun required", "Chưa chạy": "Not Run",
    "Tự động": "Automated", "Thủ công": "Manual", "Tự động + Thủ công": "Automated + Manual",
    "": "", "—": "—",
}


def english_cases(cases):
    translations = json.loads(TRANSLATIONS.read_text(encoding="utf-8"))
    if set(translations) != {r["id"] for r in cases}:
        raise ValueError("English translations must match every source case ID exactly")
    result = []
    for source in cases:
        row = dict(source)
        row.update(translations[row["id"]])
        row["feature"] = FEATURES_EN[source["feature"].split(".")[0]]
        for key in ("method", "automated_result", "manual_result", "overall_result"):
            row[key] = LABELS_EN[source[key]]
        for vi, en in {
            "ngoài AC": "additional check",
            "yêu cầu bảo mật": "security requirement",
            "Không thuộc story (yêu cầu hỗ trợ trình duyệt)": "No story (browser support requirement)",
            "Không thuộc story (yêu cầu độ chính xác)": "No story (accuracy requirement)",
            "dùng thử": "UAT",
        }.items():
            row["requirement"] = row["requirement"].replace(vi, en)
        row["workbook_sprint"] = source["workbook_sprint"].replace(
            "Sau Sprint 4 (UAT)", "After Sprint 4 (UAT)"
        ).replace("nâng cấp ở Sprint 4", "enhanced in Sprint 4")
        result.append(row)
    return result


def write_csv(name, rows):
    with (OUT / name).open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def workbook_cases():
    with ZipFile(BOOK) as z:
        strings = ["".join(n.itertext()) for n in ET.fromstring(z.read("xl/sharedStrings.xml"))]
        root = ET.fromstring(z.read("xl/worksheets/sheet2.xml"))
        result = []
        for row in root.findall(".//m:sheetData/m:row", NS):
            cells = {}
            for c in row:
                v, inline = c.find("m:v", NS), c.find("m:is", NS)
                value = v.text if v is not None else "".join(inline.itertext()) if inline is not None else ""
                if c.get("t") == "s":
                    value = strings[int(value)]
                cells[re.sub(r"\d", "", c.get("r"))] = value or ""
            if not re.fullmatch(r"[A-Z]+-\d+", cells.get("A", "")):
                continue
            fields = ["id", "feature", "requirement", "workbook_sprint", "objective", "steps", "expected",
                      "method", "automated_result", "manual_result", "overall_result", "notes"]
            case = dict(zip(fields, (cells.get(c, "") for c in "ABCDEFGHIJKL")))
            case.update(source=BOOK.name, source_sheet="Danh sách kiểm thử", source_row=row.get("r"),
                        evidence_date="2026-11-13", evidence_kind="historical_workbook_cached_value")
            result.append(case)
        return result


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    with BOARD.open(encoding="utf-8-sig") as f:
        board = list(csv.DictReader(f, delimiter="\t"))
    tasks = [r for r in board if r["type"] == "Task" and r["state"] != "Removed"]
    stories = [r for r in board if r["type"] == "User Story"]
    testing = [r for r in tasks if r["activity"] == "Testing"]
    write_csv("testing_tasks.csv", testing)
    by_sprint = []
    traceability = []
    for s in stories:
        children = [r for r in tasks if r["parent"] == s["id"]]
        traceability.append(dict(story=s["id"], sprint=s["sprint"], title=s["title"], state=s["state"],
                                 ac_tasks=sum(r["activity"] == "Requirements" and "acceptance criteria" in r["title"] for r in children),
                                 test_tasks=sum(r["activity"] == "Testing" for r in children),
                                 e2e_tasks=sum("against the acceptance criteria" in r["title"] for r in children)))
    write_csv("story_traceability.csv", traceability)
    for i in range(1, 6):
        sprint = f"Sprint {i}"
        ts = [r for r in testing if r["sprint"] == sprint]
        ss = [r for r in traceability if r["sprint"] == sprint]
        by_sprint.append(dict(sprint=sprint, testing_tasks=len(ts), done_testing_tasks=sum(r["state"] == "Done" for r in ts),
                              testing_hours=sum(float(r["cw"] or 0) for r in ts),
                              estimated_testing_hours=sum(float(r["oe"] or 0) for r in ts) if any(r["oe"] for r in ts) else "",
                              stories=len(ss), stories_with_ac=sum(r["ac_tasks"] > 0 for r in ss),
                              stories_with_tests=sum(r["test_tasks"] > 0 for r in ss),
                              stories_with_e2e=sum(r["e2e_tasks"] > 0 for r in ss),
                              bugs_recorded=sum(r["type"] == "Bug" and r["sprint"] == sprint for r in board)))
    write_csv("sprint_quality.csv", by_sprint)
    cases = workbook_cases()
    canonical = {}
    for line in CASE_SPEC.read_text(encoding="utf-8").splitlines():
        cells = [c.strip() for c in line.split("|")]
        if len(cells) > 3 and re.fullmatch(r"[ST]-\d+", cells[1]):
            canonical[cells[1]] = cells[2]
    warnings = []
    for case in cases:
        case["canonical_ac"] = canonical.get(case["id"], "")
        case["traceability_warning"] = ""
        raw_ac = re.search(r"AC (\d+)", case["requirement"])
        if raw_ac and case["canonical_ac"].isdigit() and raw_ac[1] != case["canonical_ac"]:
            case["traceability_warning"] = "AC numbering differs from docs/testing/sprint3-test-cases.md; BA/QC reconciliation required"
            warnings.append(dict(case=case["id"], workbook_ac=raw_ac[1], canonical_ac=case["canonical_ac"],
                                 issue=case["traceability_warning"]))
    write_csv("test_cases.csv", cases)
    display_cases = english_cases(cases)
    write_csv("test_cases.en.csv", display_cases)
    if warnings:
        write_csv("traceability_warnings.csv", warnings)
    groups = []
    for feature in dict.fromkeys(r["feature"] for r in cases):
        subset = [r for r in cases if r["feature"] == feature]
        counts = Counter(r["overall_result"] for r in subset)
        groups.append(dict(feature=feature, total=len(subset), passed=counts["Đạt"], failed=counts["Không đạt"], pending=counts["Đang chờ"]))
    write_csv("execution_by_feature.csv", groups)
    before_after = []
    for label, key in [("Stories with explicit AC task", "ac_tasks"), ("Stories with Testing task", "test_tasks"),
                       ("Stories with E2E against AC task", "e2e_tasks")]:
        before = [r for r in traceability if r["sprint"] in {"Sprint 1", "Sprint 2"}]
        after = [r for r in traceability if r["sprint"] in {"Sprint 3", "Sprint 4", "Sprint 5"}]
        b, a = sum(r[key] > 0 for r in before), sum(r[key] > 0 for r in after)
        before_after.append(dict(metric=label, before_n=b, before_total=len(before), before_pct=100*b/len(before),
                                 after_n=a, after_total=len(after), after_pct=100*a/len(after),
                                 change_percentage_points=100*a/len(after)-100*b/len(before)))
    write_csv("before_after.csv", before_after)
    # Keep different dates, evidence levels and counting units explicit.
    # Execution completion must never be converted into a pass count.
    release_summary = []
    quality_text = QUALITY_REPORT.read_text(encoding="utf-8")
    suites = {
        "pytest backend": ("Backend automation", "automated tests"),
        "Playwright desktop – từ mã nguồn": ("Desktop source smoke", "smoke checks"),
        "Playwright desktop – bản đóng gói": ("Desktop packaged smoke", "smoke checks"),
        "Docker: build image": ("Local Docker deployment", "deployment checks"),
    }
    for prefix, (metric, unit) in suites.items():
        line = next(line for line in quality_text.splitlines() if line.startswith("| " + prefix))
        cells = [c.strip() for c in line.split("|")]
        total, passed, failed = [int(re.search(r"\d+", c)[0]) for c in cells[2:5]]
        release_summary.append(dict(metric=metric, numerator=passed, denominator=total, unit=unit,
                                    measure="pass_count", passed=passed, failed=failed, evidence_date="2026-11-12",
                                    evidence_kind="historical_reported_result", source=str(QUALITY_REPORT.relative_to(REPO)),
                                    source_section="2.2", qualification="Reported in document 04; not freshly rerun"))
    closure_text = CLOSURE_REPORT.read_text(encoding="utf-8")
    manual_count = int(re.search(r"(\d+) test case thủ công đã chạy xong", closure_text)[1])
    release_summary.append(dict(metric="Summary and translation manual execution", numerator=manual_count,
                                denominator=sum(r["id"].startswith(("S-", "T-")) for r in cases), unit="manual cases",
                                measure="execution_completion", passed="", failed="", evidence_date="2026-11-27",
                                evidence_kind="team_reported_completion", source=str(CLOSURE_REPORT.relative_to(REPO)),
                                source_section="3.0, M3", qualification="Execution completed; case-level pass/fail counts not supplied"))
    release_summary.append(dict(metric="Testing task completion", numerator=sum(r["state"] == "Done" for r in testing),
                                denominator=len(testing), unit="work items", measure="task_completion", passed="", failed="",
                                evidence_date="2026-11-30", evidence_kind="board_snapshot", source=str(BOARD.relative_to(REPO)),
                                source_section="Activity=Testing", qualification="Task completion is not case-level acceptance"))
    write_csv("release_quality_summary.csv", release_summary)
    manifest = dict(as_of="2026-12-01", board_snapshot="2026-11-30", workbook_snapshot="2026-11-13",
                    sources=[dict(path=str(p.relative_to(REPO)), sha256=hashlib.sha256(p.read_bytes()).hexdigest()) for p in (BOARD, BOOK, CASE_SPEC, QUALITY_REPORT, CLOSURE_REPORT)],
                    workbook_cases=len(cases), workbook_status_counts=dict(Counter(r["overall_result"] for r in cases)),
                    testing_tasks=len(testing), testing_hours=sum(float(r["cw"] or 0) for r in testing),
                    total_task_hours=sum(float(r["cw"] or 0) for r in tasks),
                    bugs_recorded=sum(r["type"] == "Bug" for r in board),
                    ac_numbering_warnings=len(warnings),
                    manual_cases_execution_completed=manual_count,
                    manual_case_pass_count=None,
                    defect_rate=None,
                    translation=dict(language="en", path=str(TRANSLATIONS.relative_to(REPO)),
                                     sha256=hashlib.sha256(TRANSLATIONS.read_bytes()).hexdigest(),
                                     note="English display text; original evidence CSV, workbook and board export are retained."),
                    limitations=["No new application tests were executed by this extraction.",
                                 "Workbook sprint names are legacy requirement labels; board sprint is authoritative for work allocation.",
                                 "A Done testing task is not a case-level pass log.",
                                 "Zero Bug work items does not prove zero defects; defect rate, MTTR and DRE are unavailable.",
                                 "Closure report contains later team confirmation, not per-case execution evidence."])
    (OUT / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    # Generated LaTeX tables use the same inputs as the CSVs and slides.
    def esc(s):
        return "".join({"&": r"\&", "%": r"\%", "_": r"\_", "#": r"\#", "$": r"\$",
                        "{": r"\{", "}": r"\}"}.get(c, c) for c in str(s))
    lines = ["% Generated by tools/qc_evidence.py; do not edit."]
    for r in display_cases:
        lines.append(" & ".join(esc(r[k]) for k in ("id", "requirement", "objective", "overall_result")) + r" \\")
    (OUT / "case_rows.tex").write_text("\n".join(lines) + "\n", encoding="utf-8")
    # Short tables per feature avoid longtable/output-routine issues on newer TeX Live.
    index = ["% Generated by tools/qc_evidence.py; do not edit."]
    for group in groups:
        index += [r"\begin{table}[H]\centering\small",
                  r"\caption{" + esc(FEATURES_EN[group["feature"].split(".")[0]]) + "}",
                  r"\begin{tabularx}{\linewidth}{@{}P{1.3cm}P{3.1cm}LP{1.9cm}@{}}",
                  r"\toprule\thead{ID} & \thead{Source requirement} & \thead{Test objective} & \thead{Status} \\",
                  r"\midrule"]
        for r in display_cases:
            if r["feature"] == FEATURES_EN[group["feature"].split(".")[0]]:
                index.append(" & ".join(esc(r[k]) for k in ("id", "requirement", "objective", "overall_result")) + r" \\")
        index += [r"\bottomrule\end{tabularx}\end{table}"]
    (OUT / "case_index.tex").write_text("\n".join(index) + "\n", encoding="utf-8")
    details = ["# Appendix B — Detailed Test Cases and Extracted QA Evidence", "",
               "Generated by `python3 docs/project/tools/qc_evidence.py`. Source: " + BOOK.name + ", 13 November 2026.", "",
               "Statuses below are English translations of cached workbook values, not new executions. "
               "Individual source rows do not identify an execution date, tester or build. "
               "Workbook sprint labels are legacy requirement labels and must not allocate Azure Boards effort. "
               "Original evidence remains in `test_cases.csv`; `test_cases.en.csv` provides English text with the same source references. "
               "The later closure report confirms execution of all 23 summary/translation manual cases on 27 November, "
               "without individual outcomes. See `release_quality_summary.csv`; this archive is not the final execution position.", ""]
    for r in display_cases:
        details += [f"## {r['id']} — {r['objective']}", "",
                    f"- Requirement: {r['requirement']}; source sprint label: {r['workbook_sprint']}.",
                    f"- Steps: {r['steps']}", f"- Expected result: {r['expected']}",
                    f"- Method: {r['method']}.", f"- Automated result: {r['automated_result']}; "
                    f"manual result: {r['manual_result'] or 'not recorded'}; overall status: **{r['overall_result']}**.",
                    f"- Source: sheet `{r['source_sheet']}` (original name), row {r['source_row']}.",
                    f"- Source notes (translated): {r['notes'] or 'None.'}", ""]
        if r["canonical_ac"]:
            details += [f"- AC in `docs/testing/sprint3-test-cases.md`: {r['canonical_ac']}.",
                        f"- Reconciliation: {r['traceability_warning'] or 'No AC numbering difference detected.'}", ""]
    (OUT / "appendix-b-cases.md").write_text("\n".join(details), encoding="utf-8")
    print(json.dumps(manifest, ensure_ascii=False, indent=2))
    print(json.dumps(by_sprint, ensure_ascii=False, indent=2))
    print(json.dumps(groups, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
