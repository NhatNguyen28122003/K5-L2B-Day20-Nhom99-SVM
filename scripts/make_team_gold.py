"""Dựng team-gold cho overlap clip bằng bỏ phiếu đa số 2/3 giữa các bản v1 độc lập.

Cách làm (ghi lại để Coach đối chiếu):
- Bản khởi đầu (base) là annotator có F1 trung bình cao nhất với hai người còn lại.
- Ở mỗi frame và mỗi lớp, ghép Hungarian giữa các cặp (IoU ≥ 0,5 cho box; lệch ≤ 20 px cho polyline).
- Giữ shape của base nếu ít nhất một người khác khớp (2/3 đồng ý).
- Thêm shape mà hai người còn lại cùng khớp nhưng base thiếu (2/3 đồng ý), lấy hình học của người thứ nhất.
- Thuộc tính lấy theo đa số các shape đã khớp; hòa thì giữ giá trị của base.

Usage: py scripts/make_team_gold.py --base B.xml --others A.xml C.xml --out team-gold.xml
"""
from __future__ import annotations

import argparse
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from svmlab import cvat_video  # noqa: E402
from svmlab.cvat_video import Track, Video  # noqa: E402
from svmlab.matching import match_shapes  # noqa: E402


def vote_attrs(shapes):
    keys = set().union(*(s.attributes.keys() for s in shapes))
    out = {}
    for k in keys:
        vals = [s.attributes[k] for s in shapes if k in s.attributes]
        cnt = Counter(vals).most_common()
        top = [v for v, c in cnt if c == cnt[0][1]]
        base_v = shapes[0].attributes.get(k)
        out[k] = base_v if base_v in top else top[0]
    return out


def build(base: Video, a: Video, c: Video, name: str) -> tuple[Video, dict]:
    gold_tracks: dict[int, Track] = {t.id: Track(t.id, t.label) for t in base.tracks}
    next_id = max(gold_tracks, default=-1) + 1
    added_map: dict[tuple[str, int], int] = {}
    stats = Counter()
    fb, fa, fc = base.by_frame(), a.by_frame(), c.by_frame()
    for f in range(base.n_frames):
        labels = {t.label for t, _ in fb.get(f, []) + fa.get(f, []) + fc.get(f, [])}
        for lab in sorted(labels):
            B = [(t, s) for t, s in fb.get(f, []) if t.label == lab]
            A = [(t, s) for t, s in fa.get(f, []) if t.label == lab]
            C = [(t, s) for t, s in fc.get(f, []) if t.label == lab]
            kind = (B or A or C)[0][1].kind
            ba = {i: j for i, j, _ in match_shapes(kind, [s for _, s in B], [s for _, s in A])}
            bc = {i: j for i, j, _ in match_shapes(kind, [s for _, s in B], [s for _, s in C])}
            ac = match_shapes(kind, [s for _, s in A], [s for _, s in C])
            for i, (t, s) in enumerate(B):
                votes = [s] + ([A[ba[i]][1]] if i in ba else []) + ([C[bc[i]][1]] if i in bc else [])
                if len(votes) >= 2:
                    g = s.copy()
                    g.attributes = vote_attrs(votes)
                    gold_tracks[t.id].shapes[f] = g
                    stats["giữ từ base"] += 1
                else:
                    stats["bỏ (chỉ base gán)"] += 1
            used_a, used_c = set(ba.values()), set(bc.values())
            for j, k, _ in ac:
                if j in used_a or k in used_c:
                    continue
                ta, sa = A[j]
                key = ("a", ta.id)
                if key not in added_map:
                    added_map[key] = next_id
                    gold_tracks[next_id] = Track(next_id, lab)
                    next_id += 1
                g = sa.copy()
                g.attributes = vote_attrs([sa, C[k][1]])
                gold_tracks[added_map[key]].shapes[f] = g
                stats["thêm (2 người kia cùng gán)"] += 1
    tracks = [t for t in gold_tracks.values() if t.shapes]
    gold = Video(name, base.width, base.height, base.n_frames, tracks, None, base.source_name)
    return gold, dict(stats)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--base", required=True)
    ap.add_argument("--others", nargs=2, required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    base = cvat_video.load(args.base)
    a, c = (cvat_video.load(p) for p in args.others)
    gold, stats = build(base, a, c, Path(args.out).stem)
    cvat_video.write(gold, args.out)
    print(f"{args.out}: {len(gold.tracks)} track, {gold.track_frames()} track-frame")
    for k, v in stats.items():
        print(f"  {k}: {v}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
