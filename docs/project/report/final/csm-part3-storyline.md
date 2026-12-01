# Part 3 – Sprint Retrospective và cải tiến: nội dung và mạch trình bày

Người cung cấp nội dung và trình bày: Đạt (Class SM). Làm slide: Nhật (slide 1–5, 7), Đăng (biểu đồ slide 6).
Số liệu: `docs/project/data/part3/` và `docs/project/data/part2/`. Chi tiết: Mục 5.5 và Chương 7.

**Thông điệp chính:** nhóm đã học cách bắt đầu một sprint đúng; bài học còn lại là cách kết thúc một sprint.

## Trước khi làm slide

- [ ] Xác minh #73, #84, #101 (slide 3, 6). Chưa xác minh thì không chiếu "92/102 SP" hay "Sprint 4: 18 SP" như số đã chốt.
- [x] Test Summary: dùng bản v2 ngày 13/11 (24/52 đạt, 28 đang chờ), theo `operation/qc-deliverables.md`.
- [ ] Họp Retrospective Sprint 5 và điền phiếu ở Phụ lục C.
- [ ] Đối chiếu tên Scrum pitfall với slide môn học.
- [ ] Hỏi lại trọng số: file phân công ghi 30% + 40% + 40% = 110%.

## Slide

### 1. Nhóm chạy Retrospective thế nào
- Hình: 5 bước, 45 phút (Set the stage → Gather data → Generate insights → Decide → Close).
- Một dòng: hồ sơ retro chưa đầy đủ, nên vấn đề được dựng lại từ board, git và PR.
- Nói: "Chúng em không dựa vào trí nhớ. Mọi vấn đề sau đây đều có số liệu kèm theo."

### 2. Vấn đề Sprint 1–2: bắt đầu không có kế hoạch nhìn thấy được
- 0/42 work item được tạo trong ngày đầu sprint; Sprint 2 đóng cả 21 task trong một ngày.
- 0/8 story có acceptance criteria; 3/8 có task kiểm thử.
- Pitfall: board để báo cáo, không có Definition of Ready.

### 3. Vấn đề Sprint 3–5: kết thúc không gọn
- Sprint 3: story đóng 30/10, code vào repo 12/11 (trễ 13 ngày).
- Sprint 4: +29 SP ngoài board; 15/18 task đóng ngày cuối; 18 SP cần xác minh.
- Sprint 5: 7/14 task chưa Done dù chỉ còn 2 giờ việc.
- Pitfall: big-bang integration, scope creep, weak DoD, undone work.

### 4. Nguyên nhân gốc
- Việc lập kế hoạch, review và nghiệm thu không có chủ và không có task, nên không được làm đều.
- DoD được viết ra nhưng không có bước kiểm tra: 0/16 PR có review trên GitHub.

### 5. Đã làm gì
| Vấn đề | Hành động | Ai |
|---|---|---|
| Board nhập muộn | Task refine và planning mỗi sprint | Khôi, Điền |
| Không có AC | Mỗi story có task AC và task test | Sơn, Đăng |
| Code tích hợp muộn | Nhánh feature + PR, mỗi người một tài khoản | Đạt, cả nhóm |
| PR quá lớn | Lùi `main`, merge lại từng phần (#6 → #7–#10) | Đạt |
| Phình phạm vi | Rà PR #12, gỡ tính năng ngoài work item | Đạt |

### 6. Trước và sau (Đăng đã vẽ: `docs/project/slides/qc-slides.tex`, slide 4–5)
- Cột đôi S1–S2 / S4–S5: board đúng hạn 0% → 100%; story có AC 0/8 → 6/6; tài khoản git 1 → 8.
- Đường: hoàn thành cam kết SP 100 – 100 – 100 – 78,3 – 33,3%. **Giữ đường này trên slide.**
- Test backend: 88 → 97, đạt 97/97 (chạy lại 01/12). Không viết "lỗi giảm": board không có Bug nào để đo.
- Nói: "Sprint 1–2 đạt 100% vì backlog nhập sau khi đã biết kết quả. Khi nhập trước, cam kết mới thật sự được kiểm tra."

### 7. Bài học và bước tiếp theo
1. Cải tiến cần một task và một người phụ trách.
2. Done là sản phẩm chạy được, không phải trạng thái trên board.
3. Review ngắn vẫn có giá trị.
4. Việc ngoài board vẫn chiếm năng lực của nhóm.
- Tiếp theo: WIP limit cho Testing, branch protection + CI, AC xong trước khi code, mỗi CR có story.

## Câu hỏi có thể gặp

| Câu hỏi | Trả lời |
|---|---|
| Cải tiến mà sao Sprint 5 chỉ 33%? | Hai story đã merge code, kẹt ở Testing/Ready for Release với 2 giờ còn lại. Sprint 5 cũng không còn task điều phối nào. Số 100% của Sprint 1–2 không so sánh được vì backlog nhập sau. |
| Có biên bản retro không? | Chưa đủ: #52 còn To Do, #59 không có tệp. Đây là một trong các điểm yếu, và Phụ lục C nói rõ phần nào dựng lại. |
| Vì sao đa số commit là của một tài khoản? | Đến Sprint 4 code được tích hợp qua một máy (vấn đề P4). Sprint 5 cả tám thành viên commit. Số commit không đo đóng góp. |
| Code review thế nào? | GitHub không ghi nhận review nào. PR #12 được rà trước khi merge và đã sửa bốn điểm (commit 45e7fc2). Hành động B3 là bật branch protection. |
| 29 SP ngoài board ai duyệt? | Nhật ký chưa ghi người duyệt. [CẦN ĐIỀN: PO/PM trả lời] |
| Story #73, #84, #101 demo được không? | [CẦN ĐIỀN sau khi xác minh] |
