#!/usr/bin/env python3
"""Build a Wrapid pilot page from a config file.

Usage: python3 _system/build.py _system/configs/<slug>.json
Writes <slug>/index.html at the repo root.
"""
BOOKING = "https://calendly.com/jubileenelson/30min"
LANDING = "https://wrapid-pilots.vercel.app/"
import html, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

SOURCES = {
    "zocdoc": ("Zocdoc, patient booking data (after-hours bookings, 5pm to 9am)", "https://www.zocdoc.com/business/?p=2965"),
    "medecon": ("Medical Economics, “The calls your practice isn’t answering”, October 2026 (estimate by Patient Prism)", "https://www.medicaleconomics.com/view/the-calls-your-practice-isn-t-answering-with-amol-nirgudkar-of-patient-prism"),
    "realself": ("Modern Aesthetics, May/June 2017, citing RealSelf data", "https://modernaesthetics.com/articles/2017-may-june/meeting-the-insane-unrealistic-beautiful-expectations-of-the-uberized-consumer"),
    "hbr": ("Summary of Harvard Business Review lead response research", "https://www.retellai.com/blog/speed-to-lead"),
    "aafp": ("Family Practice Management (AAFP), on new patient callers", "https://www.aafp.org/fpm/2005/0500/p49"),
    "solutionreach": ("Solutionreach, missed calls cost guide (staff time per call)", "https://www.solutionreach.com/guide/resources-missed-calls-cost-guide"),
    "onet": ("O*NET, national wages for medical secretaries and administrative assistants", "https://www.onetonline.org/link/localwages/43-6013.00"),
    "asps24": ("ASPS 2024 Procedural Statistics, average surgeon/physician fees", "https://www.plasticsurgery.org/documents/news/statistics/2024/cosmetic-procedures-average-cost-2024.pdf"),
    "asps23": ("ASPS 2023 Procedural Statistics, average surgeon/physician fees", "https://plasticsurgery.org/Documents/News/Statistics/2023/cosmetic-procedures-average-cost-2023.pdf"),
}

FACTS = {
    "zocdoc": ("48%", "of online medical appointments are booked between 5pm and 9am, when most offices are closed.", "Zocdoc booking data"),
    "medecon": ("25 to 30%", "of calls to healthcare offices are estimated to go unanswered, even during business hours.", "Medical Economics, 2026"),
    "realself": ("28 hrs", "was the typical practice’s reply time to an emailed enquiry. Only 6% of aesthetic practices replied within 5 minutes.", "RealSelf data, Modern Aesthetics, 2017"),
    "hbr": ("7&times;", "more likely to qualify a lead when contacted within an hour, compared with waiting one more hour.", "Harvard Business Review research"),
}

DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]


def e(s):
    return html.escape(str(s), quote=True)


class Refs:
    def __init__(self, extra):
        self.order, self.extra = [], extra

    def sup(self, key):
        if key not in self.order:
            self.order.append(key)
        return f'<sup><a href="#s-{key}">{self.order.index(key) + 1}</a></sup>'

    def lookup(self, key):
        return self.extra.get(key) or SOURCES[key]


def hours_total(hours):
    t = 0
    for d in DAYS:
        for a, b in hours.get(d, []):
            t += b - a
    return t


def fmt_h(h):
    hh, mm = int(h), int(round((h - int(h)) * 60))
    ap = "am" if hh < 12 else "pm"
    hh = hh - 12 if hh > 12 else hh
    return f"{hh}{':%02d' % mm if mm else ''}{ap}"


FACT_PLAIN = {
    "zocdoc": "48% means almost half of people who book a medical appointment online do it in the evening or overnight, between 5pm and 9am.",
    "medecon": "25 to 30% means roughly one in four calls to healthcare offices is never answered, even during opening hours.",
    "realself": "28 hours is how long a typical practice took to reply to an online enquiry, while only 6 in every 100 replied within five minutes.",
    "hbr": "7 times means a business that replies within the hour is far more likely to win that customer than one that waits even an hour longer.",
}


def low(t):
    return t[0].lower() + t[1:] if t else t


def tour_cfg(cfg):
    name = cfg["name"]
    W = cfg.get("words", {})
    client = W.get("client", "client")
    clients = W.get("clients", client + "s")
    biz = W.get("business", "business")
    rivals = W.get("rivals", "businesses")
    value = W.get("value", "treatment")
    t = cfg.get("tour", {})
    calc = cfg["calc"]
    L, O = calc["labels"], calc["outputs"]
    st = []

    def add(i, label, title, text, at=0):
        st.append({"id": i, "label": label, "title": title, "text": t.get(i, text), "at": at})

    add("headline", "What we found", "What we found", t.get("hero", f"We studied {name}’s website and found where new {clients} are likely slipping away. This page shows what that may be costing, and simple fixes that work alongside what you already have."))
    hours = cfg.get("hours")
    if hours and cfg.get("show_week", True):
        oh = hours_total(hours)
        add("week", "Your week", "Your week at a glance", f"This chart is a calendar of one full week. Each row is a day, with Monday at the top, and each small block is one hour, from midnight on the left to midnight on the right. Green blocks are the hours your front desk is open. Grey blocks are the hours you are closed. You are open {oh:g} of the 168 hours in a week, so for most of the week nobody is there to answer a new {client}.", 0.15)
    add("money", "Monthly cost", "What this may be costing", f"This is our estimate of how much {value} revenue may be going to other {rivals} each month because of these gaps: about {{#hRev}}. It is an estimate, not a fact about your {biz}. Further down the page you can change the numbers it is based on, and this figure updates straight away.")
    facts = cfg.get("facts", [])
    if facts:
        add("facts", "The research", "Why this matters", "These figures come from published industry research, and every source is listed at the bottom of the page. " + " ".join(FACT_PLAIN[k] for k in facts) + " In short, people want quick answers and easy booking, often outside office hours.")
    add("calc-in", "Your numbers", "The numbers behind the estimate", f"These sliders are the assumptions the estimate is built on. Each one is a simple question about your {biz}, for example: {low(L['calls'])}. We started with cautious numbers. If you know your real figures, drag the sliders to match, and every dollar figure on this page updates instantly.")
    out = f"With the numbers as they are set now: about {{#rMissed}} {O['missed']} each month, and about {{#rLostC}} {O['lost']}. At your average {value} value, that is roughly {{#rRev}} a month, or {{#rYear}} over a year."
    if calc.get("show_staff", True):
        out += " Your team also spends about {#rHours} hours a month calling people back, which costs around {#rStaff} in staff time."
    add("calc-out", "The result", "What the estimate means", out, 0.1)
    vals = cfg.get("values")
    if vals:
        add("values", "Value of one " + client, f"What one {client} can be worth", t.get("values", f"This list shows what services you offer typically cost, so you can see what a single {client} is worth to your {biz}. Winning back even one or two {clients} a month makes a real difference to your revenue."))
    for n, d in enumerate(cfg["demos"], 1):
        k = d["type"]
        cost = f" We estimate this is costing about {{#d{n}}} a month." if d.get("cost") else ""
        today = f"This box describes what happens today: {d['today']}{cost}"
        if k == "redesign":
            add(f"d{n}", "Website", d["title"], f"This part is about your website itself: a refreshed homepage that keeps your story and services, but makes it obvious how to call or book from any phone.")
            if d.get("fixes"):
                add(f"d{n}-fixes", "Issues found", "What we found on your current site", "These are the specific issues we found on your current website. Each one is small, but together they can make visitors give up, or make the site look older than your business really is. All of them are quick to fix.")
            add(f"d{n}-today", "Today", "What happens today", today)
            add(f"d{n}-widget", "Homepage preview", "Preview of your new homepage", "This is a preview of how your homepage could look. The Call and Book buttons work, so try them on your phone. Everything uses your own name, services, hours and contact details.", 0.45)
        elif k == "assistant":
            add(f"d{n}", "Chat assistant", d["title"], f"This is a chat assistant that sits in the corner of your website. It answers common questions instantly, day or night, using your own services, hours and location, and helps people book. It never gives medical advice: those questions go straight to your team.")
            add(f"d{n}-today", "Today", "What happens today", today)
            add(f"d{n}-widget", "Try the chat", "Try it yourself", f"This is a working demo. Type a question, or tap one of the suggestions, the way a {client} would at 10pm. Notice how it answers in seconds and points them towards booking.", 0.45)
        elif k == "booking":
            add(f"d{n}", "Online booking", d["title"], f"This replaces a request form with real online booking. Your {client} picks a service, a day and a time from your calendar, and gets a confirmation text straight away. Your team does not need to call anyone back to arrange it.")
            add(f"d{n}-today", "Today", "What happens today", today)
            add(f"d{n}-widget", "Try booking", "Try booking an appointment", f"Choose a service, a day and a time, add a name, then press the button to see the confirmation your {client} would get. Greyed out times are already taken.", 0.45)
        elif k == "missed":
            add(f"d{n}", "Missed calls", d["title"], "When a call goes unanswered, because your team is busy, at lunch or after hours, the caller automatically gets a friendly text within seconds with a link to book. The timeline shows what happens next, including a gentle reminder a few days later.")
            add(f"d{n}-today", "Today", "What happens today", today)
            add(f"d{n}-widget", "The text message", "What the caller receives", f"This shows the text a caller would receive on their phone. Press Replay to watch it arrive. Callers who would have hung up and tried another {biz} now have an easy way to book with you.", 0.45)
    add("offer", "Next step", "What happens next", t.get("offer", "We would start small: a fixed scope pilot that adds these improvements on top of what you already have, live in about a week, and you can switch it off at any time. Nothing changes until you approve it. The next step is a short 15 minute video call where we walk you through this page using your real numbers."))
    intro = t.get("intro", f"This is a working concept we built for {name}. As you scroll, I’ll explain each part of the page in plain language, including what the numbers mean. You can also press Next to move through it step by step.")
    return {"intro": {"title": f"Welcome, {name}", "text": intro}, "steps": st}


def build(cfg):
    R = Refs({k: tuple(v) for k, v in cfg.get("extra_sources", {}).items()})
    name = cfg["name"]
    out = []
    w = out.append
    css = open(os.path.join(HERE, "base.css")).read() + open(os.path.join(HERE, "extra.css")).read() + open(os.path.join(HERE, "tour.css")).read()
    w(f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>Revenue Leak Report for {e(name)}</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/bodoni-moda@5/400.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/bodoni-moda@5/400-italic.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/figtree@5/400.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/figtree@5/500.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/figtree@5/600.css">
<style>{css}</style>
</head>
<body>
<div class="notice" role="note"><strong>Revenue Leak Report</strong> prepared by <a href="{LANDING}" style="color:inherit">Wrapid Solutions</a> for {e(name)}. This is a working preview, not your live site, and nothing here sends data anywhere.</div>
<header class="hero"><div class="wrap">
<p class="practice"><b>{e(name)}</b>, {e(cfg["address_short"])}</p>
<h1 data-tour="headline">{e(cfg["headline"])}</h1>
<p class="lede">{e(cfg["lede"])}</p>
''')
    hours = cfg.get("hours")
    money = f'<p class="money" data-tour="money"><b id="hRev"></b><span>{e(cfg.get("money_text", "a month that could be going to competitors, using conservative industry figures."))} <a href="#h-figures">See how it’s worked out</a>, or enter your own numbers.</span></p>'
    if hours and cfg.get("show_week", True):
        open_h = hours_total(hours)
        w(f'''<div class="week" data-tour="week" aria-label="Weekly opening hours chart">
<p class="week-stat">Your front desk is open <em>{open_h:g}</em> of the 168 hours in a week.</p>
<div class="week-grid" id="weekGrid"></div>
<div class="week-grid" aria-hidden="true"><span></span><div class="axis"><span>12am</span><span>6am</span><span>12pm</span><span>6pm</span></div></div>
<div class="week-key"><span class="k-open">Open: {e(cfg["hours_text"])}</span><span>Closed: {168 - open_h:g} hours, including every evening{" and weekend" if not hours.get("Sat") and not hours.get("Sun") else ""}</span></div>
{money}
</div>''')
    else:
        w(f'<div class="week">{money}</div>')
    w("</div></header>\n<main>\n")

    # Figures
    calc = cfg["calc"]
    w('<section class="figures" aria-labelledby="h-figures"><div class="wrap">')
    w(f'<h2 id="h-figures">{e(cfg.get("figures_title", "What the gaps are likely costing"))}</h2>')
    w(f'<p class="intro">{e(cfg.get("figures_intro", "These figures come from published research, not from your business. The calculator starts from conservative assumptions, so replace them with your own numbers to see your real picture."))}</p>')
    facts = cfg.get("facts", [])
    if facts:
        w('<div class="facts" data-tour="facts">')
        for k in facts:
            num, txt, label = FACTS[k]
            w(f'<div class="fact"><p class="num">{num}</p><p>{e(txt)}</p><p class="src">{e(label)}{R.sup(k)}</p></div>')
        w("</div>")
    L = calc["labels"]
    w('<div class="calc" aria-labelledby="h-calc"><div class="calc-in" data-tour="calc-in"><h3 id="h-calc">Your numbers</h3><p class="sub">Move the sliders to match your business. Nothing is saved or sent.</p>')
    sliders = [
        ("cCalls", "oCalls", L["calls"], 0, calc.get("calls_max", 150), 1, calc["calls"], calc.get("calls_note")),
        ("cMiss", "oMiss", L["miss"], 0, 100, 1, calc["miss"], calc.get("miss_note")),
        ("cForms", "oForms", L["forms"], 0, calc.get("forms_max", 80), 1, calc["forms"], calc.get("forms_note")),
        ("cLost", "oLost", L["lost"], 0, 90, 5, calc["lost"], calc.get("lost_note")),
        ("cConv", "oConv", L["conv"], 5, 100, 5, calc["conv"], calc.get("conv_note")),
        ("cVal", "oVal", L["val"], calc.get("val_min", 50), calc.get("val_max", 15000), calc.get("val_step", 50), calc["val"], calc.get("val_note")),
    ]
    if calc.get("show_staff", True):
        sliders.append(("cWage", "oWage", "Front desk cost per hour", 15, 40, 1, calc.get("wage", 22), "US median for medical secretaries and administrative assistants is about $22 an hour." + "[[onet]]"))
    def refs(text):
        t = e(text)
        for k in list(SOURCES) + list(cfg.get("extra_sources", {})):
            if f"[[{k}]]" in t:
                t = t.replace(f"[[{k}]]", R.sup(k))
        return t

    for sid, oid, label, mn, mx, st, val, note in sliders:
        nt = f"<small>{refs(note)}</small>" if note else ""
        w(f'<div class="field"><label for="{sid}">{e(label)} <output id="{oid}"></output></label><input type="range" id="{sid}" min="{mn}" max="{mx}" step="{st}" value="{val}">{nt}</div>')
    w(f'</div><div class="calc-out" data-tour="calc-out" aria-live="polite"><h3>What slips away each month</h3><div class="out-grid">')
    O = calc["outputs"]
    w(f'<div class="out"><b class="big" id="rMissed"></b><span>{e(O["missed"])}</span></div>')
    w(f'<div class="out"><b class="big" id="rLostC"></b><span>{e(O["lost"])}</span></div>')
    w(f'<div class="out"><b class="big hl" id="rRev"></b><span>{e(O["rev"])}</span></div>')
    w('<div class="out"><b class="big" id="rYear"></b><span>at risk over a year</span></div>')
    if calc.get("show_staff", True):
        w('<div class="out"><b class="big" id="rHours"></b><span>staff hours a month spent on callbacks</span></div>')
        w('<div class="out"><b class="big" id="rStaff"></b><span>in staff time a month spent on callbacks</span></div>')
    note = e(calc["method"])
    if calc.get("show_staff", True):
        note += " Callback time assumes two attempts of 4 minutes each, within the 3 to 5 minutes per call that industry guides report." + R.sup("solutionreach")
    w(f'</div><p class="calc-note">How this is worked out: {note} This is an estimate to start a conversation, not a forecast.</p></div></div>')
    vals = cfg.get("values")
    if vals:
        w(f'<div class="values" data-tour="values"><h3>{e(vals["title"])}</h3><p class="sub">{e(vals["intro"])}{R.sup(vals["source"])}</p><div id="vRows"></div></div>')
    w("</div></section>\n")

    # Demos
    for n, demo in enumerate(cfg["demos"], 1):
        kind = demo["type"]
        today = f'<div class="now" data-tour="d{n}-today"><b>Today:</b> {e(demo["today"])}'
        if demo.get("cost"):
            today += f'<span class="cost"><b id="d{n}"></b> {e(demo["cost_text"])}</span>'
        if demo.get("today_ref"):
            today += f'<span class="cost">{e(demo["today_ref"][0])}{R.sup(demo["today_ref"][1])}</span>'
        today += "</div>"
        intro = "".join(f"<p>{e(p)}</p>" for p in demo.get("paras", []))
        w(f'<section class="demo" aria-labelledby="h-d{n}"><div class="wrap demo-grid"><div data-tour="d{n}"><p class="step">{n}</p><h2 id="h-d{n}">{e(demo["title"])}</h2>{intro}')
        if kind == "redesign":
            if demo.get("fixes"):
                w(f'<ul class="fixes" data-tour="d{n}-fixes">' + "".join(f"<li>{x}</li>" for x in demo["fixes"]) + "</ul>")
            w(today + "</div>")
            rd = demo["rd"]
            st = f'--rd-accent:{rd.get("accent", "#8E5E6E")};--rd-bg:{rd.get("bg", "#FBF8F6")}'
            svc = "".join(f"<div><b>{e(a)}</b><span>{e(b)}</span></div>" for a, b in rd["services"])
            book = rd.get("book_url", "#")
            w(f'''<div class="browser" data-tour="d{n}-widget" aria-label="Homepage concept"><div class="browser-bar"><i></i><i></i><i></i><span>{e(rd["domain"])}</span></div>
<div class="rd" style="{st}"><div class="rd-nav"><span class="rd-logo">{e(rd.get("logo", name))}</span><span class="rd-actions"><a class="rd-btn" href="tel:{e(cfg["tel"])}">Call</a><a class="rd-btn solid" href="{e(book)}" target="_blank" rel="noopener">{e(rd.get("cta", "Book now"))}</a></span></div>
<div class="rd-hero"><h3>{e(rd["h"])}</h3><p>{e(rd["p"])}</p><a class="rd-btn solid" href="{e(book)}" target="_blank" rel="noopener">{e(rd.get("cta", "Book now"))}</a> <a class="rd-btn" href="tel:{e(cfg["tel"])}">{e(cfg["phone"])}</a>{f'<p class="rd-trust">{e(rd["trust"])}</p>' if rd.get("trust") else ""}</div>
<div class="rd-services">{svc}</div>
<div class="rd-info"><div><b>Hours</b>{e(rd.get("hours", cfg.get("hours_text", "")))}</div><div><b>Visit</b>{e(cfg["address"])}</div><div><b>Call</b><a href="tel:{e(cfg["tel"])}">{e(cfg["phone"])}</a></div></div></div></div>''')
        elif kind == "assistant":
            w(today + "</div>")
            w(f'''<div class="phone" data-tour="d{n}-widget" aria-label="Chat assistant demo"><div class="phone-head"><div class="avatar" aria-hidden="true">{e(name[0])}</div><div><b>{e(demo["bot_name"])}</b><small>Replies instantly, day or night</small></div></div>
<div class="msgs" id="msgs" aria-live="polite"></div><div class="chips" id="chips"></div>
<form class="composer" id="composer"><label for="chatIn" style="position:absolute;left:-9999px">Type a question</label><input id="chatIn" autocomplete="off" placeholder="Ask a question or book"><button class="btn" type="submit">Send</button></form></div>''')
        elif kind == "booking":
            w(today + "</div>")
            loc = ""
            if demo.get("locations"):
                loc = '<label for="bLoc">Location</label><select id="bLoc">' + "".join(f"<option>{e(x)}</option>" for x in demo["locations"]) + "</select>"
            opts = "".join(f"<option>{e(x)}</option>" for x in demo["options"])
            w(f'''<div class="booker" id="booking" data-tour="d{n}-widget" aria-label="Booking demo"><div id="bookForm">{loc}<label for="proc">{e(demo.get("for_label", "Consultation for"))}</label><select id="proc">{opts}</select>
<label id="dayLabel">Choose a day</label><div class="days" id="days" role="group" aria-labelledby="dayLabel"></div>
<label id="slotLabel">Choose a time</label><div class="slots" id="slots" role="group" aria-labelledby="slotLabel"></div>
<div class="row2"><div><label for="bName">Name</label><input id="bName" placeholder="Your name"></div><div><label for="bPhone">Mobile</label><input id="bPhone" placeholder="(512) 555 0123"></div></div>
<button class="btn alt" id="bookBtn" type="button" disabled>{e(demo.get("button", "Book consultation"))}</button></div>
<div class="confirm" id="confirm" aria-live="polite"><h3>{e(demo.get("done", "Consultation booked"))}</h3><p id="confirmText"></p><ol><li>A text confirmation goes out straight away.</li><li>The booking appears in your calendar.</li><li>A reminder text is sent 24 hours before.</li></ol><p style="margin-top:14px"><button class="btn" id="resetBook" type="button">Book another</button></p></div></div>''')
        elif kind == "missed":
            w('<ol class="timeline"><li><b>0 seconds</b>Call goes unanswered</li><li><b>30 seconds</b>Caller receives a text with a booking link</li><li><b>Next morning</b>Anyone who hasn’t booked appears on the call-back list</li><li><b>Day 3</b>A gentle follow-up text if they still haven’t booked</li></ol>')
            w(today + "</div>")
            w(f'''<div class="sms" data-tour="d{n}-widget" aria-label="Missed call text back demo"><p class="sms-top">{e(demo["when"])}</p><div class="call"><span><b>{e(demo.get("short", name))}</b><br>{e(cfg["phone"])}</span><span class="missed">Missed call</span></div>
<div class="bubble show" id="b1">{e(demo["sms1"])}</div><div class="bubble show" id="b2">{e(demo["sms2"])}</div><div class="bubble reply show" id="b3">{e(demo["reply"])}</div>
<div class="sms-actions"><button class="btn alt" id="simCall" type="button">Replay the missed call</button></div></div>''')
        w("</div></section>\n")

    # Offer
    of = cfg["offer"]
    terms = "".join(f"<li><b>{e(a)}</b><span>{e(b)}</span></li>" for a, b in of["terms"])
    extra = f'<p style="max-width:46ch;margin-top:18px">{of["value_html"]}</p>' if of.get("value_html") else ""
    loom = f'<a class="btn alt" href="{e(cfg["loom"])}" target="_blank" rel="noopener">Watch the 2 minute walkthrough</a>' if cfg.get("loom") else ""
    cta = f'<div class="cta-row"><a class="btn" href="{BOOKING}" target="_blank" rel="noopener">Book a 15 minute walkthrough</a>{loom}</div>'
    for k in list(SOURCES) + list(cfg.get("extra_sources", {})):
        if f"[[{k}]]" in extra:
            extra = extra.replace(f"[[{k}]]", R.sup(k))
    w(f'''<section class="offer" data-tour="offer" aria-labelledby="h-offer"><div class="wrap offer-grid"><div><h2 id="h-offer">{e(of.get("title", "Start with a 60 day founding client pilot"))}</h2><p style="color:var(--ink-soft);max-width:46ch">{e(of["intro"])}</p>{extra}{cta}</div><ul class="terms">{terms}</ul></div></section>
</main>''')
    src = "".join(f'<li id="s-{k}"><a href="{e(R.lookup(k)[1])}">{e(R.lookup(k)[0])}</a></li>' for k in R.order)
    w(f'<footer><div class="wrap">Revenue Leak Report by <a href="{LANDING}">Wrapid Solutions</a>, hello@wrapidsolutions.co.uk. Business details are taken from {e(cfg["domain"])}. Booking slots, messages and calculator defaults are examples only.<ol>{src}</ol></div></footer>')

    js_cfg = {
        "hours": hours if (hours and cfg.get("show_week", True)) else None,
        "slot_hours": cfg.get("slot_hours") or hours,
        "calc": {k: calc[k] for k in ("show_staff",) if k in calc},
        "values": vals["rows"] if vals else None,
        "values_max": max(r[2] for r in vals["rows"]) if vals else None,
        "demos": [{"type": d["type"], "cost": d.get("cost")} for d in cfg["demos"]],
        "chat": next((d["chat"] for d in cfg["demos"] if d["type"] == "assistant"), None),
    }
    data = json.dumps(js_cfg).replace("</", "<\\/")
    w(f'<script id="cfg" type="application/json">{data}</script>')
    w(f'<script id="tour" type="application/json">{json.dumps(tour_cfg(cfg)).replace("</", "<\\/")}</script>')
    w("<script>" + open(os.path.join(HERE, "pilot.js")).read() + "</script>")
    w("<script>" + open(os.path.join(HERE, "tour.js")).read() + "</script></body></html>")
    return "\n".join(out)


if __name__ == "__main__":
    for path in sys.argv[1:]:
        cfg = json.load(open(path))
        d = os.path.join(ROOT, cfg["slug"])
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w").write(build(cfg))
        print("built", cfg["slug"])
