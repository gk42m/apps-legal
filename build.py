#!/usr/bin/env python3
"""앱별 개인정보처리방침 → GitHub Pages(gk42m/apps-legal).
각 앱 저장소 docs/store.md 의 「## 개인정보처리방침…」 절을 읽어 <앱>/privacy.html 로. 연락 자리표시는 CONTACT 로 채운다.
  python3 build.py   (이 폴더에 다시 쓴다)"""
import html, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJ = HERE.parent
CONTACT = "seukkang@gmail.com"  # 월하참 처리방침과 같은 연락처
APPS = [("dolimpan", "Spin the Wheel · 돌림판"), ("seomyeong", "Signature Maker · 서명 만들기"),
        ("gakdo", "Bubble Level & Protractor · 수평계 · 각도기"),
        ("joyul", "Guitar Tuner · 기타 튜너"), ("haegil", "Sun Compass · 해길 나침반"),
        ("teolgi", "Speaker Cleaner: Water Eject · 스피커 물 빼기"),
        ("ullim", "Sound Meter: Noise Log · 소음계 울림"),
        ("hosu", "Ring Sizer · 반지 호수 재기"),
        ("byeotjari", "Light Spot · 볕자리"),
        ("semkkeut", "TabDone · 셈끝"),
        ("oreum", "Floors Up · 오름"),
        ("jatdae", "Price Yardstick · 잣대"),
        ("pixlogic", "Papercraft Nonogram · 매일 그림 로직"),
        ("nagado", "산책 날씨 · 나가도 돼?"),
        ("jejari", "Overlap: Before & After Camera · 겹쳐찍기"),
        ("ildangman", "Paper Swordsman · 성벽 검객"),
        ("jjakpae", "Jjakpae · 짝패", "tichu")]  # (공개 폴더, 이름, 앱 저장소 폴더 — 다르면)
CSS = ("body{margin:0;background:#f7f5f2;color:#222;font:16px/1.7 -apple-system,'Apple SD Gothic Neo','Noto Sans KR',sans-serif}"
       "main{max-width:760px;margin:0 auto;padding:32px 16px 64px}h1{font-size:24px;line-height:1.4}"
       "h2{font-size:19px;margin-top:36px;border-top:1px solid #ddd;padding-top:20px}a{color:#2b5bd7}")


def section(md: str) -> str:
    out, on = [], False
    for line in md.splitlines():
        if line.startswith("## "):
            if on:
                break
            on = "개인정보처리방침" in line
            continue
        if on and not line.lstrip().startswith(">"):  # 「>」 줄은 저장소 안 메모 — 공개 페이지에 넣지 않는다
            out.append(line)
    return "\n".join(out).strip()


def fill(text: str) -> str:
    # 자리표시 「(… 이메일 … 채움/채울 것/채운다)」 → 연락처
    return re.sub(r"\((?:개발자 )?(?:연락 )?이메일[^)]*\)|\(개발자 연락 이메일[^)]*\)|\(연락 이메일[^)]*\)", CONTACT, text)


def inline(s: str) -> str:
    s = html.escape(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(https?://[^\s)<,]+[^\s)<,.])", r'<a href="\1">\1</a>', s)
    return s.replace(html.escape(CONTACT), f'<a href="mailto:{CONTACT}">{CONTACT}</a>')


def to_html(md: str) -> str:
    out, para = [], []

    def flush():
        if para:
            out.append("<p>%s</p>" % "<br>".join(inline(x) for x in para))
            para.clear()

    for line in md.splitlines():
        if line.startswith("#"):
            flush()
            out.append("<h2>%s</h2>" % inline(line.lstrip("#").strip()))
        elif not line.strip():
            flush()
        else:
            para.append(line.strip())
    flush()
    return "\n".join(out)


def page(title: str, body: str) -> str:
    return (f'<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f"<title>{html.escape(title)}</title><style>{CSS}</style></head><body><main>{body}</main></body></html>\n")


links = []
for app, name, *repo in APPS:
    md = fill(section((PROJ / (repo[0] if repo else app) / "docs/store.md").read_text(encoding="utf-8")))
    if CONTACT not in md:
        md += f"\n\nContact · 문의: {CONTACT}"
    elif "문의" not in md and re.search("[가-힣]", md):
        md += f"\n\n문의: {CONTACT}"
    d = HERE / app
    d.mkdir(exist_ok=True)
    (d / "privacy.html").write_text(page(f"{name} — Privacy Policy · 개인정보처리방침",
                                         f"<h1>{html.escape(name)}<br>Privacy Policy · 개인정보처리방침</h1>\n" + to_html(md)), encoding="utf-8")
    links.append(f'<li><a href="{app}/privacy.html">{html.escape(name)}</a></li>')
(HERE / "index.html").write_text(page("Privacy policies · 개인정보처리방침",
    "<h1>Privacy policies · 개인정보처리방침</h1><ul>%s</ul><p>Contact · 문의: %s</p>" % ("".join(links), inline(CONTACT))), encoding="utf-8")
print("ok", [a[0] for a in APPS])
