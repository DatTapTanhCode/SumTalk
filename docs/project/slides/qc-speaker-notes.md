# QC Speaker Notes and Slide Handoff — Trần Hải Đăng (2352254)

Content cutoff: 1 December 2026. Slide author: Đăng. Khôi presents Part 2 and validates board figures;
Đạt presents Part 3 and reconciles retrospective minutes; Sơn unifies the theme when assembling the deck.
Slides 1–3 belong to Part 2; slides 4–5 belong to Part 3; slide 6 is a Q&A backup for the team.
Suggested QC speaking time: approximately 3 minutes 15 seconds, excluding Q&A.

| Slide | Duration | Suggested script |
|---|---|---|
| 1. Quality gates | 30 seconds | “We check readiness, implementation and completion. Stories need measurable AC; Dev and QC test both logic and user flows. Mocks check application behavior, while language quality requires real models and reference answers. ISO 9126 provides the classification framework.” |
| 2. Test execution | 40 seconds | “The 27 November closure report confirms that all 23 summary and translation manual cases were executed. This is 100% execution completion, not a documented 100% manual pass rate. Separately, document 04 reports 88/88 backend tests, 8/8 desktop source smoke checks, 8/8 packaged smoke checks and 8/8 local Docker checks Passed on 12 November. These dates and counting units remain separate. The older workbook is retained in the appendix.” |
| 3. Effort and defect analytics | 35 seconds | “The 30 November board snapshot has 16 Done Testing tasks totaling 54 hours, or 20.6% of recorded effort. These hours include several members' Testing work. The defect rate is shown as N/A because the export has no usable defect history; zero Bug records cannot establish a defect-free product. Two Sprint 5 stories remain open although their QC tasks are Done.” |
| 4. Before and after | 40 seconds | “Comparing eight stories from Sprints 1–2 with eight from Sprints 3–5, the share with a Testing task rises from 3/8 to 8/8, an increase of 62.5 percentage points. AC tasks rise from 0% to 100%, and E2E tasks against AC from 0% to 62.5%. We are measuring board traceability, not claiming an equivalent improvement in product quality.” |
| 5. Actions | 30 seconds | “Actions supported by evidence include BA AC/reference tasks, separate QC tasks for AI evaluation and E2E, and Sprint 4 regression work. The next cycle needs run-level logs and separate Bugs to measure escaped defects, repair time and regression effectiveness. Causes behind the actions should be reconciled with Đạt's retrospective account.” |
| 6. Q&A | Backup | Use the answers on the slide. For detailed sources, open `data/qc/test_cases.en.csv`, `manifest.json`, or Chapter 6 and Appendix B of the QC report. Original workbook text remains in `test_cases.csv`. |

Points to keep accurate when presenting:

- **23/23 = 100%** is manual execution completion reported on 27 November. The case-level manual pass count is unavailable.
- **88/88**, **8/8**, **8/8**, **8/8** are separate historical automation results from 12 November; do not add them together.
- **24/52 = 46.2%** describes documented outcomes in the archived 13 November workbook; it is not the final execution rate or final pass rate.
- **24/24 = 100%** is the pass rate among cases with an outcome; 28 cases are Pending in the same snapshot.
- **37.5% → 100% = +62.5 percentage points**, not “62.5% fewer defects.”
- **54 hours** are Activity=Testing; **31 hours** are Đăng's Testing work; **47 hours** cover all Đăng's tasks.
- Do not add 88 pytest tests, desktop smoke checks and 52 workbook cases into a single test total.
- Do not present 17.8 s remote and 56.7 s local as measurements before and after a retrospective.
- Workbook v1 reports 52/52; v2 corrects this to 24 Passed/28 Pending. That is a reporting correction, not a failed product execution.
- Do not treat acceptance minutes planned for 3 December as already signed at the 1 December cutoff.

Quantitative sources: `../data/azure-devops-2026-11-30.tsv`, workbook v2 in the repository root,
`../04-quality-and-test.md`, and `../06-project-closure-report.md` Section 3.0.
Standard source: [ISO/IEC 9126-1:2001](https://www.iso.org/standard/22749.html), accessed 1 December 2026.
It is withdrawn and used only as the course framework; no certification is claimed.

Build the slides and chart from this directory:

```bash
latexmk -pdf -outdir=build -interaction=nonstopmode -halt-on-error qc-slides.tex
latexmk -pdf -outdir=build -interaction=nonstopmode -halt-on-error qc-before-after.tex
```

The PDF can be presented or imported into the combined deck; edit the `.tex` source directly.
The chart is also supplied as PNG and vector PDF in `../deliverables/qc/`.
No PowerPoint or Google Slides file has been created. Names and original evidence identifiers are retained.
