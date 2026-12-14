"""Builds concept redesigns of a prospect's own website.
Each config in configs/<slug>.json holds the prospect's brand tokens (taken from their live site),
their real navigation and section structure, and the new parts we add (marked data-new).
A 'What's new' toggle outlines every added part so the prospect sees exactly what changed."""
import json,os,glob,html
D=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(os.path.dirname(D))
BOOK="https://calendly.com/jubileenelson/30min"
import re
_dc=open(os.path.join(os.path.dirname(D),"demo","demo.css")).read()
_dc=re.sub(r":root\{.*?\}","",_dc,count=1,flags=re.S).replace("var(--soft)","var(--muted)").replace("var(--white)","var(--card)").replace("var(--porcelain)","var(--alt)").replace("var(--mauve-soft)","var(--alt)").replace("var(--sage-soft)","var(--alt)").replace("var(--mauve)","var(--p)").replace("var(--sage)","var(--p)").replace("var(--display)","var(--hf)").replace("var(--body)","var(--bf)")
COMPAT=_dc
def page(c):
    b=c["brand"];fonts="".join(f'<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/{f}/index.css">' for f in b["fontsource"])
    nav="".join(f'<a href="#">{html.escape(n)}</a>' for n in c["nav"])
    news=json.dumps(c["changes"])
    return f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow">
<title>{html.escape(c["name"])} website redesign concept by Wrapid Solutions</title>{fonts}
<style>{COMPAT}</style>
<style>
:root{{--p:{b["primary"]};--bg:{b["bg"]};--ink:{b["ink"]};--soft:{b["soft"]};--alt:{b.get("alt",b["soft"])};--hf:{b["head_font"]};--bf:{b["body_font"]};--r:{b.get("radius","999px")};--btnink:{b.get("btnink","#fff")};--card:{"#1D1D1D" if b.get("dark") else "#fff"};--muted:color-mix(in srgb,var(--ink) 68%,transparent);--line:color-mix(in srgb,var(--ink) 18%,transparent)}}
h1,h2,h3{{font-weight:{b.get("hw","700")}}}
*{{box-sizing:border-box}}body{{margin:0;font:16px/1.6 var(--bf);color:var(--ink);background:var(--bg)}}a{{color:inherit}}
.wb{{position:sticky;top:0;z-index:50;background:#111;color:#fff;font:13px/1.4 system-ui,sans-serif;padding:9px 16px;display:flex;gap:12px;align-items:center;justify-content:space-between;flex-wrap:wrap}}
.wb b{{font-weight:600}}.wb button{{font:600 13px system-ui;border:0;border-radius:6px;padding:7px 12px;cursor:pointer;background:#fff;color:#111}}.wb a{{color:#fff}}
.wrap{{max-width:1120px;margin:0 auto;padding:0 24px}}
header.site{{background:var(--bg);border-bottom:1px solid rgba(0,0,0,.06)}}header.site .wrap{{display:flex;align-items:center;justify-content:space-between;gap:20px;padding:18px 24px;flex-wrap:wrap}}
.logo{{font:700 24px var(--hf);color:var(--ink);text-decoration:none;display:flex;align-items:center;gap:8px}}.logo i{{width:30px;height:30px;border-radius:50%;background:var(--p);display:inline-block}}
nav.main{{display:flex;gap:22px;flex-wrap:wrap;font-size:15px}}nav.main a{{text-decoration:none}}
.btn{{display:inline-block;background:var(--p);color:var(--btnink);border:2px solid var(--p);border-radius:var(--r);padding:13px 26px;font:700 14px var(--bf);letter-spacing:{b.get("btn_track","0")};text-transform:{b.get("btn_case","none")};text-decoration:none;cursor:pointer}}
.btn.o,.btn.ghost{{background:transparent;color:var(--p)}}button.btn{{font-family:var(--bf)}}
h1,h2,h3{{font-family:var(--hf);line-height:1.2;margin:0 0 .5em}}h1{{font-size:clamp(32px,4.4vw,50px)}}h2{{font-size:clamp(26px,3vw,36px)}}
section{{padding:64px 0}}section.alt{{background:var(--alt)}}.lede{{font-size:19px;max-width:60ch}}
.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:22px}}.card{{background:var(--card);border-radius:16px;padding:24px;box-shadow:0 1px 0 rgba(0,0,0,.06)}}
.hero .wrap{{display:grid;grid-template-columns:1.1fr .9fr;gap:40px;align-items:center}}@media(max-width:820px){{.hero .wrap{{grid-template-columns:1fr}}}}
.mark{{background:linear-gradient(transparent 62%,color-mix(in srgb,var(--p) 35%,transparent) 62%)}}
footer.site{{background:var(--ink);color:#fff;padding:40px 0;font-size:14px}}
body.shownew [data-new]{{outline:3px dashed #1a7f5a;outline-offset:6px;position:relative}}
body.shownew [data-new]::before{{content:"New: " attr(data-new);position:absolute;top:-14px;left:8px;background:#1a7f5a;color:#fff;font:600 12px system-ui;padding:2px 8px;border-radius:4px;z-index:5;white-space:nowrap}}
#wr-chg{{display:none;position:fixed;right:16px;bottom:16px;max-width:340px;background:#fff;color:#111;border-radius:12px;box-shadow:0 10px 30px rgba(0,0,0,.2);padding:18px;font:14px/1.5 system-ui;z-index:60}}body.shownew #wr-chg{{display:block}}#wr-chg ol{{padding-left:18px;margin:8px 0 12px}}
input,select,textarea{{font:inherit;padding:11px 12px;border:1px solid var(--line);border-radius:10px;width:100%;background:#fff;color:#111}}label{{display:block;font-weight:600;font-size:14px;margin:12px 0 4px}}
{c.get("css","")}
</style></head><body>
<div class="wb" role="note"><span><b>Concept redesign</b> of {html.escape(c["site"])} by Wrapid Solutions. Not the official {html.escape(c["name"])} website. Sample data only.</span><span style="display:flex;gap:10px;align-items:center"><button id="wr-tg" aria-pressed="false">Show what's new</button><a href="{BOOK}" target="_blank" rel="noopener">Book a walkthrough</a></span></div>
<header class="site"><div class="wrap"><a class="logo" href="#"><i></i>{html.escape(c["name"])}</a><nav class="main" aria-label="Site">{nav}</nav><a class="btn" href="#" style="padding:10px 20px">{html.escape(c["header_cta"])}</a></div></header>
{c["body"]}
<footer class="site"><div class="wrap">{c.get("footer","")}<p style="opacity:.7;margin-top:18px">Concept by Wrapid Solutions, London EC2A 2BA. Prepared for {html.escape(c["name"])}.</p></div></footer>
<div id="wr-chg" aria-live="polite"><b>What's new in this redesign</b><ol id="wr-cl"></ol><a class="btn" style="font-size:13px;padding:9px 16px" href="{BOOK}" target="_blank" rel="noopener">Walk me through it</a></div>
<script>
const WRCH={news};document.getElementById("wr-cl").innerHTML=WRCH.map(x=>"<li>"+x+"</li>").join("");
const wrtg=document.getElementById("wr-tg");wrtg.onclick=()=>{{const on=document.body.classList.toggle("shownew");wrtg.setAttribute("aria-pressed",on);wrtg.textContent=on?"Hide what's new":"Show what's new"}};
</script><script>{c.get("js","")}
</script></body></html>'''
for f in sorted(glob.glob(f"{D}/configs/*.json")):
    c=json.load(open(f));out=f'{R}/{c["slug"]}';os.makedirs(out,exist_ok=True)
    open(f"{out}/index.html","w").write(page(c));print(c["slug"])
