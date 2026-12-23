"""UK feature widgets (GBP). Each writes feat_uk/<name>.html in the same shape as the older /tmp/feat_*.html files:
markup first, then one <script>. All prices are labelled as samples the business would replace with its own."""
import json, os
D = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(D, "feat_uk")


def planner(name, locs, tx, slots, book_label="Book this", note_extra="", finance=False):
    """locs: list of locations. tx: list of [label, unit, [amounts], price_per_unit, note]. slots: {loc: text}."""
    lo = "".join(f"<option>{l}</option>" for l in locs)
    to = "".join(f'<option value="{i}">{t[0]}</option>' for i, t in enumerate(tx))
    loc_block = (f'<label for="loc" style="margin-top:0">Clinic</label><select id="loc">{lo}</select>' if len(locs) > 1
                 else f'<input type="hidden" id="loc" value="{locs[0]}">')
    fin = '<p class="small" id="fn"></p>' if finance else ''
    html = f'''<section class="wrap"><div class="panel grid2"><div>
{loc_block}
<label for="tx"{' style="margin-top:0"' if len(locs) == 1 else ''}>Treatment</label><select id="tx">{to}</select>
<label for="am">Amount <span class="muted small" id="aml"></span></label><input id="am" type="range" min="1" max="4" value="2"></div>
<div aria-live="polite"><p class="muted small" style="margin:0">Estimated price</p><p class="big" id="pr"></p>{fin}<p class="small" id="nt"></p><p class="small">Next opening: <b id="nx"></b></p><button class="btn" id="bk">{book_label}</button><p id="ok" class="tag" hidden style="margin-top:12px"></p></div></div></section>
<script>
const $=id=>document.getElementById(id);
const T={json.dumps(tx)};
const N={json.dumps(slots)};
const NX="{note_extra}";
function draw(){{const t=T[+$("tx").value],q=t[2][+$("am").value-1],p=q*t[3];$("aml").textContent=q+" "+t[1];$("pr").textContent="\u00a3"+p.toLocaleString("en-GB");{'$("fn").textContent=p>=1000?"or about \u00a3"+Math.round(p/12).toLocaleString("en-GB")+" a month over 12 months":"";' if finance else ''}$("nt").textContent=t[4]+(NX?" "+NX:"");$("nx").textContent=N[$("loc").value];$("ok").hidden=true}}
["loc","tx","am"].forEach(i=>{{const e=$(i);if(e)e.oninput=draw}});$("bk").onclick=()=>{{$("ok").hidden=false;$("ok").textContent="Booked: "+T[+$("tx").value][0]+", "+$("loc").value+", "+N[$("loc").value]+"."}};draw();
</script>'''
    open(os.path.join(OUT, name + ".html"), "w").write(html)


def salon(name, locs, svc, slots):
    """svc: list of [label, [short, medium, long prices], minutes]."""
    lo = "".join(f"<option>{l}</option>" for l in locs)
    so = "".join(f'<option value="{i}">{s[0]}</option>' for i, s in enumerate(svc))
    html = f'''<section class="wrap"><div class="panel grid2"><div>
<label for="loc" style="margin-top:0">Salon</label><select id="loc">{lo}</select>
<label for="sv">Service</label><select id="sv">{so}</select>
<label for="ln">Hair length</label><select id="ln"><option value="0">Short</option><option value="1" selected>Shoulder length</option><option value="2">Long or thick</option></select>
<label for="lv">Stylist level</label><select id="lv"><option value="0">Stylist</option><option value="1">Senior stylist</option><option value="2">Director</option></select></div>
<div aria-live="polite"><p class="muted small" style="margin:0">Price and time</p><p class="big" id="pr"></p><p class="small" id="tm"></p><p class="small">Next opening: <b id="nx"></b></p><button class="btn" id="bk">Book this</button><p id="ok" class="tag" hidden style="margin-top:12px"></p></div></div></section>
<script>
const $=id=>document.getElementById(id);
const S={json.dumps(svc)};const N={json.dumps(slots)};const L=[1,1.15,1.35];
function draw(){{const s=S[+$("sv").value],p=Math.round(s[1][+$("ln").value]*L[+$("lv").value]);$("pr").textContent="\u00a3"+p;$("tm").textContent="About "+s[2]+" minutes. Sample prices; a free consultation is offered for colour changes.";$("nx").textContent=N[$("loc").value];$("ok").hidden=true}}
["loc","sv","ln","lv"].forEach(i=>$(i).oninput=draw);$("bk").onclick=()=>{{$("ok").hidden=false;$("ok").textContent="Booked: "+S[+$("sv").value][0]+" at "+$("loc").value+", "+N[$("loc").value]+"."}};draw();
</script>'''
    open(os.path.join(OUT, name + ".html"), "w").write(html)


def concern(name, concerns, slots_text):
    """A concern finder for clinics that price on consultation. concerns: list of [label, treatment, why, from_price]."""
    co = "".join(f'<option value="{i}">{c[0]}</option>' for i, c in enumerate(concerns))
    html = f'''<section class="wrap"><div class="panel grid2"><div>
<label for="cn" style="margin-top:0">What would you like to improve?</label><select id="cn">{co}</select>
<label for="fs">Have you had treatment before?</label><select id="fs"><option value="0">No, this is my first time</option><option value="1">Yes, I'd like a top up</option></select></div>
<div aria-live="polite"><p class="muted small" style="margin:0">Suggested treatment</p><p class="big" id="tx" style="font-size:26px"></p><p class="small" id="wy"></p><p class="small" id="fp"></p><p class="small">Next consultation: <b>{slots_text}</b></p><button class="btn" id="bk">Request a consultation</button><p id="ok" class="tag" hidden style="margin-top:12px"></p></div></div></section>
<script>
const $=id=>document.getElementById(id);const C={json.dumps(concerns)};
function draw(){{const c=C[+$("cn").value];$("tx").textContent=c[1];$("wy").textContent=c[2];$("fp").textContent=(+$("fs").value?"Top up appointment, ":"Consultation first, then ")+"treatment from \u00a3"+c[3]+" (sample price).";$("ok").hidden=true}}
["cn","fs"].forEach(i=>$(i).oninput=draw);$("bk").onclick=()=>{{$("ok").hidden=false;$("ok").textContent="Request sent for "+C[+$("cn").value][1]+". The clinic will confirm your time by email."}};draw();
</script>'''
    open(os.path.join(OUT, name + ".html"), "w").write(html)


def valuation(name, areas, slots, let_only=False, book_label="Book my valuation"):
    """Instant valuation request for estate and letting agents. areas: list of [label, sale_per_bed, rent_per_bed].
    Gives a sample range from area, type and bedrooms, then books a valuation visit."""
    ao = "".join(f'<option value="{i}">{a[0]}</option>' for i, a in enumerate(areas))
    mode = ('<input type="hidden" id="md" value="1">' if let_only else
            '<label for="md" style="margin-top:0">I want to</label><select id="md"><option value="0">Sell my home</option><option value="1">Let my property</option></select>')
    html = f'''<section class="wrap"><div class="panel grid2"><div>
{mode}
<label for="ar"{' style="margin-top:0"' if let_only else ''}>Area</label><select id="ar">{ao}</select>
<label for="ty">Property type</label><select id="ty"><option value="0.82">Flat or apartment</option><option value="1" selected>Terraced house</option><option value="1.12">Semi detached house</option><option value="1.38">Detached house</option></select>
<label for="bd">Bedrooms <span class="muted small" id="bdl"></span></label><input id="bd" type="range" min="1" max="6" value="3"></div>
<div aria-live="polite"><p class="muted small" style="margin:0" id="lb"></p><p class="big" id="pr"></p><p class="small" id="nt"></p><p class="small">Next valuation visit: <b id="nx"></b></p>
<label for="em" style="margin-top:4px">Your email</label><input id="em" type="email" placeholder="you@example.com">
<button class="btn" id="bk" style="margin-top:12px">{book_label}</button><p id="ok" class="tag" hidden style="margin-top:12px"></p></div></div></section>
<script>
const $=id=>document.getElementById(id);const A={json.dumps(areas)};const N={json.dumps(slots)};
const r5=x=>Math.round(x/5000)*5000,r25=x=>Math.round(x/25)*25;
function draw(){{const a=A[+$("ar").value],t=+$("ty").value,b=+$("bd").value,let_=+$("md").value===1;$("bdl").textContent=b;
if(let_){{const m=r25(a[2]*(0.55+0.45*b)*t);$("lb").textContent="Sample monthly rent";$("pr").textContent="\u00a3"+r25(m*0.93).toLocaleString("en-GB")+" to \u00a3"+r25(m*1.07).toLocaleString("en-GB")+" pcm"}}
else{{const v=r5(a[1]*(0.6+0.4*b)*t);$("lb").textContent="Sample asking price range";$("pr").textContent="\u00a3"+r5(v*0.94).toLocaleString("en-GB")+" to \u00a3"+r5(v*1.06).toLocaleString("en-GB")}}
$("nt").textContent="A guide from sample local figures. Your exact figure comes from a free visit by the team.";$("nx").textContent=N[a[0]]||N["*"];$("ok").hidden=true}}
["md","ar","ty","bd"].forEach(i=>{{const e=$(i);if(e)e.oninput=draw}});$("bk").onclick=()=>{{$("ok").hidden=false;$("ok").textContent="Valuation requested for "+A[+$("ar").value][0]+", "+($("nx").textContent)+". We'll confirm by email."}};draw();
</script>'''
    open(os.path.join(OUT, name + ".html"), "w").write(html)


def quote(name, types, extras, consult="Free 30 minute consultation", offer=None):
    """Instant fee quote for accountants. types: list of [label, [fee by turnover band]] (monthly £).
    extras: list of [label, monthly £]. offer: optional (label, fraction off first year)."""
    to = "".join(f'<option value="{i}">{t[0]}</option>' for i, t in enumerate(types))
    xo = "".join(f'<label style="display:flex;gap:8px;align-items:center;font-weight:400;margin:6px 0"><input type="checkbox" class="xq" value="{i}" style="width:auto"> {x[0]} (+\u00a3{x[1]} a month)</label>' for i, x in enumerate(extras))
    off = json.dumps(list(offer) if offer else None)
    html = f'''<section class="wrap"><div class="panel grid2"><div>
<label for="bt" style="margin-top:0">Your business</label><select id="bt">{to}</select>
<label for="tv">Annual turnover</label><select id="tv"><option value="0">Under \u00a385k</option><option value="1" selected>\u00a385k to \u00a3250k</option><option value="2">\u00a3250k to \u00a31m</option><option value="3">Over \u00a31m</option></select>
<label>Add ons</label>{xo}</div>
<div aria-live="polite"><p class="muted small" style="margin:0">Sample fixed monthly fee</p><p class="big" id="pr"></p><p class="small" id="yr"></p><p class="small" id="of"></p><p class="small">Includes year end accounts, tax return and unlimited email and phone support. Sample prices only.</p>
<button class="btn" id="bk">Book my {consult.lower()}</button><p id="ok" class="tag" hidden style="margin-top:12px"></p></div></div></section>
<script>
const $=id=>document.getElementById(id);const T={json.dumps(types)};const X={json.dumps(extras)};const OFF={off};
function draw(){{const t=T[+$("bt").value];const base=t[1][+$("tv").value];let m=base;document.querySelectorAll(".xq").forEach(c=>{{if(c.checked)m+=X[+c.value][1]}});
$("pr").textContent="\u00a3"+m+" a month";$("yr").textContent="\u00a3"+(m*12).toLocaleString("en-GB")+" a year, plus VAT";
$("of").textContent=OFF?OFF[0]+": \u00a3"+Math.round(m*12-base*12*OFF[1]).toLocaleString("en-GB")+" in your first year.":"";$("ok").hidden=true}}
["bt","tv"].forEach(i=>$(i).oninput=draw);document.querySelectorAll(".xq").forEach(c=>c.onchange=draw);
$("bk").onclick=()=>{{$("ok").hidden=false;$("ok").textContent="Thanks. Your quote for "+T[+$("bt").value][0].toLowerCase()+" is saved and the team will call to book your consultation."}};draw();
</script>'''
    open(os.path.join(OUT, name + ".html"), "w").write(html)


def menu(name, tx, slot, book_label="Book this", note_extra="", finance=False, loc_label=None):
    """Treatment menu with the clinic's own tiered options. tx: list of [label, [[option, price], ...], note].
    Added 21 Dec 2026 for aesthetics and dental sites whose prices are tiered rather than per unit."""
    to = "".join(f'<option value="{i}">{t[0]}</option>' for i, t in enumerate(tx))
    fin = '<p class="small" id="fn"></p>' if finance else ''
    html = f'''<section class="wrap"><div class="panel grid2"><div>
<label for="tx" style="margin-top:0">Treatment</label><select id="tx">{to}</select>
<label for="op">Option</label><select id="op"></select>
<label for="nw">Are you new to us?</label><select id="nw"><option value="1">Yes, first visit</option><option value="0">No, I've been before</option></select></div>
<div aria-live="polite"><p class="muted small" style="margin:0">Price</p><p class="big" id="pr"></p>{fin}<p class="small" id="nt"></p><p class="small">Next opening: <b>{slot}</b></p><button class="btn" id="bk">{book_label}</button><p id="ok" class="tag" hidden style="margin-top:12px"></p></div></div></section>
<script>
const $=id=>document.getElementById(id);const T={json.dumps(tx)};const NX="{note_extra}";
function fill(){{const t=T[+$("tx").value];$("op").innerHTML=t[1].map((o,i)=>"<option value=\\""+i+"\\">"+o[0]+"</option>").join("");draw()}}
function draw(){{const t=T[+$("tx").value],o=t[1][+$("op").value||0],p=o[1];$("pr").textContent="\u00a3"+p.toLocaleString("en-GB");{'$("fn").textContent=p>=1000?"or about \u00a3"+Math.round(p/12).toLocaleString("en-GB")+" a month over 12 months":"";' if finance else ''}$("nt").textContent=t[2]+(+$("nw").value?" A short consultation comes first for new clients.":"")+(NX?" "+NX:"");$("ok").hidden=true}}
$("tx").oninput=fill;$("op").oninput=draw;$("nw").oninput=draw;$("bk").onclick=()=>{{const t=T[+$("tx").value];$("ok").hidden=false;$("ok").textContent="Booked: "+t[0]+", "+t[1][+$("op").value][0]+", {slot}. A confirmation is on its way by email."}};fill();
</script>'''
    open(os.path.join(OUT, name + ".html"), "w").write(html)


def spaday(name, packages, addons, slot, book_label="Book this spa day", voucher_label="Buy as a gift voucher"):
    """Spa day and package builder with gift voucher option. Added 22 Dec 2026 for spas.
    packages: list of [label, price per person, hours, includes]. addons: list of [label, price per person]."""
    po = "".join(f'<option value="{i}">{p[0]}</option>' for i, p in enumerate(packages))
    xo = "".join(f'<label style="display:flex;gap:8px;align-items:center;font-weight:400;margin:6px 0"><input type="checkbox" class="xs" value="{i}" style="width:auto"> {x[0]} (+\u00a3{x[1]} each)</label>' for i, x in enumerate(addons))
    html = f'''<section class="wrap"><div class="panel grid2"><div>
<label for="pk" style="margin-top:0">Choose your spa day</label><select id="pk">{po}</select>
<label for="pp">How many guests?</label><select id="pp"><option value="1">Just me</option><option value="2" selected>2 guests</option><option value="3">3 guests</option><option value="4">4 guests</option></select>
<label>Add extras</label>{xo}</div>
<div aria-live="polite"><p class="muted small" style="margin:0">Your spa day</p><p class="big" id="pr"></p><p class="small" id="pe"></p><p class="small" id="in"></p><p class="small">Next available date: <b>{slot}</b></p>
<p style="display:flex;gap:10px;flex-wrap:wrap"><button class="btn" id="bk">{book_label}</button><button class="btn o" id="gv">{voucher_label}</button></p><p id="ok" class="tag" hidden style="margin-top:12px"></p></div></div></section>
<script>
const $=id=>document.getElementById(id);const P={json.dumps(packages)};const X={json.dumps(addons)};
function tot(){{const p=P[+$("pk").value],n=+$("pp").value;let e=p[1];document.querySelectorAll(".xs").forEach(c=>{{if(c.checked)e+=X[+c.value][1]}});return [p,n,e,e*n]}}
function draw(){{const [p,n,e,t]=tot();$("pr").textContent="\u00a3"+t.toLocaleString("en-GB");$("pe").textContent="\u00a3"+e+" per person, "+p[2]+" hours. Sample prices.";$("in").textContent="Includes: "+p[3];$("ok").hidden=true}}
["pk","pp"].forEach(i=>$(i).oninput=draw);document.querySelectorAll(".xs").forEach(c=>c.onchange=draw);
$("bk").onclick=()=>{{const [p,n]=tot();$("ok").hidden=false;$("ok").textContent="Booked: "+p[0]+" for "+n+", {slot}. A confirmation is on its way by email."}};
$("gv").onclick=()=>{{const [p,n,e,t]=tot();$("ok").hidden=false;$("ok").textContent="Gift voucher for "+p[0]+" ("+n+(n>1?" guests":" guest")+", \u00a3"+t+") ready to send by email or post."}};draw();
</script>'''
    open(os.path.join(OUT, name + ".html"), "w").write(html)


def petreg(name, species, visits, plan, slot, book_label="Register and book"):
    """New pet registration with a first appointment and health plan figure. Added 23 Dec 2026 for vets.
    species: list of [label, health plan per month]. visits: list of [label, price, minutes, note].
    plan: text naming what the health plan covers. All prices are samples."""
    so = "".join(f'<option value="{i}">{s[0]}</option>' for i, s in enumerate(species))
    vo = "".join(f'<option value="{i}">{v[0]}</option>' for i, v in enumerate(visits))
    html = f'''<section class="wrap"><div class="panel grid2"><div>
<label for="sp" style="margin-top:0">Your pet</label><select id="sp">{so}</select>
<label for="ag">Age</label><select id="ag"><option value="0">Under 1 year</option><option value="1" selected>1 to 7 years</option><option value="2">8 years or older</option></select>
<label for="vs">First visit</label><select id="vs">{vo}</select>
<label for="pn">Pet's name</label><input id="pn" placeholder="For example, Biscuit" autocomplete="off">
<label style="display:flex;gap:8px;align-items:center;font-weight:400;margin-top:14px"><input type="checkbox" id="hp" style="width:auto" checked> Join the health plan</label></div>
<div aria-live="polite"><p class="muted small" style="margin:0">Your first visit</p><p class="big" id="pr"></p><p class="small" id="vt"></p><p class="small" id="hpt"></p><p class="small">First available: <b>{slot}</b></p><button class="btn" id="bk">{book_label}</button><p id="ok" class="tag" hidden style="margin-top:12px"></p><p class="small muted">Sample prices. Registration takes about a minute and your details go straight to reception.</p></div></div></section>
<script>
const $=id=>document.getElementById(id);const S={json.dumps(species)};const V={json.dumps(visits)};const PL="{plan}";
function draw(){{const s=S[+$("sp").value],v=V[+$("vs").value],a=+$("ag").value,hp=$("hp").checked;let p=v[1];if(hp)p=Math.round(p*0.5);$("pr").textContent=p?"\\u00a3"+p:"Free";$("vt").textContent=v[3]+", about "+v[2]+" minutes"+(a==2?". Senior pets get a longer check.":a==0?". Includes a puppy or kitten starter chat.":".");$("hpt").textContent=hp?"Health plan from \\u00a3"+(s[1]+(a==2?3:0))+" a month: "+PL+". Plan members pay half for this visit.":"Add the health plan to spread the cost of routine care.";$("ok").hidden=true}}
["sp","ag","vs","hp"].forEach(i=>$(i).oninput=draw);$("hp").onchange=draw;
$("bk").onclick=()=>{{const n=$("pn").value.trim()||"your pet";$("ok").hidden=false;$("ok").textContent="Thanks, "+n+" is registered and booked for {slot}. A confirmation is on its way by email."}};draw();
</script>'''
    open(os.path.join(OUT, name + ".html"), "w").write(html)


def physio(name, areas, appts, slot, book_label="Book and send my form"):
    """Symptom to appointment finder with a short online intake. Added 23 Dec 2026 for physio, osteopaths, chiropractors.
    areas: list of [label, suggested appointment index, why]. appts: list of [label, price, minutes, who]. Prices are samples."""
    ao = "".join(f'<option value="{i}">{a[0]}</option>' for i, a in enumerate(areas))
    html = f'''<section class="wrap"><div class="panel grid2"><div>
<label for="ar" style="margin-top:0">Where does it hurt, or what do you need?</label><select id="ar">{ao}</select>
<label for="du">How long has it been going on?</label><select id="du"><option value="0">Less than 6 weeks</option><option value="1">6 weeks to 3 months</option><option value="2">More than 3 months</option></select>
<label for="ps">Pain today: <b id="psv">5</b> out of 10</label><input id="ps" type="range" min="0" max="10" value="5">
<label for="gl">What would you like to get back to?</label><input id="gl" placeholder="For example, running, sleeping well, work" autocomplete="off"></div>
<div aria-live="polite"><p class="muted small" style="margin:0">We suggest</p><p class="big" id="ap" style="font-size:26px"></p><p class="small" id="wy"></p><p class="small" id="pr"></p><p class="small">Next opening: <b>{slot}</b></p><button class="btn" id="bk">{book_label}</button><p id="ok" class="tag" hidden style="margin-top:12px"></p><p class="small muted">Sample prices. Your answers arrive with the booking, so the first session starts with treatment, not paperwork.</p></div></div></section>
<script>
const $=id=>document.getElementById(id);const A={json.dumps(areas)};const P={json.dumps(appts)};
function draw(){{const a=A[+$("ar").value],p=P[a[1]],d=+$("du").value;$("psv").textContent=$("ps").value;$("ap").textContent=p[0];$("wy").textContent=a[2]+(d==2?" As it has lasted a while, we'd plan a few sessions with exercises in between.":"");$("pr").textContent="\\u00a3"+p[1]+", "+p[2]+" minutes with "+p[3]+".";$("ok").hidden=true}}
["ar","du","ps"].forEach(i=>$(i).oninput=draw);
$("bk").onclick=()=>{{const a=A[+$("ar").value],p=P[a[1]];$("ok").hidden=false;$("ok").textContent="Booked: "+p[0]+", {slot}. Your form has been sent to the clinic and a confirmation is on its way by email."}};draw();
</script>'''
    open(os.path.join(OUT, name + ".html"), "w").write(html)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    planner("lpa", ["Islington, near Old Street and Barbican"],
            [["Botox, anti-wrinkle", "areas", [1, 2, 3, 4], 120, "Sample price per area."],
             ["Lip filler", "ml", [0.5, 1, 1.5, 2], 260, "Sample price per ml."],
             ["Dermal filler", "ml", [1, 2, 3, 4], 300, "Sample price per ml."],
             ["Profhilo", "sessions", [1, 2, 3, 4], 330, "Sample price per session; two sessions are usual."]],
            {"Islington, near Old Street and Barbican": "Tomorrow 12:30"},
            note_extra="Elizabeth confirms the plan at your free consultation.")
    planner("whites", ["Waterloo, SE1", "Marble Arch, W2"],
            [["Invisalign", "aligner plan", [1, 1, 1, 1], 1495, "From price shown; your plan is confirmed at the free consultation."],
             ["Composite bonding", "teeth", [1, 2, 4, 6], 250, "Sample price per tooth."],
             ["Dental implant", "implants", [1, 2, 3, 4], 2800, "Per tooth, implant and crown included."],
             ["Teeth whitening", "course", [1, 1, 1, 1], 395, "Sample price for a home whitening course."]],
            {"Waterloo, SE1": "Tomorrow 9:15", "Marble Arch, W2": "Monday 14:40"},
            book_label="Book a free consultation", finance=True)
    concern("taktouk",
            [["Forehead or frown lines", "Anti-wrinkle injections", "Softens movement lines while keeping natural expression.", 350],
             ["Tired eyes or hollows", "Tear trough treatment", "Restores volume under the eyes for a fresher look.", 650],
             ["Jawline or chin", "Jawline and chin balancing", "Defines the lower face with carefully placed filler.", 750],
             ["Redness or rosacea", "Laser for redness", "Calms visible vessels and redness over a short course.", 400],
             ["Skin texture or scarring", "CO2 resurfacing", "Resurfaces the skin for smoother texture and tone.", 1200]],
            "Thursday, Knightsbridge")
    concern("clinicm",
            [["Lines and wrinkles", "Anti-wrinkle therapy", "Natural softening, with a review two weeks later.", 220],
             ["Under eye hollows", "Tear trough filler", "Dr Daroglou's most requested refinement treatment.", 450],
             ["Lips", "Lip refinement", "Subtle shape and hydration, never overdone.", 300],
             ["Dull or tired skin", "Skin boosting", "Hydration and glow over two to three sessions.", 250],
             ["Neck bands", "Nefertiti neck lift", "Smooths neck bands and refines the jawline.", 400]],
            "Tomorrow afternoon, Bloomsbury")
    salon("jamesbushell", ["Edgbaston, Calthorpe Road", "Harvey Nichols, The Mailbox", "Solihull"],
          [["Cut and blow dry", [52, 58, 66], 60], ["Balayage", [150, 175, 205], 180],
           ["Full head highlights", [110, 130, 155], 150], ["Olaplex treatment", [35, 40, 45], 30],
           ["Root colour", [60, 65, 72], 90]],
          {"Edgbaston, Calthorpe Road": "Tomorrow 10:30", "Harvey Nichols, The Mailbox": "Saturday 13:00", "Solihull": "Tomorrow 15:45"})
    # Batch 2, 18 Dec 2026: estate agents and accountants
    valuation("rosewick",
              [["Chapel Allerton, LS7", 168000, 680], ["Horsforth, LS18", 165000, 700], ["Harewood, LS17", 265000, 900],
               ["Ilkley, LS29", 222000, 800], ["Collingham and Wetherby, LS22", 200000, 780], ["Adel and Cookridge, LS16", 145000, 650]],
              {"*": "Tuesday, 10:00"}, book_label="Book my appraisal")
    valuation("hopewell",
              [["Clifton, BS8", 0, 1400], ["Redland, BS6", 0, 1350], ["Bishopston, BS7", 0, 1250],
               ["Cotham, BS6", 0, 1350], ["Southville, BS3", 0, 1200], ["Bristol city centre, BS1", 0, 1450]],
              {"*": "Monday, 11:30"}, let_only=True, book_label="Book my rental valuation")
    quote("rwb",
          [["Limited company", [120, 165, 240, 360]], ["Sole trader", [60, 85, 130, 190]], ["Partnership or LLP", [90, 130, 190, 280]],
           ["Landlord with rental income", [45, 65, 95, 140]], ["Barrister or professional", [70, 95, 140, 200]]],
          [["Bookkeeping in Xero", 95], ["Payroll, up to 10 staff", 40], ["VAT returns", 35], ["Management accounts", 75]],
          consult="Free consultation")
    quote("jsb",
          [["Limited company", [95, 135, 195, 290]], ["Sole trader", [45, 65, 100, 150]], ["New start up", [70, 95, 150, 220]],
           ["Partnership", [70, 100, 150, 220]]],
          [["Bookkeeping", 80], ["Payroll", 30], ["VAT returns", 30], ["Personal tax return for directors", 20]],
          consult="Free consultation", offer=("With 50% off your accounts fee in year one", 0.5))
    quote("brand",
          [["Limited company", [99, 139, 199, 299]], ["Sole trader", [45, 65, 99, 149]], ["Landlord", [35, 50, 75, 110]],
           ["Partnership", [70, 99, 149, 219]]],
          [["Bookkeeping", 85], ["Payroll", 30], ["VAT returns", 30], ["Management accounts", 70]],
          consult="Free 30 minute consultation")
    # Batch 3, 21 Dec 2026: aesthetics (Sheffield, Manchester) and dentists (Liverpool)
    concern("springwood",
            [["Frown lines or forehead lines", "Anti-wrinkle, one to three areas", "Softens movement lines while keeping natural expression.", 160],
             ["Jaw clenching or a wide lower face", "Masseter treatment", "Relaxes the jaw muscle for a slimmer, softer lower face.", 260],
             ["Thin or uneven lips", "Lip filler", "Subtle shape and hydration with Juvederm.", 340],
             ["Lost volume in cheeks or chin", "Dermal filler, 1ml", "Restores contour with carefully placed filler.", 290],
             ["Neck bands", "Platysmal bands", "Smooths visible neck bands and refines the jawline.", 250]],
            "Saturday morning, High Green")
    menu("eterno",
         [["Anti-wrinkle injections", [["One area", 195], ["Two areas", 225], ["Three areas", 275], ["Four areas, including Nefertiti", 425]], "Sample prices taken from your price list."],
          ["Dermal filler", [["0.7ml", 200], ["1ml", 300], ["2ml", 550], ["3ml", 750]], "Lips, cheeks, chin or jaw."],
          ["Profhilo", [["One area", 250], ["Two areas", 475], ["Three areas", 695]], "Skin booster for hydration and glow."],
          ["Morpheus8", [["Morpheus8 Prime", 350], ["Lower face and neck", 500], ["Full face and neck", 650]], "Packages available."],
          ["Hydrafacial", [["Platinum", 130], ["Platinum Plus", 150], ["HydraPlane", 160]], "Results in one visit."]],
         "Tomorrow 11:00, The Old Dairy", book_label="Book this treatment")
    concern("renu",
            [["Lines and wrinkles", "Anti-wrinkle injections", "Smooths expression lines and helps prevent new ones.", 150],
             ["Lips", "Lip enhancement", "Natural shape and hydration with hyaluronic acid filler.", 180],
             ["Dull or uneven skin", "Chemical peel", "Reveals smoother, brighter skin.", 75],
             ["Texture or scarring", "PRP with microneedling", "Stimulates collagen for firmer, smoother skin.", 220],
             ["Dehydrated skin", "Skin boosters", "Deep hydration for a glass skin finish.", 160]],
            "Thursday afternoon, Didsbury")
    menu("woolton",
         [["New patient exam", [["Exam with X rays", 60], ["Exam, X rays and hygiene visit", 110]], "Sample prices; the practice confirms your plan at the visit."],
          ["Teeth whitening", [["Home whitening kit", 295], ["Kit plus hygiene visit", 345]], "Custom trays made at the practice."],
          ["Composite bonding", [["One tooth", 200], ["Two teeth", 380], ["Four teeth", 720]], "Sample price per tooth."],
          ["Dental implant", [["Single implant and crown", 2400], ["Two implants", 4600]], "Includes a consultation and scan."],
          ["Emergency appointment", [["Same day emergency visit", 75]], "Free for Practice Plan members."]],
         "Tomorrow 9:30, Allerton Road", book_label="Book online", finance=True)
    # Batch 4, 22 Dec 2026: hair salons (Cardiff, Leicester, Market Harborough) and spas (Kingsclere, Milton Keynes area, Ampthill)
    salon("goji", ["Pontcanna, 175 Kings Road"],
          [["Cut and finish", [48, 55, 62], 60], ["Blow dry", [30, 35, 40], 45], ["Organic full head colour", [70, 82, 95], 120],
           ["Organic half head highlights", [80, 92, 105], 135], ["Balayage", [120, 135, 150], 180], ["Gents cut", [26, 28, 30], 30]],
          {"Pontcanna, 175 Kings Road": "Tomorrow 10:30"})
    salon("talkingheads", ["Whitchurch Village, 78 Merthyr Road"],
          [["Cut and blow dry", [40, 46, 52], 60], ["Blow dry", [24, 28, 32], 40], ["Full head colour", [60, 70, 80], 105],
           ["Half head highlights", [65, 75, 85], 120], ["Toner and gloss", [25, 28, 32], 30], ["Gents cut", [20, 22, 24], 30]],
          {"Whitchurch Village, 78 Merthyr Road": "Thursday 11:15"})
    salon("remy", ["20 King Street, Leicester"],
          [["Cut and finish", [42, 48, 55], 60], ["Blow dry", [25, 30, 35], 45], ["Full head colour", [62, 72, 82], 105],
           ["Half head highlights", [68, 78, 90], 120], ["Olaplex treatment", [25, 30, 35], 30], ["Gents cut", [22, 24, 26], 30]],
          {"20 King Street, Leicester": "Tomorrow 14:00"})
    salon("headcandy", ["26 Church Street, Market Harborough"],
          [["Cut and blow dry", [44, 50, 57], 60], ["Blow dry", [26, 30, 34], 45], ["Full head colour", [64, 74, 85], 110],
           ["Full head highlights", [85, 98, 112], 150], ["Balayage", [110, 125, 140], 180], ["Gents cut", [22, 24, 26], 30]],
          {"26 Church Street, Market Harborough": "Friday 9:45"})
    spaday("laurabella",
           [["Signature spa day", 145, 5, "use of the spa, two treatments and a light lunch"],
            ["Twilight escape", 95, 3, "use of the spa, one treatment and a glass of fizz"],
            ["Ultimate day at The Barn", 225, 6, "use of the spa, three treatments, lunch and afternoon tea"],
            ["Mother and daughter day", 120, 4, "use of the spa, one treatment each and a light lunch"]],
           [["Upgrade to a 60 minute massage", 25], ["Afternoon tea", 18], ["Prosecco on arrival", 9]],
           "Saturday 10 January, The Barn")
    spaday("grafton",
           [["Harmony Package", 99, 3, "private use of the spa facilities and a 30 minute treatment"],
            ["Revival Package", 119, 3, "private use of the spa facilities and treatments of your choice"],
            ["Tranquillity Package", 139, 4, "3 hours private use of the spa, 1 hour of treatments and a cream tea"],
            ["Relaxation Package", 175, 6, "6 hours private use of the spa, 1.5 hours of treatments and afternoon tea"]],
           [["Add a facial", 30], ["Add Grafton Gin and tonic", 8], ["Upgrade to afternoon tea", 10]],
           "Friday 9 January, Wakefield Lodge Estate")
    spaday("shenley",
           [["Relax and unwind spa day", 120, 3, "full body massage, facial and herbal tea"],
            ["Detox spa day", 150, 4, "body wrap, lymphatic massage and a nutrition chat with Katarina"],
            ["Harmony half day", 95, 2, "back massage and harmony treatment"],
            ["Pamper for two", 110, 3, "side by side massage and mini facial, priced per person"]],
           [["Hot stone upgrade", 15], ["Reflexology add on", 25], ["Retreat Essentials gift bag", 20]],
           "Wednesday 7 January, Shenley Lodge")
    spaday("janeyoung",
           [["Pamper half day", 110, 2.5, "CACI facial, back massage and a hand treatment"],
            ["Ultimate pamper day", 185, 4, "advanced facial, full body massage, manicure and lunch"],
            ["Skin reset session", 95, 1.5, "skin consultation and radio frequency facial"],
            ["Friends pamper evening", 75, 2, "express facial and massage, priced per person"]],
           [["Add LPG Endermologie", 45], ["Gel manicure", 30], ["Eye treatment", 20]],
           "Tuesday 6 January, Ampthill")
    petreg("bathvet",
           [["Dog", 14], ["Cat", 12], ["Rabbit", 9], ["Small pet", 7]],
           [["Health check and register", 49, 15, "A full nose to tail check with one of our vets"],
            ["Vaccination (first or booster)", 62, 15, "Vaccination and health check"],
            ["Nurse clinic: nails, weight or microchip", 18, 20, "A relaxed visit with Sarah or Joy"],
            ["Neutering consultation", 0, 15, "Free chat about spaying or castration"]],
           "yearly vaccinations, flea and worm treatment and a twice yearly check",
           "Monday 5 January, Julian Road surgery")
    petreg("stationhouse",
           [["Dog", 15], ["Cat", 13], ["Rabbit", 9], ["Small pet", 7]],
           [["New pet health check", 52, 15, "A full health check with one of our vets"],
            ["Vaccination (first or booster)", 65, 15, "Vaccination and health check"],
            ["Nurse clinic", 20, 20, "Nails, weight checks, microchips and advice"],
            ["Puppy or kitten first visit", 45, 20, "First vaccination and a starter chat"]],
           "vaccinations, parasite control, a six monthly check and discounts in the practice",
           "Tuesday 6 January, near Malton")
    petreg("brightonvet",
           [["Dog", 15], ["Cat", 13], ["Rabbit", 10]],
           [["New patient health check", 55, 20, "A calm, unhurried first check in our Hollingbury clinic"],
            ["Vaccination (first or booster)", 68, 20, "Vaccination and full health check"],
            ["Nurse consultation", 25, 20, "Weight, nails, microchip or dental advice"],
            ["Rabbit health check", 45, 20, "Teeth, weight and diet review"]],
           "your Proactive Health Plan: vaccinations, parasite control and two health checks a year",
           "Monday 5 January, Crowhurst Road")
    physio("summertown",
           [["Back pain", 0, "Osteopathy is our most booked treatment for back pain."],
            ["Neck, shoulder or headaches", 0, "Osteopathy with gentle neck and shoulder work."],
            ["Sports or running injury", 1, "Sports massage plus a strength plan, with an osteopath if needed."],
            ["Baby or child (cranial)", 2, "Gentle cranial osteopathy for babies and children."],
            ["Stress, sleep or anxiety", 3, "Clinical hypnotherapy or counselling with our mind team."],
            ["Not sure, I'd like advice", 0, "Start with an osteopath, who will suggest the right therapy."]],
           [["Osteopathy first appointment", 70, 45, "an osteopath"], ["Sports massage", 60, 60, "a sports massage therapist"],
            ["Cranial osteopathy", 65, 45, "a cranial osteopath"], ["Hypnotherapy session", 80, 60, "a clinical hypnotherapist"]],
           "Tomorrow 10:15, 362 Banbury Road")
    physio("hybridhealth",
           [["Knee pain", 0, "A full assessment with VALD strength testing to find the cause."],
            ["Back or neck pain", 0, "Assessment, hands on treatment and a home exercise plan."],
            ["Running injury", 1, "Running assessment and a return to run plan."],
            ["After surgery", 2, "Structured rehab after your operation, with progress testing."],
            ["Tight muscles or recovery", 3, "Sports massage to help you recover between sessions."],
            ["Need an MRI scan?", 0, "Start with an assessment; we can refer you for a private MRI with Vista Health."]],
           [["Physio initial assessment", 75, 45, "a senior physiotherapist"], ["Running assessment", 95, 60, "a sports physiotherapist"],
            ["Post operative rehab session", 65, 45, "a physiotherapist"], ["Sports massage", 55, 45, "a sports massage therapist"]],
           "Monday 5 January, 28 Milsom Street")
    print(sorted(os.listdir(OUT)))
