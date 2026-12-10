#!/usr/bin/env python3
"""Build a partner pitch page: how Wrapid launches every new owner a platform or franchisor signs.

Usage: python3 _system/partner.py _system/partners/<slug>.json
Writes <slug>/index.html.
"""
import html, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


def e(s):
    return html.escape(str(s), quote=True)


EXTRA_CSS = """
.kit{display:grid;grid-template-columns:repeat(3,1fr);gap:1px;background:var(--line);border:1px solid var(--line);border-radius:16px;overflow:hidden;margin-top:28px}
.kit div{background:var(--white);padding:22px}
.kit b{display:block;font-family:var(--display);font-weight:400;font-size:21px;margin-bottom:6px}
.kit span{font-size:15px;color:var(--ink-soft)}
.flow{list-style:none;padding:0;margin:28px 0 0;display:grid;grid-template-columns:repeat(4,1fr);gap:18px;counter-reset:f}
.flow li{position:relative;padding-top:46px;font-size:15px;color:var(--ink-soft)}
.flow li::before{counter-increment:f;content:counter(f);position:absolute;top:0;left:0;width:34px;height:34px;border-radius:50%;background:var(--ink);color:#fff;display:grid;place-items:center;font:600 15px var(--body)}
.flow li::after{content:"";position:absolute;top:17px;left:44px;right:-10px;height:2px;background:var(--line)}
.flow li:last-child::after{display:none}
.flow b{display:block;color:var(--ink);font-weight:600;margin-bottom:4px}
.gains{display:grid;grid-template-columns:repeat(2,1fr);gap:18px;margin-top:24px}
.gains div{border-top:2px solid var(--ink);padding-top:12px}
.gains b{display:block;font-weight:600;margin-bottom:4px}
.gains span{color:var(--ink-soft);font-size:15px}
.sample-label{display:inline-block;background:var(--mauve-soft);color:var(--mauve);font:600 13px var(--body);border-radius:999px;padding:5px 12px;margin-bottom:12px}
.store{background:#fff;border:1px solid var(--line);border-radius:18px;overflow:hidden;box-shadow:0 30px 60px -30px rgba(24,35,47,.35)}
.store-head{display:flex;justify-content:space-between;align-items:center;padding:14px 18px;border-bottom:1px solid var(--line)}
.store-head b{font-family:var(--display);font-size:22px;font-weight:400;letter-spacing:.02em}
.cart-btn{border:1px solid var(--ink);background:#fff;border-radius:999px;padding:7px 14px;font:600 13px var(--body);cursor:pointer}
.store-hero{padding:22px 18px;background:linear-gradient(120deg,#F6EDEF,#EEF3F1)}
.store-hero h4{font-family:var(--display);font-weight:400;font-size:26px;margin:0 0 6px}
.store-hero p{margin:0;color:var(--ink-soft);font-size:14px}
.products{display:grid;grid-template-columns:repeat(2,1fr);gap:12px;padding:16px}
.prod{border:1px solid var(--line);border-radius:12px;padding:12px}
.swatch{height:84px;border-radius:8px;margin-bottom:10px;position:relative;overflow:hidden}
.swatch::after{content:"";position:absolute;left:50%;top:14px;width:26px;height:58px;margin-left:-13px;border-radius:8px 8px 6px 6px;background:rgba(255,255,255,.75);box-shadow:0 0 0 2px rgba(255,255,255,.4)}
.prod b{display:block;font-size:14px}
.prod span{font-size:13px;color:var(--ink-soft)}
.prod button{margin-top:8px;width:100%;border:0;border-radius:999px;background:var(--ink);color:#fff;padding:8px;font:600 13px var(--body);cursor:pointer}
.store-note{padding:0 16px 16px;font-size:13px;color:var(--ink-soft)}
.checkout{display:none;padding:18px}
.checkout h4{font-family:var(--display);font-weight:400;font-size:24px;margin:0 0 8px}
@media (max-width:860px){.kit,.flow,.gains{grid-template-columns:1fr}.flow li::after{display:none}}
"""

STORE_JS = """
(function(){
  var count=0,btn=document.getElementById('cartBtn');if(!btn)return;
  [].forEach.call(document.querySelectorAll('.prod button'),function(b){b.onclick=function(){count++;btn.textContent='Bag ('+count+')';b.textContent='Added';setTimeout(function(){b.textContent='Add to bag'},1200)}});
  btn.onclick=function(){if(!count){btn.textContent='Bag is empty';setTimeout(function(){btn.textContent='Bag (0)'},1200);return}document.getElementById('prodGrid').style.display='none';document.getElementById('storeNote').style.display='none';document.getElementById('checkout').style.display='block'};
  document.getElementById('backShop').onclick=function(){count=0;btn.textContent='Bag (0)';document.getElementById('prodGrid').style.display='';document.getElementById('storeNote').style.display='';document.getElementById('checkout').style.display='none'};
})();
"""


def build(c):
    css = "".join(open(os.path.join(HERE, f)).read() for f in ("base.css", "extra.css", "tour.css")) + EXTRA_CSS
    P = c["partner"]
    out = []
    w = out.append
    w(f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex, nofollow">
<title>{e(c["title"])}</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/bodoni-moda@5/400.css"><link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/bodoni-moda@5/400-italic.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/figtree@5/400.css"><link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/figtree@5/500.css"><link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/figtree@5/600.css">
<style>{css}</style></head><body>
<div class="notice" role="note"><strong>Partnership concept</strong> prepared by <a href="https://wrapid-pilots.vercel.app/" style="color:inherit">Wrapid Solutions</a> for {e(P)}. The sample below uses made-up details and sends no data anywhere.</div>
<header class="hero"><div class="wrap">
<p class="practice"><b>Wrapid Solutions</b>, a proposal for {e(P)}</p>
<h1 data-tour="headline">{e(c["headline"])}</h1>
<p class="lede" data-tour="lede">{e(c["lede"])}</p>
</div></header><main>
<section class="figures"><div class="wrap">
<h2 data-tour="kit-title">{e(c["kit_title"])}</h2><p class="intro">{e(c["kit_intro"])}</p>
<div class="kit" data-tour="kit">''')
    for a, b in c["kit"]:
        w(f"<div><b>{e(a)}</b><span>{e(b)}</span></div>")
    w('</div></div></section>')
    w(f'<section class="figures"><div class="wrap"><h2>How it works</h2><p class="intro">{e(c["flow_intro"])}</p><ol class="flow" data-tour="flow">')
    for a, b in c["flow"]:
        w(f"<li><b>{e(a)}</b>{e(b)}</li>")
    w("</ol></div></section>")

    s = c["sample"]
    w(f'<section class="demo"><div class="wrap demo-grid"><div data-tour="sample"><span class="sample-label">Sample launch</span><h2>{e(s["title"])}</h2>' + "".join(f"<p>{e(p)}</p>" for p in s["paras"]) + "</div>")
    kind = s["kind"]
    if kind == "assistant":
        w(f'''<div class="phone" data-tour="sample-widget" aria-label="Chat assistant demo"><div class="phone-head"><div class="avatar" aria-hidden="true">{e(s["bot_name"][0])}</div><div><b>{e(s["bot_name"])}</b><small>Replies instantly, day or night</small></div></div>
<div class="msgs" id="msgs" aria-live="polite"></div><div class="chips" id="chips"></div>
<form class="composer" id="composer"><label for="chatIn" style="position:absolute;left:-9999px">Type a question</label><input id="chatIn" autocomplete="off" placeholder="Ask a question or book"><button class="btn" type="submit">Send</button></form></div>''')
    elif kind == "store":
        prods = "".join(f'<div class="prod"><div class="swatch" style="background:{e(col)}"></div><b>{e(n)}</b><span>{e(d)}</span><button type="button">Add to bag</button></div>' for n, d, col in s["products"])
        w(f'''<div class="store" data-tour="sample-widget" aria-label="Sample store"><div class="store-head"><b>{e(s["brand"])}</b><button class="cart-btn" id="cartBtn" type="button">Bag (0)</button></div>
<div class="store-hero"><h4>{e(s["tagline"])}</h4><p>{e(s["sub"])}</p></div><div class="products" id="prodGrid">{prods}</div>
<p class="store-note" id="storeNote">Sample brand and products for illustration. Add something to the bag, then open the bag.</p>
<div class="checkout" id="checkout"><h4>Order confirmed</h4><p style="color:var(--ink-soft)">The order goes straight to the supplier, who prints the brand’s label and ships it. The customer gets a confirmation email, a shipping text, and a reorder reminder before they run out.</p><button class="btn" id="backShop" type="button">Back to the shop</button></div></div>''')
    w("</div></section>")

    if c.get("sample2"):
        s2 = c["sample2"]
        w(f'<section class="demo"><div class="wrap demo-grid"><div data-tour="sample2"><span class="sample-label">Sample automation</span><h2>{e(s2["title"])}</h2>' + "".join(f"<p>{e(p)}</p>" for p in s2["paras"]) + "</div>")
        if s2["kind"] == "booking":
            opts = "".join(f"<option>{e(x)}</option>" for x in s2["options"])
            w(f'''<div class="booker" id="booking" data-tour="sample2-widget" aria-label="Booking demo"><div id="bookForm"><label for="proc">{e(s2.get("for_label","Appointment for"))}</label><select id="proc">{opts}</select>
<label id="dayLabel">Choose a day</label><div class="days" id="days" role="group" aria-labelledby="dayLabel"></div><label id="slotLabel">Choose a time</label><div class="slots" id="slots" role="group" aria-labelledby="slotLabel"></div>
<div class="row2"><div><label for="bName">Name</label><input id="bName" placeholder="Your name"></div><div><label for="bPhone">Mobile</label><input id="bPhone" placeholder="(555) 555 0123"></div></div>
<button class="btn alt" id="bookBtn" type="button" disabled>{e(s2.get("button","Book"))}</button></div>
<div class="confirm" id="confirm" aria-live="polite"><h3>{e(s2.get("done","Booked"))}</h3><p id="confirmText"></p><ol><li>A text confirmation goes out straight away.</li><li>The booking appears in the calendar.</li><li>A reminder is sent 24 hours before.</li></ol><p style="margin-top:14px"><button class="btn" id="resetBook" type="button">Book another</button></p></div></div>''')
        elif s2["kind"] == "sms":
            w(f'''<div class="sms" data-tour="sample2-widget" aria-label="Text message demo"><p class="sms-top">{e(s2["when"])}</p><div class="call"><span><b>{e(s2["from"])}</b><br>{e(s2["from_line"])}</span><span class="missed">{e(s2["event"])}</span></div>
<div class="bubble show" id="b1">{e(s2["sms1"])}</div><div class="bubble show" id="b2">{e(s2["sms2"])}</div><div class="bubble reply show" id="b3">{e(s2["reply"])}</div>
<div class="sms-actions"><button class="btn alt" id="simCall" type="button">Replay</button></div></div>''')
        w("</div></section>")

    w(f'<section class="figures"><div class="wrap"><h2>What {e(P)} gets</h2><div class="gains" data-tour="gains">')
    for a, b in c["gains"]:
        w(f"<div><b>{e(a)}</b><span>{e(b)}</span></div>")
    w("</div></div></section>")
    terms = "".join(f"<li><b>{e(a)}</b><span>{e(b)}</span></li>" for a, b in c["terms"])
    w(f'<section class="offer" data-tour="offer"><div class="wrap offer-grid"><div><h2>{e(c["offer_title"])}</h2><p style="color:var(--ink-soft);max-width:46ch">{e(c["offer_intro"])}</p><div class="cta-row"><a class="btn" href="https://calendly.com/jubileenelson/30min" target="_blank" rel="noopener">Book a 20 minute call</a></div></div><ul class="terms">{terms}</ul></div></section></main>')
    src = "".join(f'<li><a href="{e(u)}">{e(t)}</a></li>' for t, u in c.get("sources", []))
    w(f'<footer><div class="wrap">Partnership concept by Wrapid Solutions, hello@wrapidsolutions.co.uk. The sample business, products and messages are made up for illustration.{"<ol>" + src + "</ol>" if src else ""}</div></footer>')

    js_cfg = {"hours": None, "slot_hours": c.get("slot_hours"), "calc": {}, "values": None, "values_max": None, "demos": [],
              "chat": s.get("chat") if kind == "assistant" else None}
    w(f'<script id="cfg" type="application/json">{json.dumps(js_cfg).replace("</", "<\\/")}</script>')
    w(f'<script id="tour" type="application/json">{json.dumps(c["tour"]).replace("</", "<\\/")}</script>')
    w("<script>" + open(os.path.join(HERE, "pilot.js")).read() + "</script>")
    w("<script>" + STORE_JS + "</script>")
    w("<script>" + open(os.path.join(HERE, "tour.js")).read() + "</script></body></html>")
    return "\n".join(out)


if __name__ == "__main__":
    for path in sys.argv[1:]:
        c = json.load(open(path))
        d = os.path.join(ROOT, c["slug"])
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w").write(build(c))
        print("built", c["slug"])
