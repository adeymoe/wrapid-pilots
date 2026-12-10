import json, copy
base = json.load(open('_system/partners/vio-med-spa.json'))

def franchise(slug, partner, unit, units_fact, src, service, cycle, chat_faqs, chips, options, slot_hours, sms, extra_kit=None, medical="allerg|reaction|infect|pregnan|medication|rash|swell|irritat|burn"):
    c = copy.deepcopy(base)
    c.update(slug=slug, title=f"Wrapid x {partner}: bookings and rebooking for every {unit}", partner=partner)
    c["headline"] = f"Every {partner} {unit} fills its book, and keeps it full."
    c["lede"] = f"{units_fact} Each {unit} relies on clients who come back for {service} every {cycle}. Wrapid gives every location a ready made kit that answers questions, books new clients and reminds regulars to rebook on time, built once to your brand rules."
    c["kit_title"] = f"The kit each {unit} receives"
    c["kit_intro"] = "Six pieces, built once to your brand standards, then set up for each location with its own details."
    kit = [
      [f"Local {unit} page", "Address, hours, team, services and a clear Book button, in your brand, ready for local search."],
      ["Chat assistant", "Answers common questions day and night from brand approved answers. Anything about skin reactions goes to the team."],
      ["Rebooking reminders", f"Regulars get a friendly text when their next {service.split()[0]} is due, with a one tap booking link."],
      ["Missed call texts", "Unanswered calls get a text with a booking link within seconds, so busy front desks lose fewer new clients."],
      ["Review requests", "After each visit, happy clients are asked for a Google review, which helps each location rank locally."],
      ["Weekly owner report", "Each owner gets a simple weekly summary: new clients, rebookings, missed calls followed up and new reviews."]]
    if extra_kit: kit[0] = extra_kit
    c["kit"] = kit
    c["flow"] = [["Brand kit, once", "You share brand rules and approved wording one time."],
                 [f"Short form per {unit}", "Each owner sends address, hours, team and booking link."],
                 ["We build and test", "The owner reviews a preview. Nothing goes live without approval."],
                 ["Live in 72 hours", "Everything works from day one, and we look after it monthly."]]
    s = c["sample"]; s["title"] = f"A {unit}'s assistant, answering at 10pm"
    s["paras"] = [f"This sample shows the assistant a {partner} location would get. It uses example details. Try asking about prices, first visits or booking."]
    s["bot_name"] = f"Sample {partner} concierge"
    ch = s["chat"]; ch["greeting"] = f"Hi, welcome. I can answer questions about {service}, first visits and booking."
    ch["chips"] = chips; ch["chips_after"] = [chips[-1], chips[0]]; ch["faqs"] = chat_faqs; ch["medical"] = medical
    ch["handoff"] = "That’s a question for our trained team, so I won’t guess. I’ve passed it on and they’ll reply on the next working day."
    ch["book_reply"] = "Great. Choose a time below and you’ll get a text confirmation straight away."
    ch["fallback"] = "I can help with services, opening hours, first visits and booking. For anything else, I’ll pass your question to the team."
    c["sample2"] = {"kind": "sms", "title": "Bringing regulars back on time",
        "paras": [f"Most of a {unit}'s income comes from regulars. When a client is due for their next visit, they get a friendly reminder with a booking link, so fewer slip away."],
        "when": sms["when"], "from": partner, "from_line": "Sample location", "event": "Rebook due",
        "sms1": sms["sms1"], "sms2": sms["sms2"], "reply": sms["reply"]}
    c["slot_hours"] = slot_hours
    c["gains"] = [["More rebookings per location", "Automatic reminders bring regulars back on schedule, which is where most recurring revenue comes from."],
                  ["Faster ramp for new owners", "New locations capture bookings and reviews from opening day."],
                  ["Brand consistency", "Every location uses the same approved wording and flows, set once by your team."],
                  ["Visibility", "Weekly reports per location show who is converting and who needs support."]]
    c["offer_title"] = "Start with one location"
    c["offer_intro"] = f"We would set up the full kit for one {unit} at no cost, so you can judge the results before any wider rollout."
    c["terms"] = [["Free pilot", f"One {unit}, full kit, live within 72 hours of handover."],
                  ["Your approval at every step", "Nothing goes live without sign off from your team and the owner."],
                  ["Light on data", "The kit uses names, contact details and appointment times only."],
                  ["Next step", "A 20 minute call with your operations or marketing lead."]]
    c["sources"] = [src]
    t = c["tour"]; t["intro"] = {"title": f"Welcome, {partner}", "text": f"This page shows how Wrapid could help every {partner} {unit} book new clients and keep regulars coming back. As you scroll, I’ll explain each part in plain language."}
    st = {x["id"]: x for x in t["steps"]}
    st["headline"]["text"] = f"Every {unit} depends on new clients finding it and regulars coming back on time. We would give each location the same ready made kit to do both, without extra work for your team."
    st["lede"]["title"] = "Why this matters"; st["lede"]["text"] = f"{service.capitalize()} bring clients back every {cycle}. When a regular forgets to rebook, that income quietly disappears. Automatic reminders fix that."
    st["kit"]["title"] = f"What each {unit} gets"
    st["kit"]["text"] = "These six boxes are the kit: a local page, an assistant that answers questions, rebooking reminders, texts for missed calls, review requests and a weekly report for the owner."
    st["flow"]["text"] = f"You share your brand rules once. Each owner sends a short form, we build and test, the owner approves, and it goes live within 72 hours."
    st["sample"]["text"] = "Next to this text is a working sample of the assistant. It uses made up details. Questions about reactions or sensitivities are always passed to the team."
    st["sample-widget"]["text"] = "Tap a suggestion or type a question, the way a client would late at night, and watch it answer in seconds."
    st["sample2"]["label"] = "Rebooking"; st["sample2"]["title"] = "Bringing regulars back"
    st["sample2"]["text"] = "This shows the reminder a regular gets when their next visit is due. It is one of the simplest ways to protect recurring income."
    st["sample2-widget"]["label"] = "The reminder"; st["sample2-widget"]["title"] = "What the client receives"
    st["sample2-widget"]["text"] = "Press Replay to watch the reminder arrive and the client book."
    st["gains"]["title"] = f"What {partner} gets from this"
    st["gains"]["text"] = "These four points are the benefits for you: more rebookings, faster ramp for new owners, consistent branding and clear reporting by location."
    st["offer"]["text"] = f"We would start with one {unit} for free, so you can see the results before deciding anything else. The next step is a short call."
    json.dump(c, open(f'_system/partners/{slug.replace("partner-","")}.json', 'w'), indent=1, ensure_ascii=False)

H = {"Mon": [[10, 19]], "Tue": [[10, 19]], "Wed": [[10, 19]], "Thu": [[10, 19]], "Fri": [[9, 18]], "Sat": [[9, 16]]}
lash_faqs = [
 {"k": ["fill", "refill", "how often", "weeks"], "a": "Most clients come back for a fill every two to three weeks to keep their lashes full."},
 {"k": ["first", "new", "full set", "how long"], "a": "A first full set takes longer than a fill. The exact time is shown when you book."},
 {"k": ["price", "cost", "membership"], "a": "Prices vary by location and set style. Ask about memberships, which make regular fills easier."},
 {"k": ["hour", "open", "weekend"], "a": "This sample location is open Monday to Saturday, and online booking is open any time."},
 {"k": ["lift", "tint", "brow"], "a": "Yes, lash lifts and tints are available too. Your stylist can recommend the best option."}]
franchise("partner-deka-lash", "Deka Lash", "studio", "Deka Lash has grown to more than 100 studios.",
  ["IFPG top beauty franchises list, April 2026 (Deka Lash 100+ units)", "https://www.ifpg.org/top-franchises/hair-care-beauty-salons-franchise"],
  "lash extensions and fills", "two to three weeks", lash_faqs, ["How often do I need a fill?", "How much is a full set?", "Book a first visit"],
  ["Full set, classic", "Full set, volume", "Lash fill", "Lash lift and tint", "Not sure yet"], H,
  {"when": "Day 16 after last visit, 10:05 am", "sms1": "Hi Maya, your lashes are due for a fill soon. Book your usual time with Jess here: deka.example/rebook", "sms2": "Fills booked within three weeks keep your set looking full.", "reply": "Booked for Saturday, thanks!"})
franchise("partner-lash-lounge", "The Lash Lounge", "salon", "The Lash Lounge has 129 locations and recently opened its first co-branded salon.",
  ["IFA member news, The Lash Lounge (129 locations, co-branded opening 2026)", "https://www.franchise.org/?p=536537"],
  "lash extensions and fills", "two to three weeks", lash_faqs, ["How often do I need a fill?", "Do you do lash lifts?", "Book a first visit"],
  ["Full set, classic", "Full set, volume", "Lash fill", "Lash lift and tint", "Not sure yet"], H,
  {"when": "Day 15 after last visit, 9:40 am", "sms1": "Hi Tara, it’s almost time for your lash fill. Grab your usual Thursday slot here: lashlounge.example/rebook", "sms2": "Reply STOP to opt out of reminders.", "reply": "Perfect, booked!"})
franchise("partner-uni-k-wax", "Uni K Wax", "center", "Uni K Wax operates a growing network of waxing centers.",
  ["IFPG top beauty franchises list, April 2026 (Uni K Wax)", "https://www.ifpg.org/top-franchises/hair-care-beauty-salons-franchise"],
  "waxing services", "four to six weeks",
  [{"k": ["often", "weeks", "how long between"], "a": "Most clients come back every four to six weeks, which keeps hair growth in a regular cycle."},
   {"k": ["first", "new", "prepare", "grow"], "a": "For a first visit, let hair grow a little so the wax can grip. Your specialist will guide you."},
   {"k": ["price", "cost", "membership", "package"], "a": "Prices depend on the area and location. Ask about packages for regular visits."},
   {"k": ["hour", "open", "weekend"], "a": "This sample center is open Monday to Saturday, and online booking is open any time."},
   {"k": ["men", "male"], "a": "Yes, we wax for both men and women."}],
  ["How often should I wax?", "First visit tips?", "Book a first visit"],
  ["Brows", "Face", "Legs", "Bikini", "Not sure yet"], H,
  {"when": "Day 28 after last visit, 11:15 am", "sms1": "Hi Dana, it’s about four weeks since your last wax, the perfect time to come back. Book here: unikwax.example/rebook", "sms2": "Staying on schedule makes each visit quicker and smoother.", "reply": "Booking now, thank you"})
franchise("partner-my-salon-suite", "My Salon Suite", "suite location", "My Salon Suite reached 365 locations as of 2025, up 49% over three years.",
  ["Entrepreneur franchise directory, My Salon Suite (365 units, 2025)", "https://entrepreneur.com/franchises/directory/my-salon-suite/334381"],
  "hair, nail and beauty appointments", "few weeks",
  [{"k": ["suite", "rent", "lease", "own salon"], "a": "Each suite is a private salon for an independent professional. Ask about available suites at this location."},
   {"k": ["price", "cost"], "a": "Each professional sets their own prices. Their booking page shows them."},
   {"k": ["hour", "open", "weekend"], "a": "Professionals set their own hours, and online booking is open any time."},
   {"k": ["service", "hair", "nail", "lash", "brow"], "a": "This location has professionals offering hair, nails, lashes, brows and more."}],
  ["Are any suites available?", "What services are here?", "Book an appointment"],
  ["Hair", "Nails", "Lashes or brows", "Skin", "Not sure yet"], H,
  {"when": "Five weeks after last visit, 6:20 pm", "sms1": "Hi Lena, it’s been five weeks since your last colour with Ari. Want your usual Friday slot? suite.example/ari", "sms2": "Reply STOP to opt out.", "reply": "Yes please, Friday works"},
  extra_kit=["Pro page for every suite owner", "Each professional gets a simple branded page with services, prices and a Book button, set up in a day."])
print("ok")
