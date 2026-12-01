# Trần Hải Đăng — QC Handoff (2352254)

Content cutoff: **1 December 2026**. Scope follows [task-assignment.md](task-assignment.md).
The content is written and compiled for inclusion in the team report; it does not replace approval by
its joint owners. This handoff, the report, slides, chart and readable case appendix are in English.

| Assignment | Deliverable | Collaboration |
|---|---|---|
| 3.4 DoR/DoD | [Section 3.4 fragment](../docs/project/report/final/qc-dor-dod.tex): inputs, AC/test data, and distinctions between Dev handoff, QA, Done and release | Sơn (BA) reconciles and integrates |
| 6.1 Quality Plan, ISO 9126 | [Chapter 6](../docs/project/report/final/qc-ch6.tex): six attributes, Entry/Implementation/Exit gates, severity and responsibilities | QC, PO |
| 6.2 Testing Strategy | Chapter 6: unit, integration, E2E, desktop, manual/UAT, performance, and real/mock AI | Dev, BA |
| 6.3 Test Execution & Defect Analytics | Chapter 6: 52 cases, 16 Testing tasks, 54 hours, sprint status and defect-data limitations | Khôi validates the snapshot |
| 7.2 QC input on issues across sprints | [Section 7.2 input](../docs/project/report/final/qc-retro-input.tex) | Đạt combines this with his analysis and minutes |
| 7.4 Before/after quality & metrics | [Section 7.4 fragment](../docs/project/report/final/qc-ch7-impact.tex) and chart: AC 0% → 100%, Testing 37.5% → 100%, E2E against AC 0% → 62.5% | Joint responsibility with Đạt |
| Appendix B | [Appendix fragment](../docs/project/report/final/qc-appendix-b.tex), [52 detailed cases](../docs/project/data/qc/appendix-b-cases.md), [English CSV](../docs/project/data/qc/test_cases.en.csv), original evidence CSV, log template and four additional Sprint 5 test designs | QC |
| Part 2 slides | [Slides 1–3](../docs/project/slides/qc-slides.tex): gates, execution, effort and defect data | Khôi presents and validates figures |
| Part 3 slides | Slides 4–5: before/after chart and actions supported by evidence | Đạt presents and reconciles the retrospective |
| Role-based Q&A | Slide 6 and [speaker notes](../docs/project/slides/qc-speaker-notes.md) | Đăng supports QC answers; Sơn unifies the theme |

Ready-to-open files:

- [QC report PDF](../docs/project/deliverables/qc/qc-report.pdf).
- [Six QC slides PDF](../docs/project/deliverables/qc/qc-slides.pdf).
- [Before/after chart PNG](../docs/project/deliverables/qc/qc-before-after.png) and [vector PDF](../docs/project/deliverables/qc/qc-before-after.pdf).
- [Derived figures and source manifest](../docs/project/data/qc/manifest.json).

## Integration into the final report

The [standalone preview](../docs/project/report/final-qc-preview.tex) uses the repository's existing LaTeX
style with [QC-specific English presentation overrides](../docs/project/report/qc-english.sty).
These overrides translate the cover, headers, footer and document-information labels without changing
other reports. The preview sets chapter/section counters for checking. When integrating, include only
the fragments at the appropriate locations in the main document:

```latex
% In Chapter 3, after Section 3.3:
\input{final/qc-dor-dod}
% In Chapter 6 (the main document supplies \chapter):
\input{final/qc-ch6}
% Inside Đạt's Section 7.2 (the fragment supplies a \subsection):
\input{final/qc-retro-input}
% After Section 7.3:
\input{final/qc-ch7-impact}
% After \appendix, the main document supplies the Appendix B chapter:
\input{final/qc-appendix-b}
```

The table input path `../data/qc/case_index.tex` is relative to the build directory
`docs/project/report/`. Do not include the entire preview in the combined report. The slide PDF is
ready for presentation and the `.tex` source is editable; there is no PPTX or Google Slides file.
No documents have been sent to others and no approvals have been recorded on the team's behalf.

## Figures to use in the final presentation

| Measure | Figure | Source date and interpretation |
|---|---|---|
| Backend automation | 88/88 Passed | 12 November; historical reported result |
| Desktop source smoke | 8/8 Passed | 12 November; historical reported result |
| Desktop packaged smoke | 8/8 Passed | 12 November; historical reported result |
| Local Docker checks | 8/8 Passed | 12 November; local deployment checks |
| Summary/translation manual execution | 23/23 executed (100%) | 27 November; team-reported completion, not a supplied case-level pass count |
| Testing task completion | 16/16 Done | 30 November board snapshot |
| Testing effort | 54 hours / 262 hours = 20.6% | 30 November board snapshot |
| Product defect rate, MTTR, DRE | N/A | No usable defect history in the export |

Use [release_quality_summary.csv](../docs/project/data/qc/release_quality_summary.csv) for the dated
presentation summary. The report and slide 2 now lead with these results. The original 24/52 figure
remains an archived workbook result, not a claim that final execution stopped at 46.2%. No per-case
outcomes or defect counts have been invented.

## Figures and limitations to preserve during integration

1. **Workbook v2, 13 November:** 24 Passed, zero Failed and 28 Pending out of 52 cases at that historical date. V1's 52/52 Passed
   claim was corrected in v2. Use v2 with its date; do not treat the two versions as a before/after product comparison.
2. **Azure Boards, 30 November:** all 16 Testing tasks are Done, totaling 54 hours (20.6% of 262 task hours).
   Đăng has 11 Testing tasks/31 hours in Sprints 3–5; his total across all task types is 47 hours.
   Stories #114/#115 remain In Progress although QC tasks #120/#125 are Done.
3. **Team confirmation without detailed logs:** the [closure report](../docs/project/06-project-closure-report.md)
   Section 3.0 confirms completion of E2E, 23 QC cases and AWS deployment on 27 November. This is
   report-level evidence, without individual actual results/builds/testers superseding workbook statuses.
   Minutes planned for 3 December fall after the 1 December cutoff and cannot be treated as signed.
4. **Defect analytics:** there are zero separate Bug records. Actual defect count, defect reduction,
   MTTR, leakage and DRE are undetermined. Illustrative figures must not be presented as actual results.
   Limitations L-01–L-04 do not replace a Bug history.
5. **Before/after:** Sprints 1–2 and Sprints 3–5 each contain eight stories. Metrics measure task presence
   on the board, not code coverage or a causal effect of retrospective actions.
6. **AC numbering differences:** [six cases S-04–S-09](../docs/project/data/qc/traceability_warnings.csv)
   have workbook AC numbers that differ from the [original test specification](../docs/testing/sprint3-test-cases.md).
   Retain both the source requirement and canonical AC; BA/QC should reconcile the version before acceptance.
   Workbook sprint labels are also legacy requirement groupings and must not allocate board effort.
7. **AI and performance:** real-model logs for Vietnamese WER, chrF++ and hallucination review are absent;
   the SRS chrF++ threshold is not agreed. An 11.6-minute performance sample does not replace a complete
   60-minute measurement. Remote 17.8 s and local 56.7 s are not before/after improvement figures.

## Reproduction and validation

From the repository root:

```bash
python3 docs/project/tools/qc_evidence.py
```

The script uses only the Python standard library and leaves the workbook and board export unchanged.
It writes CSVs, the detailed case appendix, LaTeX tables and a SHA-256 manifest to `docs/project/data/qc/`.
Original workbook text is retained in `test_cases.csv`; `test_cases.en.csv` provides translated text
with identical IDs, dates, source rows and outcome meanings. The translation mapping is maintained in
[`qc_case_translations.en.json`](../docs/project/tools/qc_case_translations.en.json), whose hash is
also recorded. Missing translations fail explicitly rather than silently dropping cases.
SHA-256 verifies the snapshot identity; it is not proof of an independent audit of the source evidence.

Build the PDFs:

```bash
cd docs/project/report
latexmk -pdf -interaction=nonstopmode -halt-on-error final-qc-preview.tex
cd ../slides
latexmk -pdf -outdir=build -interaction=nonstopmode -halt-on-error qc-slides.tex
latexmk -pdf -outdir=build -interaction=nonstopmode -halt-on-error qc-before-after.tex
```

Actual raw QA execution logs are unavailable for inclusion. The [CSV template](../docs/testing/qc-execution-template.csv)
contains only a header. Populate run ID, timestamp/timezone, tester, build, environment, model, case ID,
expected/actual result, status, Bug ID and artifact only after a real execution. A blank template is not
a test result. This documentation work does not rerun pytest, Playwright, desktop or real-model tests:
the current environment lacks pytest and Node/npm, a Windows setup and UAT devices. Data, calculations,
PDF compilation and layout have been checked; results are recorded in
[`validation.txt`](../docs/project/deliverables/qc/validation.txt).
