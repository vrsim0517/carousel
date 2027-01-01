"""카드 PNG로 유튜브 쇼츠·릴스용 세로 영상(1080×1920, 30fps)을 만든다.

실행: python3 .claude/skills/news-carousel/video.py <폴더이름> [장마다 초: 3,5,5,...]
결과: <폴더이름>/shorts.mp4, <폴더이름>/shorts-cover.png
카드는 위 200px 아래에 놓는다. 아래 370px은 앱의 제목과 버튼이 덮는 자리라 비워 둔다.
"""
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image

W, H, TOP, FADE, FPS = 1080, 1920, 200, 0.45, 30


def extend(card):
    """카드 위아래를 가장자리 색으로 채운다. 가장자리에 무늬가 있으면 45px에 걸쳐 그 색으로 흐려지게 한다."""
    px = np.asarray(card, dtype=float).copy()
    top, bottom = np.median(px[0], axis=0), np.median(px[-1], axis=0)
    for rows, color in [(px[:45], top), (px[::-1][:45], bottom)]:
        if np.abs(rows[0] - color).max() > 12:
            a = np.linspace(1, 0, 45)[:, None, None]
            rows[:] = rows * (1 - a) + color * a
    out = np.empty((H, W, 3))
    out[:TOP], out[TOP + len(px):] = top, bottom
    out[TOP:TOP + len(px)] = px
    return Image.fromarray(out.round().astype("uint8"))


def main():
    folder = Path(sys.argv[1])
    cards = sorted((folder / "png").glob("[0-9][0-9].png"))
    if not cards:
        sys.exit("png 폴더에 카드가 없습니다. render.js를 먼저 실행하세요.")
    secs = [float(s) for s in sys.argv[2].split(",")] if len(sys.argv) > 2 else [3.0] + [5.0] * (len(cards) - 1)
    if len(secs) != len(cards):
        sys.exit(f"카드는 {len(cards)}장인데 시간은 {len(secs)}개입니다.")
    with tempfile.TemporaryDirectory() as tmp:
        cmd = ["ffmpeg", "-y", "-loglevel", "error"]
        for i, (card, sec) in enumerate(zip(cards, secs)):
            frame = extend(Image.open(card).convert("RGB"))
            path = Path(tmp) / f"{i}.png"
            frame.save(path)
            if i == 0:
                frame.save(folder / "shorts-cover.png")
            extra = FADE if i < len(cards) - 1 else 0
            cmd += ["-loop", "1", "-framerate", str(FPS), "-t", str(sec + extra), "-i", str(path)]
        cmd += ["-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo"]  # 무음. 음악은 앱에서 고른다
        graph, last, at = [], "0:v", 0.0
        for i in range(1, len(cards)):
            at += secs[i - 1]
            graph.append(f"[{last}][{i}:v]xfade=transition=slideleft:duration={FADE}:offset={at}[v{i}]")
            last = f"v{i}"
        graph.append(f"[{last}]format=yuv420p[v]")
        cmd += ["-filter_complex", ";".join(graph), "-map", "[v]", "-map", f"{len(cards)}:a",
                "-t", str(sum(secs)), "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-tune", "stillimage",
                "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", str(folder / "shorts.mp4")]
        subprocess.run(cmd, check=True)
    print(f"{folder / 'shorts.mp4'}: {sum(secs):.1f}초")


if __name__ == "__main__":
    main()
