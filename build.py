#!/usr/bin/env python3
"""개인정보처리방침 공개 페이지를 만든다. 원문은 policies.py. `python3 build.py && python3 check.py` 뒤 푸시."""
import html
import re
from pathlib import Path

from policies import ADS, APPS, LISTED, UPDATED

HERE = Path(__file__).resolve().parent
CONTACT = "seukkang@gmail.com"  # 월하참 처리방침과 같은 연락처
CSS = ("body{margin:0;background:#fff;color:#222;font:16px/1.7 -apple-system,'Apple SD Gothic Neo','Noto Sans KR',sans-serif;word-break:keep-all}"
       "main{max-width:680px;margin:0 auto;padding:40px 20px 80px}h1{font-size:26px;line-height:1.35;margin:0 0 6px}"
       "h2{font-size:18px;margin:32px 0 8px}p{margin:0 0 12px;overflow-wrap:anywhere}.date{color:#666}nav{margin:0 0 32px;font-size:15px}"
       "article+article{margin-top:72px;padding-top:48px;border-top:1px solid #ddd}ul{padding-left:20px}a{color:#1a56c4}"
       "@media(prefers-color-scheme:dark){body{background:#141414;color:#e8e8e8}.date{color:#aaa}article+article{border-color:#333}a{color:#8ab4f8}}")


def inline(s: str) -> str:
    s = html.escape(s, quote=False)
    s = re.sub(r"(https?://[^\s)<,]+[^\s)<,.])", r'<a href="\1">\1</a>', s)
    return s.replace(html.escape(CONTACT), f'<a href="mailto:{CONTACT}">{CONTACT}</a>')


def page(title: str, body: str, lang: str) -> str:
    return (f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f"<title>{html.escape(title)}</title><style>{CSS}</style></head><body><main>{body}</main></body></html>\n")


def article(app: dict, k: int) -> str:
    """k = 0 영어, 1 한국어."""
    name, game = app["name"][k], app.get("game")
    secs = [(t[k], [p[k] for p in ps]) for t, ps in app["body"]]
    if app["ads"]:
        kind, kind_ko, path, *extra = app["ads"]
        what = "game" if game else "app"
        kid = app.get("kid")  # 아이가 함께 쓰는 앱: 광고 식별자를 쓰지 않는다
        if k == 0:
            paras = [f"The {what} {kind} using Google AdMob. To show and measure ads, Google may process your {'' if kid else 'advertising ID, '}IP address, approximate location based on the IP address, your interactions with ads and diagnostic information. "
                     "Google's policy is at https://policies.google.com/technologies/ads"]
            paras += [e[0] for e in extra]
            paras.append(f"In the European Economic Area, the United Kingdom and other places where consent is required, the {what} asks for it first. You can change your choice in {path[0]}." + ("" if kid else " You can reset or delete your advertising ID in the Google settings on your device."))
        else:
            what = "게임" if game else "앱"
            paras = [f"이 {what}은 Google AdMob을 이용해 {kind_ko}. 광고를 표시하고 성과를 측정하기 위해 Google이 {'' if kid else '광고 식별자, '}IP 주소, IP 주소로 추정한 대략적인 위치, 광고와의 상호작용, 진단 정보를 처리할 수 있습니다. "
                     "Google의 정책은 https://policies.google.com/technologies/ads 에서 확인할 수 있습니다."]
            paras += [e[1] for e in extra]
            paras.append(f"유럽경제지역과 영국 등 동의가 필요한 지역에서는 먼저 동의를 요청합니다. 선택은 {path[1]}에서 바꿀 수 있습니다." + ("" if kid else " 광고 식별자는 기기의 Google 설정에서 재설정하거나 삭제할 수 있습니다."))
        secs.append((ADS[k], paras))
    if app.get("kid"):
        secs.append(("Children", ["Children may use this app together with a parent or guardian. The app does not ask for a child's name, photo, voice or location, and we do not collect personal information from children."]) if k == 0
                    else ("아동", ["부모나 보호자와 아이가 함께 쓰는 앱입니다. 아이의 이름, 사진, 목소리, 위치를 묻지 않으며, 개발자는 아이의 개인정보를 수집하지 않습니다."]))
    elif app.get("children", True):
        secs.append(("Children", [f"The {'game' if game else 'app'} is not directed at children under 13."]) if k == 0
                    else ("아동", [f"이 {'게임' if game else '앱'}은 만 13세 미만 아동을 대상으로 하지 않습니다."]))
    secs.append(("Contact", [CONTACT]) if k == 0 else ("문의", [CONTACT]))
    date = app.get("updated", UPDATED)  # 한 앱만 고쳤을 때는 그 앱에만 날짜를 적는다
    head = (f"{name} Privacy Policy", f"Last updated: {date[0]}") if k == 0 else (f"{name} 개인정보처리방침", f"시행일: {date[1]}")
    body = "".join(f"<h2>{inline(t)}</h2>" + "".join(f"<p>{inline(p)}</p>" for p in ps) for t, ps in secs)
    return f'<article id="{"en" if k == 0 else "ko"}" lang="{"en" if k == 0 else "ko"}"><h1>{inline(head[0])}</h1><p class="date">{head[1]}</p>{body}</article>'


def main() -> None:
    for key, app in APPS.items():
        order = (1, 0) if app.get("ko_first") else (0, 1)
        other = '<nav><a href="#en">English</a></nav>' if order[0] else '<nav><a href="#ko">한국어</a></nav>'
        d = HERE / key
        d.mkdir(exist_ok=True)
        title = f"{app['name'][1]} 개인정보처리방침" if order[0] else f"{app['name'][0]} Privacy Policy"
        (d / "privacy.html").write_text(page(title, other + "".join(article(app, k) for k in order), "ko" if order[0] else "en"), encoding="utf-8")
    links = "".join(f'<li><a href="{k}/privacy.html">{html.escape(APPS[k]["name"][0], quote=False)}</a></li>' for k in LISTED)
    (HERE / "index.html").write_text(page("Privacy policies", f"<h1>Privacy policies</h1><ul>{links}</ul><p>{inline(CONTACT)}</p>", "en"), encoding="utf-8")
    print("ok", len(APPS))


if __name__ == "__main__":
    main()
