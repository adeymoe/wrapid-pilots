import os,re
D=os.path.dirname(__file__);R=os.path.dirname(os.path.dirname(D))
css=open(f'{D}/demo.css').read();head=open(f'{D}/head.html').read()
for src,slug in [("2301.html","2301-plastic-surgery-estimator"),("lash.html","lash-studio-hiring"),("msst.html","my-salon-suite-texas-leasing"),("bn.html","bare-necessities-redesign"),("skyn.html","skyn-lab-website")]:
    t=open(f'{D}/{src}').read();lines=t.split("\n",2)
    title=lines[0].replace("TITLE: ","");notice=lines[1].replace("NOTICE: ","");body=lines[2]
    html=f'<!DOCTYPE html><html lang="en"><head>{head}<title>{title}</title><style>{css}</style></head><body><div class="notice" role="note">{notice}</div>{body}<footer class="wrap">Concept by <a href="https://wrapid-pilots.vercel.app/">Wrapid Solutions</a>, hello@wrapidsolutions.co.uk</footer></body></html>'
    os.makedirs(f'{R}/{slug}',exist_ok=True);open(f'{R}/{slug}/index.html','w').write(html);print(slug)
