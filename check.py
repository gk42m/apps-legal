#!/usr/bin/env python3
"""공개 글의 어색한 버릇을 찾는다. 처리방침 페이지 전부, 또는 준 파일들: python3 check.py [파일 …]"""
import html
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
BAD = {"긴 줄표": r"—|–", "요약": r"요약:|Summary in English", "해요체": r"(?:아요|어요|해요|예요|돼요|려요|워요|져요|나요)[.。 ]",
       "가운뎃점": r"\s·\s", "화살표": r"→|›", "꺾쇠": r"[「」]", "안쪽 메모": r"docs/|ADR|build\.py|채운다|TODO|development/", "모델 흔적": r"(?i)\b(claude|gemini|chatgpt|anthropic|as an ai)\b"}


def text(p: Path) -> str:
    t = p.read_text(encoding="utf-8")
    if p.suffix == ".html":
        t = re.sub(r"<style.*?</style>|<title>.*?</title>", "", t, flags=re.S)
        t = html.unescape(re.sub(r"<[^>]+>", " ", t))
    return re.sub(r"‘개인정보 · 광고’", "", t)  # 앱에 적힌 메뉴 이름


files = [Path(a) for a in sys.argv[1:]] or sorted(HERE.glob("*/privacy.html")) + [HERE / "index.html"]
n = 0
for f in files:
    t = text(f)
    for k, r in BAD.items():
        for m in list(re.finditer(r, t))[:3]:
            n += 1
            print(f"{f.parent.name}/{f.name} [{k}] …{t[max(0, m.start() - 18):m.end() + 14]!r}")
print(f"{len(files)}개 · 걸린 곳 {n}")
sys.exit(bool(n))
