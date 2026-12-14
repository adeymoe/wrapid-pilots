import os,re
D=os.path.dirname(__file__);R=os.path.dirname(os.path.dirname(D))
css=open(f'{D}/demo.css').read();head=open(f'{D}/head.html').read()
for src,slug in [("2301.html","2301-plastic-surgery-estimator"),("lash.html","lash-studio-hiring"),("msst.html","my-salon-suite-texas-leasing"),("bn.html","bare-necessities-redesign"),("skyn.html","skyn-lab-website"),("lure.html","lure-salon-price-guide"),("redstella.html","red-stella-stylist-match"),("laserlounge.html","laser-lounge-client-progress"),("spasway.html","spa-sway-spa-day-builder"),("alite.html","alite-laser-instant-pricing"),("georgetown.html","georgetown-plastic-surgery-website"),("creative.html","creative-dentistry-smile-plan"),("yeung.html","yeung-institute-online-consultation"),("austinskin.html","austin-skin-online-check-in"),("vibrant.html","vibrant-med-spa-miradry-guide"),("sanctuary.html","sanctuary-spa-facial-finder"),("dallure.html","dallure-medspa-website"),("sheena.html","spa-by-sheena-tattoo-removal")]:
    t=open(f'{D}/{src}').read();lines=t.split("\n",2)
    title=lines[0].replace("TITLE: ","");notice=lines[1].replace("NOTICE: ","");body=lines[2]
    html=f'<!DOCTYPE html><html lang="en"><head>{head}<title>{title}</title><style>{css}</style></head><body><div class="notice" role="note">{notice}</div>{body}<footer class="wrap">Concept by <a href="https://wrapid-pilots.vercel.app/">Wrapid Solutions</a>, hello@wrapidsolutions.co.uk</footer></body></html>'
    os.makedirs(f'{R}/{slug}',exist_ok=True);open(f'{R}/{slug}/index.html','w').write(html);print(slug)
