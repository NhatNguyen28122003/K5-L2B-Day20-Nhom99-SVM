# Exit ticket và retro · Day 20 · Nhóm LomDom (N99)

## Tự chấm (7 điểm)

1. **Chỉ số đồng thuận nào thay đổi rõ nhất từ v0 sang v1?**
   Không chỉ số nào đổi: F1 micro giữ 0,68 / 0,58 / 0,81 và α traffic_sign.group giữ −0,093 ở cả hai vòng. Lý do là 0/3 CR được duyệt nên guideline v1 = v0, và bản v1 là chính bản xuất cuối đã sửa trong buổi. Chênh lệch lớn nhất nằm giữa các lớp chứ không giữa các vòng: lane F1 0,85–0,92 so với road_curb F1 0,30–0,71.

2. **Quy tắc hoặc ca biên khó nhất?**
   R-SIGN-1 / CR-LOMDOM-01, clip_226 f6–f22. Với cùng một biển, member1 gán `other`, member2 và member3 gán `prohibitory`. % thô đạt 85,6% nhưng α = −0,093 (CI95% [−0,145; −0,050]). Ở cùng biển đó, điểm bắt đầu track lệch 20–22 frame (f0, f20, f22), gây 20/38 FN traffic_sign ở cặp member1↔member2.

3. **Release, Hold hay Rework?**
   Chưa kết luận, phải kiểm thêm. Mẫu QC mới có 0/60 nhãn, nên luật 3 (mẫu < 60) chặn trước khi xét tỷ lệ lỗi. So với team-gold bỏ phiếu 2/3, F1 đạt 0,72 / 0,95 / 0,86 (trung bình 13,1/15 điểm). check_tracks gợi ý 194 ứng viên lỗi trên 6 clip riêng nhưng chưa xác nhận.

## Retro nhóm (3 điểm)

1. **Giữ lại:** đo IAA ngay sau vòng 1. Số liệu chỉ ra đúng chỗ có vấn đề (road_curb lệch TB 7,4–11,8 px, α âm ở traffic_sign.group) thay vì tranh luận cảm tính.
2. **Mất thời gian nhất:** sửa đi sửa lại XML trên overlap clip mà không lưu bản trước khi trao đổi. Hậu quả là v0 và v1 trùng nhau và không đo được hiệu quả của vòng 2. Ví dụ: biển xa ở clip_226 f0–f22 mỗi người bắt đầu track ở một frame khác nhau.
3. **Lần sau đổi:** xuất và commit bản v0 ngay khi xong vòng 1, trước mọi trao đổi (Data lead phụ trách). Gửi CR sớm từ Task 4 để kịp có ít nhất 1 CR được duyệt trước vòng 2 (Guideline owner phụ trách). Dành 25′ cho QC bằng mắt 60 nhãn (Reviewer phụ trách).
