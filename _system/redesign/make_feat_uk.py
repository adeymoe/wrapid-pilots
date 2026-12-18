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
    print(sorted(os.listdir(OUT)))
