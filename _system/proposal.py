#!/usr/bin/env python3
"""Build a plain-language proposal PDF for a Wrapid pilot.

Usage: python3 _system/proposal.py _system/configs/<slug>.json [...]
Writes <slug>/proposal.pdf next to the pilot page.
"""
import datetime, html, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from build import hours_total, SOURCES  # noqa: E402

BASE_URL = "https://wrapid-pilots.vercel.app"


def e(s):
    return html.escape(str(s), quote=True)


def strip(s):
    return re.sub(r"<[^>]+>", "", s)


def usd(n):
    return "${:,.0f}".format(n)


FEATURE = {
    "assistant": ("An assistant that answers questions day and night",
                  "A small chat window in the corner of your website. It answers the questions your team hears every day, using your own services, hours and location, and helps people book.",
                  "Fewer repeat questions by phone and email, and enquiries that arrive after hours are no longer left waiting.",
                  "Instant answers at any hour, and an easy way to book. Anything medical or unusual is passed to your team, never answered by the assistant."),
    "booking": ("Online booking that confirms straight away",
                "Your “Book” button lets people choose a service, a day and a time from your real calendar, instead of sending a request form.",
                "No more calling people back to arrange appointments. Bookings appear in your calendar, with automatic reminders.",
                "They book in under a minute and get a confirmation text straight away, then a reminder the day before."),
    "missed": ("A text message when a call is missed",
               "When nobody can answer the phone, the caller automatically gets a friendly text within seconds with a link to book.",
               "Every missed caller appears on a short list the next morning, so nobody slips through.",
               "Instead of voicemail, they get a quick, helpful reply and a simple way to book."),
    "redesign": ("A refreshed, mobile friendly homepage",
                 "Your homepage, rebuilt to keep your story and services but make it obvious how to call or book from any phone.",
                 "The small website issues we found are fixed, and you get a homepage that is easy to update.",
                 "A clear, modern first impression, with Call and Book buttons that always work."),
}


def estimate(cfg):
    c = cfg["calc"]
    wk = 4.33
    calls, miss, forms, lost, conv, val = c["calls"], c["miss"] / 100, c["forms"], c["lost"] / 100, c["conv"] / 100, c["val"]
    lostm = (calls * miss + forms) * lost * wk
    rev = lostm * conv * val
    hours = (calls * miss + forms) * 2 * 4 / 60 * wk
    return {"missed": calls * miss * wk, "lost": lostm, "rev": rev, "year": rev * 12, "hours": hours, "staff": hours * c.get("wage", 22)}


def page(cfg):
    name = cfg["name"]
    W = cfg.get("words", {})
    client, biz = W.get("client", "client"), W.get("business", "business")
    clients = W.get("clients", client + "s")
    medical = any(d["type"] == "assistant" and d.get("chat", {}).get("medical") for d in cfg["demos"]) and biz in ("practice",)
    est = estimate(cfg)
    c = cfg["calc"]
    L = c["labels"]
    url = f"{BASE_URL}/{cfg['slug']}"
    today = datetime.date.today().strftime("%-d %B %Y")
    feats = [d["type"] for d in cfg["demos"]]

    findings = []
    hours = cfg.get("hours")
    if hours and cfg.get("show_week", True):
        oh = hours_total(hours)
        findings.append(f"Your front desk is open {oh:g} of the 168 hours in a week ({cfg['hours_text']}). Outside those hours, nobody can answer a new {client}.")
    for d in cfg["demos"]:
        t = d["today"].rstrip(".")
        findings.append(t[0].upper() + t[1:] + ".")
        for f in d.get("fixes", []):
            findings.append(strip(f))
    # de-duplicate while keeping order
    seen, fl = set(), []
    for f in findings:
        if f not in seen:
            seen.add(f); fl.append(f)

    staff = c.get("show_staff", True)
    assumptions = [
        (L["calls"], c["calls"]), (L["miss"], f"{c['miss']}%"), (L["forms"], c["forms"]),
        (L["lost"], f"{c['lost']}%"), (L["conv"], f"{c['conv']}%"), (L["val"], usd(c["val"])),
    ]
    if staff:
        assumptions.append(("Front desk cost per hour", usd(c.get("wage", 22))))
    arows = "".join(f"<tr><td>{e(a)}</td><td>{e(b)}</td></tr>" for a, b in assumptions)

    props = ""
    for n, k in enumerate(feats, 1):
        title, what, team, them = FEATURE[k]
        props += f'''<div class="prop"><h3><span>{n}</span>{e(title)}</h3><p>{e(what)}</p>
<table class="two"><tr><th>For your team</th><th>For your {e(clients)}</th></tr><tr><td>{e(team)}</td><td>{e(them)}</td></tr></table></div>'''

    privacy = ("No. The pilot only uses names, phone numbers, email addresses and appointment times. It never asks about or stores medical information, and medical questions are always passed to your staff."
               if medical else "We only use the details needed to book and reply: names, contact details and appointment times.")
    faq = [
        ("Do I need a new website?", "No. Everything sits on top of your current website and systems." + (" The homepage refresh is optional and can follow later." if "redesign" in feats else "")),
        ("Will this replace my staff?", "No. Your team stays in charge. These tools cover the hours and moments when your team can’t answer, such as evenings, weekends, lunch and busy periods, and take repetitive tasks off their plate."),
        ("Is " + ("patient" if medical else "customer") + " information safe?", privacy),
        ("What if I don’t like it?", "Nothing goes live until you approve it, and each part can be switched off at any time."),
        ("How much does it cost?", "We agree a fixed price with you after the walkthrough, before any work starts, so there are no surprises. The pilot is deliberately small."),
        ("Do I need to be technical?", "Not at all. We set everything up. You only need to tell us your opening hours, services and common questions, and give us access to your calendar and website."),
    ]
    faqh = "".join(f"<div class='q'><b>{e(q)}</b><p>{e(a)}</p></div>" for q, a in faq)
    find_html = "".join(f"<li>{e(f)}</li>" for f in fl)
    staff_line = f"<p>Your team also spends about <b>{est['hours']:.0f} hours a month</b> calling people back, which costs around <b>{usd(est['staff'])}</b> in staff time.</p>" if staff else ""

    return f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Proposal for {e(name)}</title><style>
@page{{size:Letter;margin:18mm 18mm 20mm}}
body{{font-family:"DM Sans",sans-serif;color:#18232F;font-size:10.5pt;line-height:1.5;margin:0}}
h1,h2,h3{{font-family:"Crimson Text",Georgia,serif;font-weight:400;margin:0}}
h1{{font-size:30pt;line-height:1.1;margin:6pt 0 6pt}}
h2{{font-size:17pt;margin:20pt 0 6pt;padding-top:8pt;border-top:1px solid #CFD7DD}}
h3{{font-size:13pt;margin:0 0 4pt;display:flex;align-items:center;gap:8pt}}
h3 span{{display:inline-grid;place-items:center;width:18pt;height:18pt;border-radius:50%;background:#8E5E6E;color:#fff;font:600 9pt "DM Sans"}}
.top{{display:flex;justify-content:space-between;font-size:9pt;color:#4A5866}}
.sub{{font-size:12pt;color:#4A5866;margin:0 0 14pt}}
.box{{background:#EDF0F2;border-radius:8pt;padding:12pt 14pt;margin:10pt 0}}
.box ul{{margin:4pt 0 0;padding-left:16pt}}.box li{{margin-bottom:3pt}}
.big{{display:flex;gap:18pt;margin:10pt 0}}
.big div{{flex:1;border-top:2px solid #18232F;padding-top:6pt}}
.big b{{display:block;font-family:"Crimson Text",serif;font-size:24pt;font-weight:400;color:#8E5E6E;line-height:1.1}}
.big span{{font-size:9pt;color:#4A5866}}
ul.find{{padding-left:16pt;margin:4pt 0}}ul.find li{{margin-bottom:4pt}}
table{{border-collapse:collapse;width:100%;font-size:9.5pt}}
table.ass td{{border-bottom:1px solid #DDE3E8;padding:4pt 0}}table.ass td:last-child{{text-align:right;font-weight:600}}
.prop{{margin:10pt 0 12pt;break-inside:avoid}}
.prop p{{margin:0 0 6pt}}
table.two th{{text-align:left;font-size:8.5pt;color:#8E5E6E;font-weight:600;padding:0 8pt 2pt 0;width:50%}}
table.two td{{vertical-align:top;padding:0 10pt 0 0;color:#33414E}}
ol.steps{{padding-left:16pt;margin:4pt 0}}ol.steps li{{margin-bottom:5pt}}
.q{{margin-bottom:7pt;break-inside:avoid}}.q p{{margin:1pt 0 0;color:#33414E}}
.cta{{background:#18232F;color:#fff;border-radius:8pt;padding:14pt 16pt;margin-top:16pt;break-inside:avoid}}
.cta h2{{border:0;margin:0 0 4pt;padding:0;color:#fff}}.cta a{{color:#E8C9D2}}
.small{{font-size:8.5pt;color:#6B7884}}
a{{color:#8E5E6E}}
</style></head><body>
<div class="top"><span>Wrapid Solutions</span><span>{today}</span></div>
<h1>A proposal for {e(name)}</h1>
<p class="sub">How to stop losing new {e(clients)} outside office hours and between calls, explained in plain language.</p>

<div class="box"><b>In short</b><ul>
<li><b>What we found:</b> {e(fl[0])}</li>
<li><b>What it may be costing:</b> about {usd(est['rev'])} a month in {e(W.get('value','treatment'))} revenue, using cautious industry figures.</li>
<li><b>What we propose:</b> {e(", ".join(FEATURE[k][0].lower() for k in feats))}. These work alongside what you already have.</li>
<li><b>Next step:</b> a 15 minute video call to walk you through it with your real numbers.</li>
</ul></div>
<p>You can see and try everything described here on your own preview page: <a href="{url}">{url.replace("https://", "")}</a>. A guide on the page explains each part as you scroll.</p>

<h2>What we found</h2>
<p>We looked at your website and how new {e(clients)} reach you. Here is what stood out:</p>
<ul class="find">{find_html}</ul>
<p class="small">Some points, such as how quickly calls are answered, are based on your opening hours and published research, not on testing your phones.</p>

<h2>What it may be costing you</h2>
<p>When a new {e(client)} can’t get an answer or book straight away, many simply contact someone else. We estimated how often that may happen, using cautious assumptions:</p>
<div class="big"><div><b>{est['missed']:.0f}</b><span>{e(c['outputs']['missed'])} a month</span></div><div><b>{est['lost']:.0f}</b><span>{e(c['outputs']['lost'])} a month</span></div><div><b>{usd(est['rev'])}</b><span>{e(c['outputs']['rev'])}</span></div></div>
<p>Over a year, that is about <b>{usd(est['year'])}</b>.</p>{staff_line}
<table class="ass">{arows}</table>
<p class="small">This is an estimate to start a conversation, not a forecast. On your preview page you can change every one of these numbers and see the result update.</p>

<h2>What we propose</h2>
<p>A small pilot made of {len(feats)} simple additions. Each one works on top of your current website and systems, and you can start with just one.</p>
{props}

<h2>How it works</h2>
<ol class="steps">
<li><b>A 15 minute walkthrough.</b> We show you the preview page and agree what to start with and a fixed price.</li>
<li><b>We set everything up.</b> You send us your hours, services and common questions. We do the rest, usually within a week.</li>
<li><b>You review a test version.</b> Nothing goes live until you are happy with it.</li>
<li><b>It goes live.</b> We check in after the first two weeks to show you what it has handled, such as questions answered, bookings made and missed calls followed up.</li>
</ol>

<h2>Common questions</h2>
{faqh}

<div class="cta"><h2>Next step</h2><p>Reply to the email this proposal came with to book a 15 minute walkthrough at a time that suits you. In the meantime, try your preview page: <a href="{url}">{url.replace("https://", "")}</a></p></div>
<p class="small" style="margin-top:10pt">Figures on the preview page come from published sources, listed at the bottom of that page. Prepared by Wrapid Solutions, wrapidsolutions.co.uk.</p>
</body></html>'''


if __name__ == "__main__":
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch()
        for path in sys.argv[1:]:
            cfg = json.load(open(path))
            d = os.path.join(ROOT, cfg["slug"])
            os.makedirs(d, exist_ok=True)
            pg = b.new_page()
            pg.set_content(page(cfg), wait_until="load")
            pg.pdf(path=os.path.join(d, "proposal.pdf"), format="Letter", print_background=True, margin={"top": "18mm", "bottom": "20mm", "left": "18mm", "right": "18mm"})
            print("proposal", cfg["slug"])
        b.close()
