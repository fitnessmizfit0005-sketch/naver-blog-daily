"""상단 메뉴(hubnav)를 메뉴 목록 한 곳(tools/hubnav_menu.json)에 맞춰 통일한다.

- docs 아래 모든 html에서 <nav class="hubnav">…</nav>를 찾아 최신 메뉴로 바꾼다.
  (생성기가 예전 메뉴로 새 페이지를 만들어도 배포 때 자동으로 고쳐짐)
- 현재 페이지에 맞는 버튼에 class="on"을 붙인다 (주소가 가장 길게 겹치는 메뉴).
- docs/hubnav.js 도 같은 목록으로 다시 만든다. 다른 저장소(당근·쇼핑쇼츠) 페이지가 이 파일을 불러서 메뉴를 맞춘다.

메뉴를 추가하거나 바꿀 때는 tools/hubnav_menu.json 만 고치면 된다.
배포(Deploy Pages) 때 자동 실행. 사용: python tools/hubnav.py [docs 폴더]
"""
import html, json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent
BASE = "https://fitnessmizfit0005-sketch.github.io/naver-blog-daily/"
NAV = re.compile(r'<nav class="hubnav"[^>]*>.*?</nav>', re.S)

def build(menu, page_url):
    best = max((m for m in menu if page_url.startswith(m["url"])), key=lambda m: len(m["url"]), default=None)
    out = []
    for m in menu:
        on = m is best
        attr = ' class="on" aria-current="page"' if on else ''
        out.append(f'<a{attr} href="{html.escape(m["url"])}">{html.escape(m["label"])}</a>')
    return '<nav class="hubnav" aria-label="사이트 이동">' + "".join(out) + '</nav>'

def main(docs):
    menu = json.loads((ROOT / "hubnav_menu.json").read_text(encoding="utf-8"))
    docs = pathlib.Path(docs)
    n = 0
    for f in docs.rglob("*.html"):
        s = f.read_text(encoding="utf-8")
        if 'class="hubnav"' not in s:
            continue
        rel = f.relative_to(docs).as_posix()
        url = BASE + (rel[:-10] if rel.endswith("index.html") else rel)
        t = NAV.sub(lambda _: build(menu, url), s, count=1)
        if t != s:
            f.write_text(t, encoding="utf-8"); n += 1
    js = ("/* 자동 생성: tools/hubnav.py — 메뉴 수정은 tools/hubnav_menu.json 에서 */\n"
          "(function(){var M=" + json.dumps(menu, ensure_ascii=False) + ";\n"
          "function run(){var navs=document.querySelectorAll('nav.hubnav');if(!navs.length)return;"
          "var u=location.href,b=null;M.forEach(function(m){if(u.indexOf(m.url)===0&&(!b||m.url.length>b.url.length))b=m;});"
          "navs.forEach(function(n){n.innerHTML='';M.forEach(function(m){var a=document.createElement('a');a.href=m.url;a.textContent=m.label;"
          "if(m===b){a.className='on';a.setAttribute('aria-current','page');}n.appendChild(a);});});}\n"
          "if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',run);else run();})();\n")
    (docs / "hubnav.js").write_text(js, encoding="utf-8")
    print(f"hubnav: {n}개 페이지 메뉴 갱신, hubnav.js 생성")

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "docs")
