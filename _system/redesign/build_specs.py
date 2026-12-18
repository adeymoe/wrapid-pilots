import json,re,html,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),os.environ.get('SPEC','spec.py'))).read())
def esc(x):return html.escape(x)
for s in S:
    b=s["brand"];feat=open(s['featfile'] if s.get('featfile') else f'/tmp/feat_{s["feat"]}.html').read()
    m=re.search(r'<script>(.*)</script>',feat,re.S);js=m.group(1) if m else "";fh=re.sub(r'<script>.*</script>','',feat,flags=re.S)
    phone=s["visit"][1];
    hero=f'''<section class="hero"><div class="wrap"><div><h1>{esc(s["h1"])}</h1><p class="lede">{esc(s["sub"])}</p>
<p style="display:flex;gap:12px;flex-wrap:wrap"><a class="btn" href="#">{esc(s["cta"])}</a><a class="btn o" href="#feature" data-new="{esc(s.get("flabel","redesign"))}">{esc(s.get("ftitle","See what's new")) if len(s.get("ftitle",""))<34 else "Try it now"}</a></p></div>
<div class="card" style="border-top:6px solid var(--p)"><p style="font:700 20px var(--hf);margin:0 0 8px">{esc(s["name"])}</p><p style="margin:0 0 6px">{esc(s["visit"][0])}</p>{f"<p style='margin:0 0 6px'><b>{esc(phone)}</b></p>" if phone else ""}{f"<p style='margin:0'>{esc(s['visit'][2])}</p>" if s['visit'][2] else ""}<p style="margin:14px 0 0"><a class="btn" href="#" style="padding:10px 18px">{esc(s["cta"])}</a></p></div></div></section>'''
    if s.get("full"):
        for i in s["newids"]:
            fh=re.sub(rf'(<section[^>]*id="{i}")',rf'\1 data-new="{i}"',fh,count=1)
        fh=fh.replace('id="'+s["newids"][0]+'" data-new','id="feature" data-new',1) if False else fh
        body=hero+f'<div id="feature"></div>'+fh
    else:
        sv="".join(f'<div class="card"><h3>{esc(t)}</h3><p style="margin:0">{esc(d)}</p></div>' for t,d in s["services"])
        body=hero+f'''<section class="alt"><div class="wrap"><h2>{s.get("svtitle","Services") if s["slug"] not in ("bask-health-patient-front-door","healee-clinic-front-door","openloop-patient-front-door","partner-healthie","partner-blanka","partner-supliful","beautyboss-skin-quiz-storefront") else "What you get"}</h2><div class="grid">{sv}</div></div></section>
<section id="feature" data-new="{esc(s["flabel"])}"><div class="wrap"><h2>{esc(s["ftitle"])}</h2><p class="lede" style="margin-bottom:18px">{esc(s["fintro"])}</p></div>{fh}</section>'''
    if not s.get('full'): body+=f'''<section class="alt"><div class="wrap" style="text-align:center"><h2>Visit {esc(s["name"])}</h2><p>{esc(s["visit"][0])}{(" · "+esc(phone)) if False else ""}</p>{f"<p><b>{esc(phone)}</b></p>" if phone else ""}<p><a class="btn" href="#">{esc(s["cta"])}</a></p></div></section>'''
    css="section .wrap>section.wrap{padding:0}#feature section.wrap{padding:8px 24px}"
    if b.get("dark"):css+=".panel,.card{color:var(--ink)}label{color:var(--ink)}.wb{background:#fff;color:#111}.wb a{color:#111}.wb button{background:#111;color:#fff}footer.site{background:#000;color:#E2E0E0}"
    cfg={"slug":s["slug"],"name":s["name"],"site":s["site"],"brand":{"primary":b["primary"],"bg":b["bg"],"ink":b["ink"],"soft":b["soft"],"alt":b["soft"],"head_font":b["hf"],"body_font":b["bf"],"fontsource":b["fs"],"radius":b.get("radius","999px"),"btn_case":b.get("case","none"),"btn_track":b.get("track","0"),"btnink":b.get("btnink","#fff"),"hw":b.get("hw","700"),"dark":b.get("dark",False)},
     "nav":s["nav"],"header_cta":s["cta"],"body":body,"js":js,"css":css,"footer":f"<b style='font:700 20px var(--hf)'>{esc(s['name'])}</b><p>{esc(', '.join(s['nav']))}</p>","changes":s["changes"]}
    json.dump(cfg,open(f'configs/{s["slug"]}.json','w'),indent=1)
print(len(S))
