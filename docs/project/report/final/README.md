# SumTalk Final Project Report — Cấu trúc mô-đun & Hướng dẫn làm việc song song

Thư mục này chứa toàn bộ các file nguồn LaTeX dạng mô-đun cho **Báo cáo cuối kỳ môn Quản lý Dự án Phần mềm (CO3011)** của **Nhóm 1 - OneForAll (CC01)**, bám sát phân công trong [`operation/task-assignment.md`](../../../../operation/task-assignment.md).

File gốc ghép toàn bộ báo cáo là [`../final-report.tex`](../final-report.tex), kế thừa style chung [`../sumtalk-report.sty`](../sumtalk-report.sty) và thông tin nhóm [`../sumtalk-info.tex`](../sumtalk-info.tex).

---

## 1. Lệnh biên dịch PDF

Chạy tại thư mục `docs/project/report/` (không chạy từ bên trong `final/` vì đường dẫn logo `hcmut.png`, `../data/qc/` và `latexmkrc` đặt tương đối từ `docs/project/report/`):

```bash
cd docs/project/report
latexmk final-report.tex
```

- File PDF xuất ra tại: `docs/project/report/build/final-report.pdf` (đã nằm trong `.gitignore`).
- Bản xem trước riêng của SM (Khôi) và QC (Đăng) vẫn biên dịch độc lập bình thường:
  ```bash
  cd docs/project/report
  latexmk final-sm-preview.tex
  latexmk final-qc-preview.tex
  ```

---

## 2. Bảng phân công file theo thành viên (1 file = 1 người phụ trách)

Các phần có nhiều thành viên phối hợp (**3.4**, **4.2**, **5.1**, **7.2**, **7.4**) đã được tách thành các file riêng ở cấp `\subsection` hoặc file độc lập để **không bao giờ sửa trùng file**.

| Thành viên | Vai trò | Mục được giao | File phụ trách (chỉ sửa file của mình) | Trạng thái | Tài liệu nguồn tham khảo |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Trần Phan Đăng Khôi** | SM | Ma trận đóng góp; 4.1; 4.2 (Agile); 5.2; 5.3 | `final/sm-roster-contribution.tex`<br>`final/sm-ch4.tex`<br>`final/sm-ch5.tex` | **DONE** *(tiếng Việt)* | `docs/project/data/azure-devops-2026-11-30.tsv`, `docs/project/tools/devops_stats.py` |
| **Trần Hải Đăng** | QC | 3.4 (bản thảo DoR/DoD); 6.1–6.3; 7.2 (QC input); 7.4 (chất lượng & lỗi); Phụ lục B | `final/qc-dor-dod.tex`<br>`final/qc-ch6.tex`<br>`final/qc-retro-input.tex`<br>`final/qc-ch7-impact.tex`<br>`final/qc-appendix-b.tex` | **DONE** *(tiếng Anh — chờ thống nhất ngôn ngữ & đối chiếu BA/Class SM)* | `04-quality-and-test.tex`, `docs/project/data/qc/*`, `docs/project/tools/qc_evidence.py`, `operation/qc-deliverables.md` |
| **Nguyễn Phúc Điền** | PO | 1.1–1.4; 2.1, 2.5; 8.1, 8.2 | `final/ch01/1-1-problem-motivation.tex`<br>`final/ch01/1-2-vision-objectives.tex`<br>`final/ch01/1-3-stakeholders-authority.tex`<br>`final/ch01/1-4-business-case.tex`<br>`final/ch02/2-1-scope-users.tex`<br>`final/ch02/2-5-product-showcase-demo.tex`<br>`final/ch08/8-1-planned-vs-actual.tex`<br>`final/ch08/8-2-acceptance-release-notes.tex` | **DONE** *(tiếng Việt)* | `01-project-initiation.tex`, `02-software-requirements-specification.tex`, `06-project-closure-report.tex`, `RELEASE_NOTES_13112026_SumTalk.docx` |
| **Võ Hoàng Sơn** | BA | 2.2, 2.3; 3.1–3.3; đối chiếu 3.4 DoR (`qc-dor-dod.tex`); Phụ lục A; Tóm tắt & Thuật ngữ (cùng Nhật) | `final/ch02/2-2-product-backlog.tex`<br>`final/ch02/2-3-nfr-uiux.tex`<br>`final/ch03/3-1-project-approach.tex`<br>`final/ch03/3-2-scrum-team-raci.tex`<br>`final/ch03/3-3-scrum-ceremonies-comm.tex`<br>`final/appendices/app-a-product-backlog.tex` | Scaffold | `01-project-initiation.tex`, `02-software-requirements-specification.tex`, `03-project-management-plan.tex` |
| **Nguyễn Anh Duy** | Dev | 2.4; 4.5; 5.1 (Sprint 1–2); 5.4 | `final/ch02/2-4-architecture-techstack.tex`<br>`final/ch04/4-5-risk-management.tex`<br>`final/ch05/5-1a-sprint1-2.tex`<br>`final/ch05/5-4-earned-value.tex` | Scaffold | `docs/ARCHITECTURE.md`, `03-project-management-plan.tex`, `05-monitoring-and-control-report.tex`, `06-project-closure-report.tex` |
| **Châu Hùng Hào** | Dev | 3.5; 4.2 (COCOMO / FP); 5.1 (Sprint 3–5) | `final/ch03/3-5-tools-workflow.tex`<br>`final/ch04/4-2b-traditional-estimation.tex`<br>`final/ch05/5-1b-sprint3-5.tex` | Scaffold | `docs/deploy/AWS-EC2-S3.md`, `03-project-management-plan.tex`, `05-monitoring-and-control-report.tex`, `docs/project/tools/pm_calc.py` |
| **Bùi Đoàn Minh Nhật** | Dev | Trang bìa/Thông tin, Tóm tắt, Viết tắt; 4.3, 4.4; 8.3, 8.4; Tài liệu tham khảo | `final/front/doc-info.tex`<br>`final/front/abstract.tex`<br>`final/front/abbreviations.tex`<br>`final/ch04/4-3-schedule-release.tex`<br>`final/ch04/4-4-resource-budget.tex`<br>`final/ch08/8-3-deliverables-links.tex`<br>`final/ch08/8-4-lessons-recommendations.tex`<br>`final/references.tex` | Scaffold | `03-project-management-plan.tex`, `06-project-closure-report.tex`, `docs/project/tools/pm_calc.py` |
| **Đỗ Thành Đạt** | Class SM | 5.5; 7.1–7.3; 7.4 (Quy trình & maturity, nối sau `qc-ch7-impact.tex`); Phụ lục C | `final/ch05/5-5-change-control.tex`<br>`final/ch07/7-1-retro-methodology.tex`<br>`final/ch07/7-2-problems-pitfalls.tex`<br>`final/ch07/7-3-improvement-actions.tex`<br>`final/ch07/7-4a-process-maturity.tex`<br>`final/appendices/app-c-retro-minutes.tex` | Scaffold | `05-monitoring-and-control-report.tex`, `final/sm-ch5.tex`, `final/qc-retro-input.tex` |

---

## 3. Quy tắc tránh xung đột Git & chuẩn trình bày

1. **Mỗi người chỉ sửa đúng các file được giao trong `final/`.** Không sửa `../final-report.tex`, `../sumtalk-report.sty`, hay file của thành viên khác. Nếu cần bổ sung gói LaTeX hoặc macro dùng chung, báo **Nhật** hoặc **Sơn** (người tổng hợp báo cáo).
2. **Không dùng `\include{...}`**, giữ nguyên cấu trúc `\input{...}` trong `final-report.tex` (vì trên Windows/MiKTeX với `out_dir = build/`, `\include{final/...}` sẽ lỗi do không có thư mục con trong `build/`).
3. **Đặt tên `\label{...}` có tiền tố theo chương/mục** khi chuyển bảng, hình, phương trình từ các tài liệu `01`–`06` sang (ví dụ `tab:ch2-backlog`, `fig:ch4-gantt`, `eq:ch5-cpi`) để không bị trùng nhãn (`multiply defined labels`) giữa các chương.
4. **Đặt ảnh mới vào `final/figures/`** và đặt tên theo chương (ví dụ `ch02-architecture.png`, `ch05-s1-board.png`). Ảnh UI spec có sẵn trong `docs/screenshots/ui-spec/` đã nằm trong `\graphicspath`, chỉ cần gọi tên file.
5. **Tuân thủ [`../STYLE-GUIDE.md`](../STYLE-GUIDE.md):** bảng kiểu `booktabs` (`\toprule`, `\midrule`, `\bottomrule`, không kẻ dọc), chú thích bảng đặt **trên** bảng, chú thích hình đặt **dưới** hình, giữ `Overfull \hbox` / `Overfull \vbox` bằng 0 trong `build/final-report.log`.
6. **Các khoá `\cite{...}` đã khai báo sẵn** trong `final/references.tex`: `pid`, `srs`, `pmp`, `qtd`, `mcr`, `pcr`, `pmcalc`, `devopsstats`, `pmbok`, `scrumguide`, `iso9126`.

---

## 4. Các đầu việc chung cần chốt trước khi nộp

- **[TODO — Gỡ phạm vi Desktop / Epic E5 còn lại trong báo cáo]:** Nhóm đã chốt bỏ ứng dụng Desktop Windows (Electron) khỏi phạm vi bàn giao; mã nguồn desktop (`desktop/`, `desktop.bat`, `build-desktop.bat`, `backend/requirements-desktop.txt`, `frontend/src/lib/desktop.ts`, các hook desktop trong backend/frontend) cùng toàn bộ phần PO và scaffold (`1.1`–`1.4`, `2.1`, `2.4`, `2.5`, `3.5`, `8.1`–`8.3`) đã được cập nhật theo phạm vi **Web/PWA + AWS**. Các phần đã viết trước đó tạm giữ nguyên và **cần rà gỡ Desktop sau**:
  - **Phần SM của Khôi:** `sm-roster-contribution.tex` (dòng 64: `CR-03`–`CR-06`, app desktop), `sm-ch4.tex` (dòng 110: `Ba epic E5 (app desktop)... 29 SP`), `sm-ch5.tex` (dòng 56, 313, 326: `E5-E7`, `29 SP`).
  - **Phần QC của Đăng:** `qc-ch6.tex` (dòng 25, 29, 76, 107, 133–134, 202, 218: desktop smoke checks `8/8`, `6` ca kiểm thử desktop, Windows desktop) và dữ liệu/bảng `DT-01..DT-06` trong `docs/project/data/qc/` (`case_index.tex`, `case_rows.tex`, `appendix-b-cases.md`, `execution_by_feature.csv`, `release_quality_summary.csv`, `test_cases*.csv`) nếu bỏ hẳn khỏi phạm vi nghiệm thu.
  - **Các mục scaffold còn lại & tài liệu nền cũ:** các thành viên tiếp tục viết các mục còn lại trong `final/` chỉ mô tả phạm vi **Web/PWA + AWS**; nếu muốn đồng bộ tài liệu lịch sử trước khi nộp, cần cập nhật thêm `docs/ARCHITECTURE.md`, `docs/project/01`–`06` và `operation/task-assignment.md`.
- **Thống nhất ngôn ngữ báo cáo:** phần nền của báo cáo (`sumtalk-report.sty`, `01`–`06`) và phần SM của Khôi (`sm-*.tex`) đang viết bằng **tiếng Việt**, trong khi các file `qc-*.tex` của Đăng viết bằng **tiếng Anh**. Khi hoàn thiện cuối, Sơn & Nhật cần thống nhất với Đăng (dịch các file `qc-*.tex` sang tiếng Việt hoặc thống nhất song ngữ/toàn bộ tiếng Anh).
- Đã điền `\Instructor{MEng. Phan Trung Hieu}` tại [`../sumtalk-info.tex`](../sumtalk-info.tex) (kiểm tra lại chính tả/học hàm trước khi in nộp).
- **Trong phần SM của Khôi (đã gắn `\canDien` hoặc ghi chú sẵn):**
  - Hoàn thiện bảng đóng góp cuối cùng thống nhất giữa 8 thành viên (`tab:contribution-final` trong `sm-roster-contribution.tex`).
  - Bổ sung biên bản Planning Poker từng sprint cho dấu `\canDien` ở mục 4.2 (`sm-ch4.tex`).
  - Đồng bộ lại Azure Boards nếu cần chụp màn hình (bổ sung cấp Epic/Feature/Bug như ghi chú ở mục 4.1) và thống nhất story mốc chuẩn giữa `#26` (5 SP trên board) và `#65` (2 SP trong Tài liệu 03).
- **Trong phần QC của Đăng (`qc-*.tex` & `operation/qc-deliverables.md`):**
  - Sơn (BA) & PO đối chiếu bản thảo mục 3.4 (`qc-dor-dod.tex`), thống nhất ngưỡng chrF++ cho NFR-A5 và chuẩn hoá lại mã AC của `S-04`–`S-09` giữa workbook và `docs/testing/sprint3-test-cases.md`.
  - Đạt (Class SM) đối chiếu mục 7.2 với `qc-retro-input.tex` và hoàn thiện phần quy trình/maturity ở `7-4a-process-maturity.tex` nối tiếp sau `qc-ch7-impact.tex`.
  - Bổ sung log kiểm thử thực tế trước nghiệm thu (E2E mới, kết quả từng case trong 23 case QC, điểm đánh giá AI trên model thật, xác nhận đóng `#114`/`#115` ở Sprint 5).
- **Mục 4.2b (Hào):** lưu ý mục 4.2.1 của Khôi đã tính quy đổi `125 SP × 2,33 giờ/SP = 291 giờ`, hãy dùng thống nhất con số này trong bảng đối chiếu với COCOMO và Function Point.
- **Hoàn thiện cuối (Nhật & Sơn):** viết lại `final/front/abstract.tex`, rà lại `final/front/abbreviations.tex`, cập nhật `final/front/doc-info.tex`, và xóa hết các ô `\canDien`.
