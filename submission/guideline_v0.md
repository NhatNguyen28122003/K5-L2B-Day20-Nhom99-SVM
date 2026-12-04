# Guideline v0 · Nhóm LomDom · Road v2.0 · Ngày 04/12/2026

> Tối đa một trang. Xuất PDF khi nộp (guideline_v0.pdf). Chỉ gán phần tử đường, không gán xe, người.
> Clip: lái xe đô thị Hà Nội (ngày nắng, thu, đêm). 10 s · 5 fps · 50 frame · 1280 px. CVAT **Track mode**, gán mọi frame.

## 1. Lớp cốt lõi (4 lớp) và lý do

Dùng 4 lớp này cho cả hai vòng trên mọi clip phải nộp. Bỏ qua 5 lớp còn lại (crosswalk, stop_line, drivable, road_arrow, road_text) và mọi xe, người.

| Lớp | Kiểu | Thuộc tính bắt buộc | Vì sao chọn (theo clip của nhóm) |
|---|---|---|---|
| lane | polyline | position, style, color, kind | Vạch kẻ có trên phố lớn và đại lộ trong các clip ngày; lane.style và lane.color được đo bằng kappa/α |
| road_curb | polyline | — | Phố cổ, phố hẹp hay mất vạch nhưng vẫn có mép vỉa hè, nên lớp này giữ được ranh giới đường |
| traffic_light | rectangle | color (đổi được), type | Có nhiều nút giao; clip đêm làm màu đèn khó đọc, phù hợp để đo flicker và thuộc tính đổi theo thời gian |
| traffic_sign | rectangle | group | Phố Hà Nội có nhiều biển cấm/hiệu lệnh; traffic_sign.group được đo bằng kappa/α |

Không chọn lớp polygon (crosswalk, drivable, road_arrow, road_text) vì gán đa giác trên 50 frame tốn thời gian, vạch sơn hay bị xe che, và tỷ lệ xuất hiện trong clip thấp hơn 4 lớp trên.

## 2. Bảy quy tắc cho video

Khuôn: `[R-<NHÓM>-<số>] Khi <kịch bản>, thì <lớp | thuộc tính | hình học> phải <hành vi>, đạt <tiêu chí đo được>.`

1. **[R-TRK-1] ID ổn định.** Khi cùng một vật thể xuất hiện liên tục, thì mọi frame của nó phải nằm trong **một** track, đạt 0 ID switch trên mỗi track (không tách, không tráo ID). Dương: f… · Âm: f… · Road v2.0 · v0
2. **[R-TRK-2] Khi bị che.** Khi vật thể bị che ≤ 50% diện tích, thì vẫn gán và vẽ hộp/đường theo **phần nhìn thấy**. Khi bị che > 50% hoặc hoàn toàn trong ≤ 5 frame (1 s), thì đặt **outside** ở các frame đó rồi tiếp tục cùng track ID khi vật thể hiện lại. Dương: f… · Âm: f… · v0
3. **[R-TRK-3] Kết thúc track.** Khi vật thể ra khỏi khung hình, nhỏ hơn 15 px ở cạnh ngắn, hoặc bị che quá 5 frame liên tiếp, thì track phải đặt **outside** từ frame đầu tiên không còn thấy, đạt sai lệch ≤ 1 frame. Dương: f… · Âm: f… · v0
4. **[R-TRK-4] Bắt đầu track mới.** Khi vật thể lần đầu nhìn thấy rõ (cạnh ngắn ≥ 15 px với đèn/biển, đoạn vạch dài ≥ 50 px với lane/curb), thì phải bắt đầu track ở đúng frame đó. Vật thể đã kết thúc theo R-TRK-3 rồi xuất hiện lại sau > 5 frame thì tạo track **mới**. Dương: f… · Âm: f… · v0
5. **[R-LIGHT-1] Thuộc tính đổi theo thời gian.** Khi đèn đổi màu thật, thì `traffic_light.color` phải đổi đúng frame đổi, và mỗi màu phải giữ **≥ 3 frame liên tiếp**; đèn không đọc được màu (xa, lóa, đêm) thì gán `unknown`, không đoán. Đạt 0 flicker (không có đoạn màu < 3 frame). Các thuộc tính khác không đổi được trong track. Dương: f… · Âm: f… · v0
6. **[R-LANE-1] Vị trí và hình học vạch.** Khi gán lane, thì L1/R1 là vạch sát trái/phải làn xe đang chạy, L2/R2 là vạch kế tiếp, còn lại là `other`. Polyline phải bám tâm vạch từ đáy ảnh tới điểm còn nhìn rõ, ≥ 3 điểm, đạt độ lệch trung bình ≤ 5 px và không nhảy > 10 px giữa hai frame liền nhau. Dương: f… · Âm: f… · v0
7. **[R-SIGN-1] Nhóm biển và hộp.** Khi gán traffic_sign, thì `group` theo hình dạng và màu biển (tròn viền đỏ = prohibitory, tròn nền xanh = mandatory, tam giác = warning, chữ nhật xanh = information, biển phụ dưới biển chính = supplementary, tách hộp riêng). Hộp ôm sát mép biển, không gồm cột, đạt IoU ≥ 0,5 giữa hai annotator. Dương: f… · Âm: f… · v0

## 3. Ca chưa rõ (để ngỏ, ghi vào edge_cases.csv)

- Đèn LED nhấp nháy theo nhịp camera ở clip đêm: đổi sang `off` hay giữ màu?
- Vạch mờ, đứt quãng do mòn: `dashed` hay `solid`?
- Mép vỉa hè bị xe máy đỗ che kín: kéo curb qua hay dừng track?
- Cụm nhiều biển chung một cột: gán từng biển hay gộp hộp?
- Đèn đếm ngược, đèn cho người đi bộ cạnh đèn xe: `type` nào?
