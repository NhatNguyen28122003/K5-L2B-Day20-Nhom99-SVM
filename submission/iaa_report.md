# Báo cáo đồng thuận (IAA) · v0 và v1

## IAA v0

- File: N99_clip_226_member1.xml, N99_clip_226_member2.xml, N99_clip_226_member3.xml
- Frame dùng: tất cả 50
- Ghép box/polygon khi IoU ≥ 0,50; polyline khi lệch ≤ 20 px

### member1 ↔ member2

| Lớp | Kiểu | TP | FP | FN | Precision | Recall | F1 | Lệch TB (px) | ≤ 5 px |
|---|---|---|---|---|---|---|---|---|---|
| lane | polyline | 55 | 2 | 7 | 0,96 | 0,89 | 0,92 | 4,5 | 0,69 |
| road_curb | polyline | 38 | 23 | 62 | 0,62 | 0,38 | 0,47 | 9,9 | 0,11 |
| traffic_sign | rectangle | 55 | 6 | 38 | 0,90 | 0,59 | 0,71 | — | — |

F1 gộp (micro): **0,68**

| Thuộc tính | Số cặp | Kappa | Đọc |
|---|---|---|---|
| traffic_light.color | 0 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |
| lane.style | 55 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |
| lane.color | 55 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |
| traffic_sign.group | 55 | 0,00 | cần sửa quy tắc (< 0,6) |

ID switch: **0** trên 148 track-frame đã khớp → **0,00 / 100 track-frame**

### member1 ↔ member3

| Lớp | Kiểu | TP | FP | FN | Precision | Recall | F1 | Lệch TB (px) | ≤ 5 px |
|---|---|---|---|---|---|---|---|---|---|
| lane | polyline | 47 | 2 | 15 | 0,96 | 0,76 | 0,85 | 4,7 | 0,70 |
| road_curb | polyline | 23 | 32 | 77 | 0,42 | 0,23 | 0,30 | 7,4 | 0,35 |
| traffic_sign | rectangle | 48 | 3 | 45 | 0,94 | 0,52 | 0,67 | — | — |

F1 gộp (micro): **0,58**

| Thuộc tính | Số cặp | Kappa | Đọc |
|---|---|---|---|
| traffic_light.color | 0 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |
| lane.style | 47 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |
| lane.color | 47 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |
| traffic_sign.group | 48 | 0,00 | cần sửa quy tắc (< 0,6) |

ID switch: **1** trên 118 track-frame đã khớp → **0,85 / 100 track-frame**

### member2 ↔ member3

| Lớp | Kiểu | TP | FP | FN | Precision | Recall | F1 | Lệch TB (px) | ≤ 5 px |
|---|---|---|---|---|---|---|---|---|---|
| lane | polyline | 49 | 0 | 8 | 1,00 | 0,86 | 0,92 | 3,5 | 0,80 |
| road_curb | polyline | 41 | 14 | 20 | 0,75 | 0,67 | 0,71 | 11,8 | 0,20 |
| traffic_sign | rectangle | 45 | 6 | 16 | 0,88 | 0,74 | 0,80 | — | — |

F1 gộp (micro): **0,81**

| Thuộc tính | Số cặp | Kappa | Đọc |
|---|---|---|---|
| traffic_light.color | 0 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |
| lane.style | 49 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |
| lane.color | 49 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |
| traffic_sign.group | 45 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |

ID switch: **1** trên 135 track-frame đã khớp → **0,74 / 100 track-frame**

### Krippendorff α (nominal, gộp mọi annotator)

| Thuộc tính | Số đơn vị | Số annotator | % thô | α | CI 95% (bootstrap, seed 20) | Đọc |
|---|---|---|---|---|---|---|
| traffic_light.color | 0 | 3 | — | — | — | không xác định (thiếu dữ liệu hoặc mọi người cùng một giá trị) |
| lane.style | 56 | 3 | 100,0% | — | — | không xác định (thiếu dữ liệu hoặc mọi người cùng một giá trị) |
| lane.color | 56 | 3 | 100,0% | — | — | không xác định (thiếu dữ liệu hoặc mọi người cùng một giá trị) |
| traffic_sign.group | 59 | 3 | 85,6% | -0,093 | [-0,145; -0,050] | không dùng (< 0,667) |

α có thể thấp dù % thô cao khi một giá trị áp đảo (vd. phần lớn đèn đỏ).
CI bootstrap lấy mẫu lại theo track-frame trong clip này. Các frame liền nhau có thể phụ thuộc nhau.

### Flicker (thuộc tính đổi giữa frame liền kề mà không phải đổi thật)

| Annotator | Flicker | Track-frame | Track có flicker |
|---|---|---|---|
| member1 | 0 | 255 | — |
| member2 | 0 | 179 | — |
| member3 | 0 | 155 | — |

Đổi thật được ước lượng bằng cách bỏ đoạn ngắn hơn `--min-run` frame; nếu có file `--real-changes`, dùng file đó.

### Tệp đầu vào (SHA-256)

- `N99_clip_226_member1.xml` · `e9682d2293fb1720a46b71c51ff6b0c76af03f7a534885e36055107319349917`
- `N99_clip_226_member2.xml` · `1f47ed3f66da9bd2b14fa6f165fc70f534fb8a5e34d70518bad8cf1a3758a774`
- `N99_clip_226_member3.xml` · `326c6c5b9320da9325561d950b9202de172194e9c4b5decf80e16a8c06e904fb`

## IAA v1

- File: N99_clip_226_member1.xml, N99_clip_226_member2.xml, N99_clip_226_member3.xml
- Frame dùng: tất cả 50
- Ghép box/polygon khi IoU ≥ 0,50; polyline khi lệch ≤ 20 px

### member1 ↔ member2

| Lớp | Kiểu | TP | FP | FN | Precision | Recall | F1 | Lệch TB (px) | ≤ 5 px |
|---|---|---|---|---|---|---|---|---|---|
| lane | polyline | 55 | 2 | 7 | 0,96 | 0,89 | 0,92 | 4,5 | 0,69 |
| road_curb | polyline | 38 | 23 | 62 | 0,62 | 0,38 | 0,47 | 9,9 | 0,11 |
| traffic_sign | rectangle | 55 | 6 | 38 | 0,90 | 0,59 | 0,71 | — | — |

F1 gộp (micro): **0,68**

| Thuộc tính | Số cặp | Kappa | Đọc |
|---|---|---|---|
| traffic_light.color | 0 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |
| lane.style | 55 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |
| lane.color | 55 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |
| traffic_sign.group | 55 | 0,00 | cần sửa quy tắc (< 0,6) |

ID switch: **0** trên 148 track-frame đã khớp → **0,00 / 100 track-frame**

### member1 ↔ member3

| Lớp | Kiểu | TP | FP | FN | Precision | Recall | F1 | Lệch TB (px) | ≤ 5 px |
|---|---|---|---|---|---|---|---|---|---|
| lane | polyline | 47 | 2 | 15 | 0,96 | 0,76 | 0,85 | 4,7 | 0,70 |
| road_curb | polyline | 23 | 32 | 77 | 0,42 | 0,23 | 0,30 | 7,4 | 0,35 |
| traffic_sign | rectangle | 48 | 3 | 45 | 0,94 | 0,52 | 0,67 | — | — |

F1 gộp (micro): **0,58**

| Thuộc tính | Số cặp | Kappa | Đọc |
|---|---|---|---|
| traffic_light.color | 0 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |
| lane.style | 47 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |
| lane.color | 47 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |
| traffic_sign.group | 48 | 0,00 | cần sửa quy tắc (< 0,6) |

ID switch: **1** trên 118 track-frame đã khớp → **0,85 / 100 track-frame**

### member2 ↔ member3

| Lớp | Kiểu | TP | FP | FN | Precision | Recall | F1 | Lệch TB (px) | ≤ 5 px |
|---|---|---|---|---|---|---|---|---|---|
| lane | polyline | 49 | 0 | 8 | 1,00 | 0,86 | 0,92 | 3,5 | 0,80 |
| road_curb | polyline | 41 | 14 | 20 | 0,75 | 0,67 | 0,71 | 11,8 | 0,20 |
| traffic_sign | rectangle | 45 | 6 | 16 | 0,88 | 0,74 | 0,80 | — | — |

F1 gộp (micro): **0,81**

| Thuộc tính | Số cặp | Kappa | Đọc |
|---|---|---|---|
| traffic_light.color | 0 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |
| lane.style | 49 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |
| lane.color | 49 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |
| traffic_sign.group | 45 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |

ID switch: **1** trên 135 track-frame đã khớp → **0,74 / 100 track-frame**

### Krippendorff α (nominal, gộp mọi annotator)

| Thuộc tính | Số đơn vị | Số annotator | % thô | α | CI 95% (bootstrap, seed 20) | Đọc |
|---|---|---|---|---|---|---|
| traffic_light.color | 0 | 3 | — | — | — | không xác định (thiếu dữ liệu hoặc mọi người cùng một giá trị) |
| lane.style | 56 | 3 | 100,0% | — | — | không xác định (thiếu dữ liệu hoặc mọi người cùng một giá trị) |
| lane.color | 56 | 3 | 100,0% | — | — | không xác định (thiếu dữ liệu hoặc mọi người cùng một giá trị) |
| traffic_sign.group | 59 | 3 | 85,6% | -0,093 | [-0,145; -0,050] | không dùng (< 0,667) |

α có thể thấp dù % thô cao khi một giá trị áp đảo (vd. phần lớn đèn đỏ).
CI bootstrap lấy mẫu lại theo track-frame trong clip này. Các frame liền nhau có thể phụ thuộc nhau.

### Flicker (thuộc tính đổi giữa frame liền kề mà không phải đổi thật)

| Annotator | Flicker | Track-frame | Track có flicker |
|---|---|---|---|
| member1 | 0 | 255 | — |
| member2 | 0 | 179 | — |
| member3 | 0 | 155 | — |

Đổi thật được ước lượng bằng cách bỏ đoạn ngắn hơn `--min-run` frame; nếu có file `--real-changes`, dùng file đó.

### Tệp đầu vào (SHA-256)

- `N99_clip_226_member1.xml` · `e9682d2293fb1720a46b71c51ff6b0c76af03f7a534885e36055107319349917`
- `N99_clip_226_member2.xml` · `1f47ed3f66da9bd2b14fa6f165fc70f534fb8a5e34d70518bad8cf1a3758a774`
- `N99_clip_226_member3.xml` · `326c6c5b9320da9325561d950b9202de172194e9c4b5decf80e16a8c06e904fb`

## Phân tích bất đồng

> **v0 → v1 không đổi số liệu.** Trong buổi, mỗi người đã sửa bản của mình nhiều lần trước khi xuất. Ba CR vẫn chờ duyệt, nên guideline v1 = v0 và không có quy tắc mới để gán lại vòng 2. Vì vậy bản v1 độc lập là đúng bản xuất cuối đã đặt ở `v0/`, có cùng nội dung. F1 micro giữ 0,68 / 0,58 / 0,81, traffic_sign.group α giữ −0,093 và ID switch giữ 0,00 / 0,85 / 0,74 trên 100 track-frame. Số liệu không tăng vì không có CR nào được duyệt để áp dụng. Ba bất đồng dưới đây vẫn còn ở v1.
>
> **Team-gold** (`N99_clip_226_team-gold.xml`) được dựng bằng bỏ phiếu đa số 2/3 (`scripts/make_team_gold.py`). Bản khởi đầu là member2, người có F1 trung bình cao nhất với hai người kia (0,68 và 0,81). Kết quả: giữ 168 track-frame của member2 vì có ít nhất một người khác khớp, thêm 6 track-frame vì member1 và member3 cùng gán, bỏ 11 track-frame vì chỉ member2 gán. Thuộc tính lấy theo đa số. Gold còn 12 track và 174 track-frame. Reviewer chưa mở CVAT để duyệt lại bằng mắt. Gold dựa trên bản của member2 nên F1 của member2 so với gold (0,95) bị lệch theo hướng có lợi.

1. **traffic_sign.group — clip_226 f6–f22 (EC-04, R-SIGN-1).** Cùng một biển: member1 gán `other` (track #9), member2 và member3 gán `prohibitory`. Raw agreement 85,6% nhưng α = −0,093 (CI95% [−0,145; −0,050]) vì `prohibitory` chiếm gần hết đơn vị, nên một biển lệch nhóm đủ kéo α xuống dưới 0. Kappa cặp = 0,00 ở member1↔member2 (55 cặp) và member1↔member3 (48 cặp). → CR-LOMDOM-01.
2. **Điểm bắt đầu track biển xa — clip_226 f0–f22 (EC-07, R-TRK-4).** member1 bắt đầu biển ở f0 (hộp 18×15 px), member2 ở f20 (14×14 px), member3 ở f22 (15×11 px). Chỉ riêng biển này đã tạo 20/38 FN (member1↔member2) và 22/45 FN (member1↔member3) của traffic_sign; recall 0,59 (member1↔member2) và 0,52 (member1↔member3), so với 0,74 ở member2↔member3. → CR-LOMDOM-01.
3. **road_curb — toàn clip_226 (EC-05, R-LANE-1).** F1 0,47 / 0,30 / 0,71; lệch TB 9,9 / 7,4 / 11,8 px; chỉ 11–35% cặp ≤ 5 px, trong khi lane đạt 69–80%. Ngưỡng 5 px của R-LANE-1 chưa đạt với curb; nguyên nhân (che khuất hay mép mờ) cần reviewer xác nhận trên CVAT. → CR-LOMDOM-02.

Chỉ số chưa đo được: `traffic_light.color` (0 track đèn trên clip_226 ở cả 3 bản), `lane.style`/`lane.color` (100% trùng nên kappa/α không xác định). Flicker = 0 ở cả 3 bản.
