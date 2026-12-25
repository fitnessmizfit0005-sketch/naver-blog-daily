"""유튜브 채널 메뉴(쌈지극장·야담불패·일본시니어) 페이지를 만든다.

- docs/<채널>/data/channel.json  : 채널 정보, 다음 이야기 후보
- docs/<채널>/data/<코드>.json    : 한 편의 진행 상태 + 업로드 패키지(롱폼·숏폼)
- 결과: docs/<채널>/index.html(목록), docs/<채널>/<코드>.html(복사 버튼 있는 업로드 패키지)

사용: python tools/channel_pack.py   (이어서 python tools/hubnav.py docs)
새 편을 올릴 때는 <코드>.json 하나만 추가하고 위 명령을 실행한 뒤 docs 폴더를 커밋한다.
공개 사이트이므로 계정 정보는 넣지 않는다. 대본 전문은 운영자가 원한 일본시니어만 script로 넣는다.
"""
import datetime, html, json, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
CHANNELS = ["ssamzie", "yadam", "jp-senior"]
e = lambda s: html.escape(str(s))
CSS = '''*{box-sizing:border-box}body{margin:0;background:#f5f4f1;color:#222;font:17px/1.65 "Pretendard","Malgun Gothic","Apple SD Gothic Neo","Yu Gothic",sans-serif;word-break:keep-all}
main{max-width:900px;margin:auto;padding:24px 18px 80px}h1{font-size:25px;line-height:1.35;margin:18px 0 4px}h2{font-size:19px;margin:32px 0 10px}.sub{margin:0 0 6px;color:#5d5a54}
a{color:#8d2a24;font-weight:600}.wrap{overflow-x:auto;background:#fff;border:1px solid #dedbd3;border-radius:10px}table{border-collapse:collapse;width:100%;min-width:680px;font-size:16px}
th,td{padding:12px 14px;text-align:left;vertical-align:top;border-bottom:1px solid #ebe8e1}tr:last-child td{border-bottom:0}th{font-size:14px;color:#5d5a54}td small{display:block;font-size:14px;color:#5d5a54}.d{white-space:nowrap}
.chip{display:inline-block;font-size:13px;line-height:1.3;padding:3px 9px;margin:0 4px 5px 0;border:1px solid #cfccc4;border-radius:999px;color:#6a675f}.chip.on{background:#23693f;border-color:#23693f;color:#fff}
.empty{background:#fff;border:1px solid #dedbd3;border-radius:10px;padding:20px}ul{margin:0;padding-left:20px}
.tabs{position:sticky;top:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(75px,1fr));gap:8px;background:#f5f4f1;padding:10px 0;z-index:2}
.tabs button{border:1px solid #cfccc4;background:#fff;border-radius:8px;padding:9px 4px;font:inherit;font-weight:700;cursor:pointer;color:#333}.tabs small{display:block;font-weight:400;font-size:14px}.tabs [aria-selected=true]{background:#8d2a24;border-color:#8d2a24;color:#fff}
dl{display:grid;grid-template-columns:1fr 1fr;gap:10px 22px;margin:14px 0 20px}dt{font-size:14px;color:#5d5a54}dd{margin:0;font-weight:600;overflow-wrap:anywhere}
.c{background:#fff;border:1px solid #dedbd3;border-radius:10px;padding:16px 18px;margin:0 0 14px}.c header{display:flex;justify-content:space-between;align-items:center;gap:12px}h3{margin:0;font-size:18px}.n{margin:2px 0 0;font-size:14px;color:#5d5a54}
pre{margin:12px 0 0;white-space:pre-wrap;overflow-wrap:anywhere;font:inherit}.cp{flex:none;min-width:112px;border:0;border-radius:8px;background:#8d2a24;color:#fff;font:inherit;font-weight:700;padding:9px 16px;cursor:pointer}.cp:hover{background:#73201b}.cp.ok{background:#23693f}
button:focus-visible,summary:focus-visible,input:focus-visible,a:focus-visible{outline:3px solid #e0a72e;outline-offset:2px}details{margin:0 0 14px}summary{cursor:pointer;padding:8px 2px;font-weight:700}
label{display:flex;gap:10px;padding:7px 0;cursor:pointer}input{width:20px;height:20px;margin-top:4px;flex:none;accent-color:#23693f}.scr th{width:112px}.scr td{width:44%}@media(max-width:560px){.scr{min-width:0}.scr tr,.scr td,.scr th{display:block;width:auto;border:0;padding:3px 12px}.scr tr{border-bottom:1px solid #ebe8e1;padding:7px 0}dl{grid-template-columns:1fr}.tabs{gap:5px}.tabs button{font-size:15px}}'''
JS = '''const T=[...document.querySelectorAll(".tabs button")],P=[...document.querySelectorAll("[role=tabpanel]")];
function show(i,s){T.forEach((x,j)=>{x.setAttribute("aria-selected",i==j);P[j].hidden=i!=j});if(s){history.replaceState(null,"","#"+P[i].id.slice(2));scrollTo(0,0)}}
T.forEach((b,i)=>b.onclick=()=>show(i,1));const h=P.findIndex(p=>"#"+p.id.slice(2)==location.hash);if(h>0)show(h);
async function copy(t){try{await navigator.clipboard.writeText(t);return true}catch(e){const a=document.createElement("textarea");a.value=t;a.style.cssText="position:fixed;opacity:0";document.body.append(a);a.select();const r=document.execCommand("copy");a.remove();return r}}
document.querySelectorAll(".cp").forEach(b=>b.onclick=async()=>{const ok=await copy(b.closest(".c").querySelector("pre").textContent);b.textContent=ok?"복사됨":"복사 실패";b.classList.toggle("ok",ok);clearTimeout(b.t);b.t=setTimeout(()=>{b.textContent="복사하기";b.classList.remove("ok")},1800)});
document.querySelectorAll("input").forEach(c=>{const k=CODE+c.dataset.k;try{c.checked=localStorage[k]=="1"}catch(e){}c.onchange=()=>{try{localStorage[k]=c.checked?"1":"0"}catch(e){}}});'''
def navcss():
    s = (ROOT / "docs/index.html").read_text(encoding="utf-8"); i = s.index('<style id="hubnav-css">')
    return s[i:s.index("</style>", i) + 8]
def day(d, y=False):
    t = datetime.date.fromisoformat(d); return (f"{t.year}년 " if y else "") + (f"{t.month}월 {t.day}일" if y else f"{t.month}/{t.day}") + f"({'월화수목금토일'[t.weekday()]})"
def page(title, body, js=""):
    return ('<!doctype html><html lang="ko" data-theme="light"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">'
            f'<title>{e(title)}</title><style>{CSS}</style>{navcss()}</head><body><main><nav class="hubnav" aria-label="사이트 이동"></nav>{body}</main>{js}</body></html>\n')
def card(c, lang):
    n = f'<p class="n">{e(c["note"])}</p>' if c.get("note") else ""
    return f'<section class="c"><header><h3>{e(c["t"])}</h3><button type="button" class="cp" aria-label="{e(c["t"])} 복사">복사하기</button></header>{n}<pre lang="{lang}">{e(c["text"])}</pre></section>'
def episode(ch, ep):
    tabs = panes = ""
    for i, it in enumerate(ep["items"]):
        tabs += f'<button type="button" role="tab" aria-selected="{str(i == 0).lower()}">{e(it["tab"])}<small>{day(it["date"])}</small></button>'
        info = [["공개", day(it["date"], True) + " " + it.get("time", "19:00")]] + it["info"]
        p = "<dl>" + "".join(f"<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>" for a, b in info) + "</dl>" + "".join(card(c, ch["lang"]) for c in it["cards"])
        if it.get("alts"): p += "<details><summary>다른 제목 후보</summary>" + "".join(card({"t": f"제목 후보 {k}", "text": t}, ch["lang"]) for k, t in enumerate(it["alts"], 1)) + "</details>"
        if it.get("checks"): p += '<section class="c"><h3>업로드 체크</h3>' + "".join(f'<label><input type="checkbox" data-k="{it["id"]}{k}"><span>{e(x)}</span></label>' for k, x in enumerate(it["checks"])) + "</section>"
        panes += f'<div role="tabpanel" id="p-{e(it["id"])}"{"" if i == 0 else " hidden"}>{p}</div>'
    if ep.get("script"):  # 대본 탭(선택): 장마다 [목소리, 한국어, 원문] 줄 목록
        tabs += f'<button type="button" role="tab" aria-selected="false">대본<small>{e(ep.get("script_note", "전문"))}</small></button>'
        full = "\n\n".join("■ " + x["ja"] + "\n" + "\n".join((f"[{r[0]}] " if r[0] else "") + r[2] for r in x["rows"]) for x in ep["script"])
        t = "".join(f'<h2>{e(x["t"])}</h2><div class="wrap"><table class="scr">' + "".join(f'<tr><th>{e(r[0])}</th><td>{e(r[1])}</td><td lang="{ch["lang"]}">{e(r[2])}</td></tr>' for r in x["rows"]) + "</table></div>" for x in ep["script"])
        panes += f'<div role="tabpanel" id="p-T" hidden>{t}<h2>일본어 원문</h2>{card({"t": "대본 전문", "text": full}, ch["lang"])}</div>'
    if ep.get("prod"):  # 제작 정보 탭(선택): 배역, 규칙, 그림체 문구 등
        tabs += '<button type="button" role="tab" aria-selected="false">제작 정보<small>작업용</small></button>'
        panes += '<div role="tabpanel" id="p-P" hidden>' + "".join(card(c, "ko") for c in ep["prod"]) + "</div>"
    body = f'<p class="sub" style="margin-top:14px"><a href="./">{e(ch["name"])} 목록</a></p><h1>{ep["no"]}화 {e(ep["title"])}</h1><p class="sub">{e(ep["code"])}</p><div class="tabs" role="tablist">{tabs}</div>{panes}'
    return page(f'{ch["name"]} {ep["no"]}화 업로드 패키지', body, f"<script>const CODE={json.dumps(ep['code'] + '-')};{JS}</script>")
def index(ch, eps):
    b = f'<h1>{e(ch["name"])}</h1><p class="sub">{e(ch["desc"])}</p><p class="sub">{e(ch["schedule"])}</p>' + "".join(f'<p class="sub"><a href="{e(u)}">{e(t)}</a></p>' for t, u in ch["links"])
    b += "<h2>업로드 패키지</h2>"
    if eps:
        b += '<div class="wrap"><table><tr><th>공개</th><th>이야기</th><th>숏폼</th><th>진행</th></tr>'
        for ep in eps:
            u = e(ep["code"]) + ".html"; sh = "".join(f'<a class="d" href="{u}#{e(i["id"])}">{e(i["id"])} {day(i["date"])}</a><br>' for i in ep["items"][1:])
            b += f'<tr><td class="d">{day(ep["items"][0]["date"])}</td><td><a href="{u}">{ep["no"]}화 {e(ep["title"])}</a><small>{e(ep["code"])} · {e(ep["length"])}</small></td><td>{sh}</td><td>' + "".join(f'<span class="chip{" on" if s in ep["done"] else ""}">{e(s)}</span>' for s in ch["steps"]) + "</td></tr>"
        b += "</table></div>"
    else: b += '<div class="empty">아직 올린 편이 없어요. 첫 편의 업로드 패키지가 완성되면 여기에 올라와요.</div>'
    if ch["next"]: b += "<h2>다음 이야기 후보</h2><ul>" + "".join(f"<li>{e(x)}</li>" for x in ch["next"]) + "</ul>"
    if ch["files"]: b += "<h2>파일 위치</h2><dl>" + "".join(f"<div><dt>{e(a)}</dt><dd>{e(x)}</dd></div>" for a, x in ch["files"]) + "</dl>"
    return page(ch["name"] + " 업로드 관리", b)
for c in CHANNELS:
    d = ROOT / "docs" / c; ch = json.loads((d / "data/channel.json").read_text(encoding="utf-8"))
    eps = sorted((json.loads(f.read_text(encoding="utf-8")) for f in (d / "data").glob("*.json") if f.name != "channel.json"), key=lambda x: -x["no"])
    for ep in eps: (d / (ep["code"] + ".html")).write_text(episode(ch, ep), encoding="utf-8")
    (d / "index.html").write_text(index(ch, eps), encoding="utf-8"); print(c, len(eps), "편")
