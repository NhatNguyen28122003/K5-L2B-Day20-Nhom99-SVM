# So với team-gold và quyết định

Team-gold: `N99_clip_226_team-gold.xml`

| Annotator | F1 (micro) | Điểm F1 /15 | ID switch | IDsw/100 track-frame |
|---|---|---|---|---|
| N99_clip_226_member1 | 0,72 | 9,3 | 3 | 1,95 |
| N99_clip_226_member2 | 0,95 | 15,0 | 0 | 0,00 |
| N99_clip_226_member3 | 0,86 | 15,0 | 4 | 2,84 |

F1 theo lớp:

| Annotator | Lớp | TP | FP | FN | F1 |
|---|---|---|---|---|---|
| N99_clip_226_member1 | lane | 55 | 7 | 1 | 0,93 |
| N99_clip_226_member1 | road_curb | 42 | 58 | 17 | 0,53 |
| N99_clip_226_member1 | traffic_sign | 57 | 36 | 2 | 0,75 |
| N99_clip_226_member2 | lane | 56 | 1 | 0 | 0,99 |
| N99_clip_226_member2 | road_curb | 55 | 6 | 4 | 0,92 |
| N99_clip_226_member2 | traffic_sign | 57 | 4 | 2 | 0,95 |
| N99_clip_226_member3 | lane | 49 | 0 | 7 | 0,93 |
| N99_clip_226_member3 | road_curb | 45 | 10 | 14 | 0,79 |
| N99_clip_226_member3 | traffic_sign | 47 | 4 | 12 | 0,85 |

Kappa thuộc tính trên cặp khớp với gold (n = số cặp):

| Annotator | Thuộc tính | n | kappa |
|---|---|---|---|
| N99_clip_226_member1 | lane.style | 55 | — |
| N99_clip_226_member1 | lane.color | 55 | — |
| N99_clip_226_member1 | traffic_sign.group | 57 | 0,00 |
| N99_clip_226_member2 | lane.style | 56 | — |
| N99_clip_226_member2 | lane.color | 56 | — |
| N99_clip_226_member2 | traffic_sign.group | 57 | — |
| N99_clip_226_member3 | lane.style | 49 | — |
| N99_clip_226_member3 | lane.color | 49 | — |
| N99_clip_226_member3 | traffic_sign.group | 47 | — |

## Tệp đầu vào (SHA-256)

- `N99_clip_226_member1.xml` · `e9682d2293fb1720a46b71c51ff6b0c76af03f7a534885e36055107319349917`
- `N99_clip_226_member2.xml` · `1f47ed3f66da9bd2b14fa6f165fc70f534fb8a5e34d70518bad8cf1a3758a774`
- `N99_clip_226_member3.xml` · `326c6c5b9320da9325561d950b9202de172194e9c4b5decf80e16a8c06e904fb`
- `N99_clip_226_team-gold.xml` · `5d703ad5bcff560507c882f61b36734df0a45c6477d5a948d85b6cbc8fa81bea`
