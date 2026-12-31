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


def petreg(name, species, visits, plan, slot, book_label="Register and book", exact=False):
    """New pet registration with a first appointment and health plan figure. Added 23 Dec 2026 for vets.
    species: list of [label, health plan per month]. visits: list of [label, price, minutes, note].
    plan: text naming what the health plan covers. All prices are samples.
    exact=True (added 30 Dec 2026) shows the practice's own published plan prices to the penny, with no senior uplift."""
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
function draw(){{const s=S[+$("sp").value],v=V[+$("vs").value],a=+$("ag").value,hp=$("hp").checked;let p=v[1];{'' if exact else 'if(hp)p=Math.round(p*0.5);'}$("pr").textContent=p?"\\u00a3"+p:"Free";$("vt").textContent=v[3]+", about "+v[2]+" minutes"+(a==2?". Senior pets get a longer check.":a==0?". Includes a puppy or kitten starter chat.":".");$("hpt").textContent=hp?"Health plan from \\u00a3"+{'s[1].toFixed(2)' if exact else '(s[1]+(a==2?3:0))'}+" a month: "+PL+{'"."' if exact else '". Plan members pay half for this visit."'}:"Add the health plan to spread the cost of routine care.";$("ok").hidden=true}}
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


def garage(name, services, sizes, extras, slot, book_label="Book this in"):
    """MOT and service booking with an instant sample price. Added 24 Dec 2026 for garages.
    services: list of [label, price, hours, note]. sizes: list of [label, price added]. extras: list of [label, price]. Prices are samples."""
    so = "".join(f'<option value="{i}">{v[0]}</option>' for i, v in enumerate(services))
    zo = "".join(f'<option value="{i}">{z[0]}</option>' for i, z in enumerate(sizes))
    xo = "".join(f'<label style="display:flex;gap:8px;align-items:center;font-weight:400;margin:6px 0"><input type="checkbox" class="gx" value="{i}" style="width:auto"> {x[0]} (+\u00a3{x[1]})</label>' for i, x in enumerate(extras))
    html = f'''<section class="wrap"><div class="panel grid2"><div>
<label for="rg" style="margin-top:0">Registration</label><input id="rg" placeholder="For example, SA21 ABC" autocomplete="off" style="text-transform:uppercase">
<label for="sv">What does the car need?</label><select id="sv">{so}</select>
<label for="sz">Engine size</label><select id="sz">{zo}</select>
<p style="margin:12px 0 4px;font-weight:600;font-size:14px">Add on</p>{xo}
<label for="wt">Drop off or wait</label><select id="wt"><option value="0">Drop off in the morning</option><option value="1">Wait while it's done</option></select></div>
<div aria-live="polite"><p class="muted small" style="margin:0">Your price</p><p class="big" id="pr"></p><p class="small" id="nt"></p><p class="small">Next slot: <b>{slot}</b></p><button class="btn" id="bk">{book_label}</button><p id="ok" class="tag" hidden style="margin-top:12px"></p><p class="small muted">Sample prices. The quote is fixed before any work starts, and we call you if anything else turns up.</p></div></div></section>
<script>
const $=id=>document.getElementById(id);const V={json.dumps(services)};const Z={json.dumps(sizes)};const X={json.dumps(extras)};const M=x=>Number.isInteger(Math.round(x*100)/100)?Math.round(x):(Math.round(x*100)/100).toFixed(2);
function tot(){{const v=V[+$("sv").value],z=Z[+$("sz").value];let p=v[1]+(v[1]>60?z[1]:0);document.querySelectorAll(".gx").forEach(c=>{{if(c.checked)p+=X[+c.value][1]}});return [v,p]}}
function draw(){{const [v,p]=tot();$("pr").textContent="\\u00a3"+M(p);$("nt").textContent=v[3]+" About "+v[2]+(v[2]==1?" hour":" hours")+($("wt").value=="1"&&v[2]>1.5?". This one is best as a drop off.":".");$("ok").hidden=true}}
["sv","sz","wt"].forEach(i=>$(i).oninput=draw);document.querySelectorAll(".gx").forEach(c=>c.onchange=draw);
$("bk").onclick=()=>{{const [v,p]=tot();const r=$("rg").value.trim().toUpperCase()||"your car";$("ok").hidden=false;$("ok").textContent="Booked: "+v[0]+" for "+r+", {slot}, \\u00a3"+M(p)+". A confirmation is on its way by text and email."}};draw();
</script>'''
    open(os.path.join(OUT, name + ".html"), "w").write(html)


def gym(name, days, plans, trial_label="Book a free trial"):
    """Class timetable with trial booking and a membership picker. Added 24 Dec 2026 for gyms and studios.
    days: {day: [[time, class, room or coach, spaces left], ...]}. plans: list of [label, price, per, note]. Prices are samples."""
    dk = list(days.keys())
    tabs = "".join(f'<button type="button" class="btn o gd" data-d="{d}" style="padding:7px 12px;font-size:13px">{d[:3]}</button>' for d in dk)
    po = "".join(f'<option value="{i}">{p[0]}</option>' for i, p in enumerate(plans))
    html = f'''<section class="wrap"><div class="panel grid2"><div>
<p style="margin:0 0 8px;font-weight:600;font-size:14px">Class timetable</p><div style="display:flex;gap:6px;flex-wrap:wrap">{tabs}</div>
<div id="tl" style="margin-top:12px"></div></div>
<div aria-live="polite"><label for="pl" style="margin-top:0">Membership</label><select id="pl">{po}</select><p class="big" id="pp"></p><p class="small" id="pn"></p>
<p class="small">Your trial: <b id="tc">pick a class on the left</b></p><button class="btn" id="bk">{trial_label}</button><p id="ok" class="tag" hidden style="margin-top:12px"></p><p class="small muted">Sample timetable and prices. The trial is free, and you can join from your phone straight after.</p></div></div></section>
<script>
const $=id=>document.getElementById(id);const D={json.dumps(days)};const P={json.dumps(plans)};const M=x=>Number.isInteger(x)?x:x.toFixed(2);let cur="{dk[0]}",pick=null;
function tl(){{document.querySelectorAll(".gd").forEach(b=>b.style.background=b.dataset.d==cur?"var(--p)":"transparent");document.querySelectorAll(".gd").forEach(b=>b.style.color=b.dataset.d==cur?"var(--btnink)":"var(--p)");
$("tl").innerHTML=D[cur].map((c,i)=>'<label style="display:flex;gap:10px;align-items:center;font-weight:400;margin:6px 0;padding:8px 10px;border:1px solid var(--line);border-radius:10px"><input type="radio" name="gc" value="'+i+'" style="width:auto"><span><b>'+c[0]+'</b> '+c[1]+'<br><span class="small muted">'+c[2]+', '+(c[3]>0?c[3]+" spaces left":"waiting list")+'</span></span></label>').join("");
document.querySelectorAll("input[name=gc]").forEach(r=>r.onchange=()=>{{const c=D[cur][+r.value];pick=cur+" "+c[0]+", "+c[1];$("tc").textContent=pick;$("ok").hidden=true}})}}
function pl(){{const p=P[+$("pl").value];$("pp").textContent="\\u00a3"+M(p[1])+" "+p[2];$("pn").textContent=p[3];$("ok").hidden=true}}
document.querySelectorAll(".gd").forEach(b=>b.onclick=()=>{{cur=b.dataset.d;tl()}});$("pl").oninput=pl;
$("bk").onclick=()=>{{$("ok").hidden=false;$("ok").textContent=pick?"You're booked in for "+pick+". We'll text you a reminder and meet you at reception.":"Pick a class from the timetable first, then book your free trial."}};tl();pl();
</script>'''
    open(os.path.join(OUT, name + ".html"), "w").write(html)


def privatespa(name, packages, addons, slot, book_label="Check this date", voucher_label="Buy as a gift certificate"):
    """Private hire spa builder with group size price tiers and weekday or weekend rates. Added 29 Dec 2026.
    packages: list of [label, hours, includes, [[min guests, max guests, weekday pp, weekend pp], ...]].
    addons: list of [label, price per person]."""
    po = "".join(f'<option value="{i}">{p[0]}</option>' for i, p in enumerate(packages))
    go = "".join(f'<option value="{n}"{" selected" if n == 4 else ""}>{n} guests</option>' for n in range(2, 13))
    xo = "".join(f'<label style="display:flex;gap:8px;align-items:center;font-weight:400;margin:6px 0"><input type="checkbox" class="xs" value="{i}" style="width:auto"> {x[0]} (+\u00a3{x[1]} each)</label>' for i, x in enumerate(addons))
    html = f'''<section class="wrap"><div class="panel grid2"><div>
<label for="pk" style="margin-top:0">Choose your private spa</label><select id="pk">{po}</select>
<label for="pp">How many in your group?</label><select id="pp">{go}</select>
<label for="dy">When?</label><select id="dy"><option value="0">Weekday</option><option value="1">Weekend</option></select>
<label>Add extras</label>{xo}</div>
<div aria-live="polite"><p class="muted small" style="margin:0">Your private spa</p><p class="big" id="pr"></p><p class="small" id="pe"></p><p class="small" id="in"></p><p class="small">Next available date: <b>{slot}</b></p>
<p style="display:flex;gap:10px;flex-wrap:wrap"><button class="btn" id="bk">{book_label}</button><button class="btn o" id="gv">{voucher_label}</button></p><p id="ok" class="tag" hidden style="margin-top:12px"></p></div></div></section>
<script>
const $=id=>document.getElementById(id);const P={json.dumps(packages)};const X={json.dumps(addons)};
function tot(){{const p=P[+$("pk").value],n=+$("pp").value,w=+$("dy").value;const t=p[3].find(r=>n>=r[0]&&n<=r[1])||p[3][p[3].length-1];let e=t[2+w];document.querySelectorAll(".xs").forEach(c=>{{if(c.checked)e+=X[+c.value][1]}});return [p,n,e,e*n,w]}}
function draw(){{const [p,n,e,t,w]=tot();$("pr").textContent="\u00a3"+t.toLocaleString("en-GB");$("pe").textContent="\u00a3"+e+" per person for "+n+", "+(w?"weekend":"weekday")+", "+p[1]+". The whole spa is yours.";$("in").textContent="Includes: "+p[2];$("ok").hidden=true}}
["pk","pp","dy"].forEach(i=>$(i).oninput=draw);document.querySelectorAll(".xs").forEach(c=>c.onchange=draw);
$("bk").onclick=()=>{{const [p,n]=tot();$("ok").hidden=false;$("ok").textContent="Held: "+p[0]+" for "+n+", {slot}. We'll confirm by email."}};
$("gv").onclick=()=>{{const [p,n,e,t]=tot();$("ok").hidden=false;$("ok").textContent="Gift certificate for "+p[0]+" ("+n+" guests, \u00a3"+t.toLocaleString("en-GB")+") ready to send by email straight away."}};draw();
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
    garage("sunnyside",
           [["Full service", 189, 3, "Oil, filters, plugs where due and a full safety check."], ["Interim service", 129, 2, "Oil and filter change with a safety check."],
            ["MOT preparation check", 45, 1, "We check and fix what would fail before your MOT."], ["Clutch replacement", 495, 6, "Parts and labour for most cars, quote fixed before we start."],
            ["Diagnostics", 55, 1, "Fault codes read and explained, with a fixed quote for the repair."]],
           [["Up to 1.6 litres", 0], ["1.6 to 2.0 litres", 20], ["Over 2.0 litres or van", 45]],
           [["Air conditioning regas", 65], ["Brake fluid change", 45], ["Wheel alignment check", 30]],
           "Monday 5 January, 8.30am, 22 Gordon Street")
    garage("lochrin",
           [["Annual service", 144, 3, "Our full annual service, not just an inspection, with a written report."], ["Engine service", 105, 2, "Engine oil, filters and checks to the manufacturer schedule."],
            ["Oil service", 85, 1, "Oil and oil filter change with a quick check over."], ["MOT", 54.85, 1, "MOT while you wait at our Tollcross test centre."],
            ["ADAS calibration", 180, 2, "Camera and sensor calibration after a windscreen or alignment job."]],
           [["Up to 1.6 litres", 0], ["1.6 to 2.0 litres", 25], ["Over 2.0 litres", 50]],
           [["Add an MOT", 45], ["Winter check", 25], ["Laser tracking", 40]],
           "Monday 5 January, 8am, Lochrin Place")
    garage("mhautos",
           [["Full service", 199, 3, "Serviced to manufacturer specification, based on age and mileage."], ["Interim service", 139, 2, "Oil, filter and safety checks between full services."],
            ["MOT test", 54.85, 1, "Class 4 MOT at our Corstorphine workshop."], ["Wheel alignment", 49, 1, "Alignment check and adjustment with a printout."],
            ["EV health check", 79, 1, "Battery and systems check by our EV technicians."]],
           [["Up to 1.6 litres or EV", 0], ["1.6 to 2.0 litres", 20], ["Over 2.0 litres or van", 40]],
           [["Add an MOT", 45], ["Air conditioning regas", 60], ["Courtesy car", 0]],
           "Monday 5 January, 8am, St Ninians Drive")
    garage("cumming",
           [["Full service", 179, 3, "Bosch Car Service full service with a stamped service book."], ["Interim service", 119, 2, "Oil, filter and safety check between full services."],
            ["MOT test", 54.85, 1, "MOT testing at our Pollokshaws test centre."], ["Engine diagnostics", 60, 1, "Engine management fault codes read and explained."],
            ["Tyres and exhaust check", 0, 1, "Free check with a fixed quote for anything needed."]],
           [["Up to 1.6 litres", 0], ["1.6 to 2.0 litres", 20], ["Over 2.0 litres", 40]],
           [["Add an MOT", 45], ["Pick up and delivery", 20], ["Air conditioning regas", 60]],
           "Monday 5 January, 8.30am, Cogan Street")
    gym("citypark",
        {"Monday": [["6:30am", "Shift", "Shift studio", 4], ["12:15pm", "Lift (female only group PT)", "Lift studio", 2], ["6:00pm", "Reformer", "Reformer studio", 0], ["7:15pm", "Recover yoga", "Recover studio", 6]],
         "Tuesday": [["7:00am", "Lift (female only group PT)", "Lift studio", 3], ["12:15pm", "Shift", "Shift studio", 5], ["6:30pm", "Mat Pilates", "Recover studio", 4]],
         "Wednesday": [["6:30am", "Shift", "Shift studio", 2], ["6:00pm", "Lift (female only group PT)", "Lift studio", 1], ["7:15pm", "Reformer", "Reformer studio", 3]],
         "Thursday": [["7:00am", "Reformer", "Reformer studio", 2], ["12:15pm", "Shift", "Shift studio", 6], ["6:30pm", "Recover yoga", "Recover studio", 5]],
         "Saturday": [["9:00am", "Shift", "Shift studio", 3], ["10:15am", "Mat Pilates", "Recover studio", 4]]},
        [["Gym membership", 32, "a month", "Rolling monthly, main gym and studios when sessions aren't running."], ["Wellness membership", 45, "a month", "Gym plus Shift, Recover and Mat Pilates classes."],
         ["Female only group PT", 99, "a month", "Lift sessions with a coach, three times a week."], ["121 personal training", 40, "a session", "One to one with a Level 3 personal trainer."]])
    gym("mkhealthhub",
        {"Monday": [["6:30am", "Small group PT", "Snowhill, Birmingham", 3], ["12:30pm", "Reformer Pilates", "MK Reformed, Snowhill", 2], ["6:00pm", "Small group PT", "Cranmore, Solihull", 4]],
         "Tuesday": [["7:00am", "Small group PT", "Cranmore, Solihull", 2], ["12:30pm", "Small group PT", "Snowhill, Birmingham", 5], ["6:30pm", "Reformer Pilates", "MK Reformed, Snowhill", 0]],
         "Wednesday": [["6:30am", "Small group PT", "Snowhill, Birmingham", 2], ["6:00pm", "Small group PT", "Cranmore, Solihull", 3]],
         "Thursday": [["7:00am", "Reformer Pilates", "MK Reformed, Snowhill", 4], ["12:30pm", "Small group PT", "Snowhill, Birmingham", 3], ["6:30pm", "Small group PT", "Cranmore, Solihull", 2]],
         "Saturday": [["8:30am", "Small group PT", "Snowhill, Birmingham", 5], ["9:30am", "Small group PT", "Cranmore, Solihull", 4]]},
        [["6 week challenge", 199, "for 6 weeks", "Small group PT with nutrition coaching, at either hub."], ["Small group PT", 179, "a month", "Unlimited small group sessions at Birmingham or Solihull."],
         ["Reformer Pilates", 99, "a month", "Eight reformer classes a month at MK Reformed."], ["1 to 1 personal training", 55, "a session", "One to one with your own coach."]],
        trial_label="Book a free taster session")
    gym("unique1",
        {"Monday": [["6:30am", "Spin", "Studio", 6], ["12:30pm", "Circuits", "Studio", 4], ["6:30pm", "Boxfit", "Studio", 3], ["7:30pm", "Legs, bums and tums", "Studio", 5]],
         "Tuesday": [["7:00am", "HIIT", "Studio", 5], ["6:30pm", "Spin", "Studio", 2], ["7:30pm", "Kettlebells", "Studio", 4]],
         "Wednesday": [["6:30am", "Spin", "Studio", 3], ["6:30pm", "Circuits", "Studio", 0], ["7:30pm", "Yoga", "Studio", 6]],
         "Thursday": [["7:00am", "HIIT", "Studio", 4], ["6:30pm", "Boxfit", "Studio", 5], ["7:30pm", "Spin", "Studio", 3]],
         "Saturday": [["9:00am", "Circuits", "Studio", 6], ["10:00am", "Spin", "Studio", 4]]},
        [["1 month", 35, "a month", "No contract, no joining fee. All equipment, classes and changing rooms."], ["1 year", 300, "a year", "Twelve months for the price of about eight and a half."],
         ["1 week", 15, "a week", "Try us for a week with full access."], ["1 day", 7.5, "a day", "A single visit, all equipment included."]],
        trial_label="Book a free class")
    # Batch 7, 25 Dec 2026: estate agents (Tiverton, Dereham) and accountants (Norwich, Exeter)
    valuation("diamond",
              [["Tiverton, EX16", 139000, 580], ["Pinhoe and east Exeter, EX4", 155000, 650], ["Cullompton, EX15", 140000, 590],
               ["Bampton and Exe Valley", 150000, 600], ["Crediton, EX17", 150000, 600], ["Exeter city, EX1 and EX2", 165000, 700]],
              {"*": "Monday 4 January, 10:30"})
    valuation("homeworks",
              [["Dereham, NR19", 145000, 560], ["Toftwood, NR19", 135000, 540], ["Swanton Morley, NR20", 150000, 560],
               ["Mattishall, NR20", 155000, 570], ["Shipdham, IP25", 140000, 540], ["Watton, IP25", 135000, 530]],
              {"*": "Tuesday 5 January, 11:00"}, book_label="Book my free valuation")
    quote("sexty",
          [["Limited company", [105, 150, 220, 330]], ["Sole trader", [50, 70, 110, 160]], ["Partnership", [80, 115, 170, 250]],
           ["Charity or not for profit", [90, 130, 190, 280]], ["Farm or agricultural business", [95, 140, 205, 300]]],
          [["Bookkeeping", 85], ["Payroll", 35], ["VAT returns", 35], ["Management accounts", 75]],
          consult="Free consultation")
    quote("mjsmith",
          [["Limited company", [110, 155, 225, 340]], ["Sole trader", [50, 72, 110, 165]], ["Partnership", [80, 115, 170, 255]],
           ["Landlord with rental income", [40, 60, 90, 135]], ["Making Tax Digital for income tax", [45, 65, 95, 140]]],
          [["Bookkeeping in Xero or QuickBooks", 90], ["Payroll", 35], ["VAT returns", 35], ["Fee protection", 8]],
          consult="Free initial consultation")
    # Batch 8, 28 Dec 2026: dentists and aesthetics (Harrogate)
    menu("hookstone",
         [["New patient consultation", [["Consultation with X rays", 82]], "From your published fee guide. Kids go free with a registered parent."],
          ["Routine exam", [["Exam with X rays", 62]], "From your published fee guide."],
          ["Hygiene appointment", [["Maintenance hygiene", 76], ["Gum disease management, per session", 131]], "From your published fee guide."],
          ["White fillings", [["From", 197]], "Sample starting price; your estimate is confirmed at your visit."],
          ["Composite bonding", [["Per tooth, from", 380]], "Sample starting price per tooth."],
          ["Teeth whitening", [["From", 350]], "Sample starting price."],
          ["Dental implant", [["Per tooth, from", 3300]], "0% finance over 12 months available, subject to status."]],
         "Tuesday 5 January, 9:15am", book_label="Book this appointment", finance=True)
    menu("coppiceview",
         [["New patient consultation", [["Adult", 90], ["Child", 45]], "From your published patient services guide."],
          ["Denplan Essentials membership", [["Per month", 21]], "Two check ups and two hygiene visits a year, plus 10% off treatment."],
          ["Hygienist visit", [["Direct access, no registration needed", 135]], "From your published patient services guide."],
          ["Tooth whitening", [["Whitening", 395]], "From your published patient services guide."],
          ["Crowns", [["From", 640]], "Sample starting price; members save 10%."],
          ["Dental implant", [["Per tooth, from", 3000]], "Your dentist confirms a detailed estimate first."]],
         "Monday 4 January, 8:30am, Kings Road", book_label="Book this appointment", finance=True)
    menu("chapel",
         [["Anti-wrinkle", [["One area", 180], ["Two areas", 210], ["Three areas", 240], ["Four areas", 270]], "From your published prices, with a free review two weeks later."],
          ["Dermal filler", [["Lip augmentation", 195], ["1ml", 195], ["2ml", 395], ["3ml contouring package", 445]], "From your published prices."],
          ["Advanced anti-wrinkle", [["Bunny lines", 180], ["Masseter", 230], ["Platysmal bands", 370]], "From your published prices."],
          ["Vitamin injections", [["Single B12 injection", 30], ["Course of 5 B12 injections", 120]], "From your published prices."]],
         "Saturday 9 January, 10:00, The Old Chapel", book_label="Book this treatment")
    concern("harrogateaes",
            [["Frown lines or forehead lines", "Injectable anti-wrinkle", "Softens expression lines while keeping a natural look.", 190],
             ["Lost volume or thin lips", "Dermal fillers", "Restores shape and volume with carefully placed filler.", 250],
             ["Loose skin on the jaw or neck", "HIFU skin lifting", "Lifts and tightens without needles or downtime.", 350],
             ["Redness, thread veins or sun damage", "IPL or thread vein removal", "Clears redness and pigmentation over a short course.", 150],
             ["Dull or tired skin", "Advanced facial or skin peel", "Brighter, smoother skin in one visit.", 85]],
            "Tuesday 5 January, Harrogate town centre")
    # Batch 9, 29 Dec 2026: hair (Horsforth and Chapel Allerton in Leeds, Bishopston in Bristol) and spas (Sandbach, Orston)
    salon("epiphany", ["81 New Road Side, Horsforth"],
          [["Ladies cut", [45, 45, 45], 45], ["Blow dry", [30, 34, 38], 40], ["Root colour", [57, 57, 57], 75],
           ["Full head colour", [70, 80, 90], 105], ["Balayage or ombre", [110, 125, 140], 180], ["Gents cut", [32, 32, 32], 30]],
          {"81 New Road Side, Horsforth": "Wednesday 10:30"})
    salon("roryjames", ["112 Long Row, Horsforth"],
          [["Cut and finish", [30, 34, 38], 60], ["Blow dry and finish", [30, 33, 36], 45], ["Global colour", [48, 55, 62], 90],
           ["Full head highlights", [70, 80, 90], 150], ["Balayage", [85, 98, 110], 180], ["Gents cut", [25, 25, 25], 30]],
          {"112 Long Row, Horsforth": "Wednesday 11:00"})
    salon("bloggs", ["288 Gloucester Road, Bishopston"],
          [["Cut and finish", [55, 60, 65], 60], ["Blow dry", [25, 32, 40], 40], ["Root touch up", [59, 64, 69], 75],
           ["Full head colour", [70, 78, 86], 105], ["Toning", [20, 20, 20], 20], ["Gents cut", [38, 38, 38], 30]],
          {"288 Gloucester Road, Bishopston": "Thursday 9:30"})
    salon("above", ["First floor, 102 Harrogate Road"],
          [["Short cut", [35, 35, 35], 30], ["Long cut", [40, 40, 40], 45], ["Precision blend", [22, 22, 22], 30],
           ["Head shave", [20, 20, 20], 20], ["Kids cut (6 to 13)", [22, 22, 22], 30], ["Teens cut (14 to 18)", [26, 26, 26], 30]],
          {"First floor, 102 Harrogate Road": "Wednesday 12:15"})
    spaday("youspa",
           [["Afternoon Escape Spa", 75, 3, "use of the spa, a 30 minute treatment and refreshments"],
            ["Afternoon Tea Spa", 95, 3, "use of the spa, a 30 minute treatment and afternoon tea"],
            ["Pamper and Prosecco", 65, 2, "a back, neck and shoulder massage, an express facial and a glass of Prosecco"],
            ["Mum To Be", 85, 2, "a pregnancy massage and a facial"]],
           [["Dr. Hauschka facial", 35], ["Hopi ear candles", 20], ["Reflexology", 25]],
           "Saturday 9 January, Sandbach")
    privatespa("scentedgarden",
               [["Celebration Wellness Day", "9.30am to 6pm", "morning tea, lunch platters, afternoon cake, a guided relaxation session and a 30 minute treatment each",
                 [[2, 2, 300, 325], [3, 3, 250, 275], [4, 5, 200, 220], [6, 12, 180, 195]]],
                ["Half Day Private Spa", "3.5 hours", "pool, sauna, hot tub, fire area, morning or afternoon tea and bubbly",
                 [[2, 2, 125, 140], [3, 5, 110, 120], [6, 12, 99, 109]]]],
               [["30 minute Botanicals treatment", 38]],
               "Saturday 3 April, Orston")
    # Batch 10, 30 Dec 2026: vets (Ludlow, Bridgnorth, Leek) and physio (Chester, Cheltenham)
    petreg("teme",
           [["Cat", 20.00], ["Small dog (up to 10kg)", 19.50], ["Medium dog (10 to 20kg)", 20.50], ["Large dog (20 to 40kg)", 24.50], ["Extra large dog (over 40kg)", 28.00]],
           [["New pet health check", 50, 15, "A full nose to tail check with one of our vets"],
            ["Vaccination (first or booster)", 60, 15, "Vaccination and health check"],
            ["Nurse clinic: nails, weight or microchip", 15, 20, "A relaxed visit with one of our nurses"],
            ["Pet physiotherapy assessment", 45, 45, "An assessment with our pet physiotherapist"]],
           "routine preventative care, collected monthly by Vetsure",
           "Monday 4 January, The Casemill, Ludlow", exact=True)
    petreg("bridgnorth",
           [["Toy dog (up to 4.5kg)", 12.50], ["Small dog (4.6 to 10kg)", 15.00], ["Medium dog (10.1 to 20kg)", 16.00], ["Large dog (20.1 to 40kg)", 20.00], ["Giant dog (over 40kg)", 24.00]],
           [["Consultation", 57, 15, "A full 15 minute consultation with Sarah, John, Dave or Will"],
            ["Booster and health check", 70, 15, "Annual booster with a full health check"],
            ["Puppy or kitten vaccination course", 90, 15, "The full primary vaccination course"],
            ["Rabbit vaccination (RHD1/2 and Myxomatosis)", 74, 15, "Combined rabbit vaccination"]],
           "routine preventative care plus 10% off food, treats and toys",
           "Monday 4 January, 52 Whitburn Street", exact=True)
    petreg("moorland",
           [["Dog", 15.00], ["Cat", 13.00], ["Rabbit", 9.00], ["Small pet", 7.00]],
           [["New pet health check", 48, 15, "A full health check with one of our vets"],
            ["Vaccination (first or booster)", 58, 15, "Vaccination and health check"],
            ["Nurse clinic", 18, 20, "Nails, weight checks, microchips and advice"],
            ["Puppy or kitten first visit", 40, 20, "A first check and a chat about vaccinations"]],
           "routine care (a sample plan, not a current offer)",
           "Monday 4 January, St Luke's House", exact=True)
    physio("prophysio",
           [["Back, neck or spinal pain", 0, "A full assessment with a senior physiotherapist and a personal recovery plan."],
            ["Sports or dance injury", 0, "Assessment and treatment from our sports and dance injury team."],
            ["Work related injury or claim", 0, "Assessment with a written report if you need one for your claim."],
            ["Pre or post natal", 0, "Gentle assessment and treatment before or after birth."],
            ["Foot, knee or walking pain", 1, "Biomechanical and gait analysis to find the cause."],
            ["Not sure, I'd like a full check", 2, "A Full Body MOT with one of our senior physiotherapists."]],
           [["Physiotherapy assessment", 60, 45, "a senior physiotherapist"], ["Biomechanical and gait analysis", 85, 60, "a clinical specialist"],
            ["Full Body MOT", 95, 60, "a senior physiotherapist"]],
           "Tomorrow 7:30am, Hoole")
    physio("cotswold",
           [["Back pain or spinal problems", 0, "A full assessment with a chartered physiotherapist and a home exercise plan."],
            ["Sports injury", 0, "Assessment, hands on treatment and a plan to get you back to sport."],
            ["Muscle tension or recovery", 1, "A massage treatment to ease tension and aid recovery."],
            ["Dizziness or balance problems", 2, "A balance and vestibular assessment."],
            ["Hand or wrist problem", 3, "An assessment with our hand therapist."],
            ["Not sure, I'd like advice", 0, "Start with a physiotherapy assessment and we'll guide you."]],
           [["Physiotherapy assessment", 55, 45, "a chartered physiotherapist"], ["Massage treatment", 50, 60, "a massage therapist"],
            ["Balance and vestibular assessment", 65, 60, "a vestibular physiotherapist"], ["Hand therapy assessment", 60, 45, "a hand therapist"]],
           "Tuesday 7:30pm, Bath Road")
    physio("cheltphysio",
           [["Back or neck pain", 0, "A full assessment with a chartered physiotherapist and a home exercise plan."],
            ["Sports injury", 0, "Assessment and treatment to get you back to your sport."],
            ["Pain during pregnancy", 0, "Gentle assessment and treatment for pregnancy related pain."],
            ["Long standing tendon pain", 1, "Shockwave therapy, often used when tendon pain hasn't settled."],
            ["Dizziness or balance problems", 2, "A vestibular rehabilitation assessment."],
            ["My child's injury or pain", 3, "Paediatric MSK physiotherapy for children and teenagers."],
            ["Tight or tired muscles", 4, "A sports massage to ease tension."]],
           [["Physiotherapy assessment", 65, 45, "a chartered physiotherapist"], ["Shockwave therapy", 70, 30, "a physiotherapist"],
            ["Vestibular assessment", 75, 60, "a vestibular physiotherapist"], ["Paediatric physiotherapy", 65, 45, "a paediatric physiotherapist"],
            ["Sports massage", 55, 45, "a sports massage therapist"]],
           "Monday 8:30am, Bath Parade")
    # Batch 11, 31 Dec 2026: garages (Shrewsbury, Worcester) and gyms (Norwich, Derby)
    garage("rcmotors",
           [["Full service", 199, 3, "Full service to manufacturer specification with genuine or OE parts, and your online service book updated."],
            ["Interim service", 129, 2, "Oil, filter and a full safety check between full services."],
            ["DSG gearbox service", 195, 2, "DSG oil and filter change for VW, Audi, SEAT and Skoda."],
            ["MOT", 54.85, 1, "Class IV MOT for cars and light commercials."],
            ["Carbon cleaning", 89, 1, "Hy-Carbon engine clean to restore performance."]],
           [["Up to 1.6 litres", 0], ["1.6 to 2.0 litres", 20], ["Over 2.0 litres or van", 40]],
           [["Add an MOT", 45], ["Air conditioning regas", 60], ["4 wheel alignment", 49]],
           "Monday 4 January, 8.30am, Ennerdale Road")
    garage("westbury",
           [["Service", 119, 3, "Your published price from \u00a3119 all inclusive, with your online service history updated."],
            ["MOT", 54.85, 1, "MOT while you relax in our waiting area with free WiFi."],
            ["Hybrid or electric service", 149, 2, "By one of our three Level 3 hybrid and electric technicians."],
            ["Diagnostics", 60, 1, "Fault codes read and explained, with a fixed quote for the repair."],
            ["Cambelt or wetbelt replacement", 395, 5, "Parts and labour for most cars, quote fixed before we start."]],
           [["Up to 1.6 litres", 0], ["1.6 to 2.0 litres", 20], ["Over 2.0 litres", 40]],
           [["Add an MOT", 45], ["Free local collection", 0], ["Free courtesy car", 0]],
           "Monday 4 January, 8am, Featherbed Lane")
    garage("garageworcester",
           [["50 point service", 169, 3, "Good Garage Scheme 50 point check sheet, and you keep a copy."],
            ["MOT", 54.85, 1, "MOT testing at our Gregorys Mill Street workshop."],
            ["Air conditioning service", 69, 1, "Full air conditioning service with leak detection."],
            ["Diagnostics", 55, 1, "Latest diagnostic test equipment, with faults explained in plain English."],
            ["Front brake pads", 95, 1, "Pads fitted and the whole braking system checked, quote fixed before we start."]],
           [["Up to 1.6 litres", 0], ["1.6 to 2.0 litres", 20], ["Over 2.0 litres or van", 40]],
           [["Add an MOT", 45], ["Pick up and collection", 20], ["Replace cabin filter", 25]],
           "Monday 4 January, 9am, Gregorys Mill Street")
    gym("phoenix",
        {"Monday": [["6:00am", "1 to 1 gym tour", "Main gym floor", 3], ["12:30pm", "1 to 1 gym tour", "Boxing zone", 2], ["6:00pm", "FIT3D body scan and tour", "Scanner room", 1], ["8:00pm", "1 to 1 gym tour", "Main gym floor", 4]],
         "Tuesday": [["7:00am", "1 to 1 gym tour", "Main gym floor", 4], ["5:30pm", "Functional fitness intro", "Functional zone", 2], ["7:30pm", "1 to 1 gym tour", "Private cardio zone", 3]],
         "Wednesday": [["6:00am", "1 to 1 gym tour", "Main gym floor", 2], ["12:30pm", "FIT3D body scan and tour", "Scanner room", 2], ["6:30pm", "1 to 1 gym tour", "Boxing zone", 0]],
         "Thursday": [["7:00am", "Functional fitness intro", "Functional zone", 3], ["6:00pm", "1 to 1 gym tour", "Main gym floor", 4], ["9:00pm", "1 to 1 gym tour", "Main gym floor", 5]],
         "Saturday": [["8:00am", "1 to 1 gym tour", "Main gym floor", 5], ["10:00am", "FIT3D body scan and tour", "Scanner room", 3]]},
        [["Standard membership", 32.5, "a month", "No contract, free parking, open 5.30am to midnight on weekdays."], ["Premium membership", 37.5, "a month", "Everything in Standard plus 4 guest passes a month."],
         ["Student membership", 27.5, "a month", "No joining fee and 17% off the monthly direct debit."], ["Student Premium", 32.5, "a month", "Premium for students, with no joining fee."]],
        trial_label="Book my free gym tour")
    gym("thebase",
        {"Monday": [["6:15am", "Small group PT", "Coach led, strength focus", 3], ["12:15pm", "Large group PT", "Coach led, full body", 6], ["6:00pm", "Small group PT", "Coach led, strength focus", 2]],
         "Tuesday": [["6:15am", "Large group PT", "Coach led, conditioning", 5], ["9:30am", "Small group PT", "Coach led, beginners welcome", 4], ["6:30pm", "Large group PT", "Coach led, full body", 0]],
         "Wednesday": [["6:15am", "Small group PT", "Coach led, strength focus", 2], ["6:00pm", "Large group PT", "Coach led, conditioning", 7]],
         "Thursday": [["6:15am", "Large group PT", "Coach led, full body", 6], ["12:15pm", "Small group PT", "Coach led, strength focus", 3], ["6:30pm", "Small group PT", "Coach led, beginners welcome", 1]],
         "Saturday": [["8:30am", "Large group PT", "Coach led, team session", 8], ["10:00am", "Small group PT", "Coach led, strength focus", 4]]},
        [["6 Week Foundation Programme", 149, "for 6 weeks", "Coaching, accountability and lifestyle support to get you started."], ["Large group PT", 89, "a month", "Unlimited coach led large group sessions."],
         ["Small group PT", 139, "a month", "Small groups with more one to one attention from your coach."], ["Drop in session", 12, "a session", "Try a large group session before you commit."]],
        trial_label="Book a free taster session")
    print(sorted(os.listdir(OUT)))
