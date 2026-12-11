# Psycho Entwicklung Einheit 1 (v67): Gruppe, Hub, alle Karten und Fragen bei 370 px, Suche, Abkürzungen
from playwright.sync_api import sync_playwright
import json, re
errs=[]; B='http://localhost:8765/index.html'
C=json.loads(re.sub(r'^window.CONTENT = |;\s*$','',open('content.js',encoding='utf-8').read()))
ch=[c for s in C['subjects'] if s['id']=='psy' for c in s['chapters'] if c['id']=='e1'][0]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx=b.new_context(viewport={'width':370,'height':780},service_workers='block'); ctx.add_init_script("if(!localStorage.getItem('lernkiste-v1'))localStorage.setItem('lernkiste-v1',JSON.stringify({settings:{statsAsked:1,obDone:1}}))")
    pg=ctx.new_page(); pg.on('pageerror',lambda e:errs.append(str(e)))
    ovf=lambda t: errs.append(f'OVF {t}') if pg.evaluate("document.documentElement.scrollWidth")>370 else None
    pg.goto(B+'#/f/psy/u/entw'); pg.wait_for_selector('.tile'); print('gruppe:', [t.replace('\n',' | ') for t in pg.locator('.tile').all_inner_texts()]); ovf('gruppe')
    pg.goto(B+'#/f/psy/e1'); pg.reload(); pg.wait_for_selector('.mode'); print('hub:', [pg.inner_text(f'.mode >> nth={i}').replace('\n',' ') for i in range(pg.locator('.mode').count())]); ovf('hub'); pg.screenshot(path='/tmp/e1_hub.png')
    pg.goto(B+'#/f/psy/e1?read=1'); pg.reload(); pg.wait_for_selector('#rNext'); abs_=set(); n=0
    W="Math.max(0,...[...document.querySelectorAll('#view *')].filter(e=>!e.closest('.nav')).map(e=>e.getBoundingClientRect().right))"
    while True:
        n+=1; pg.wait_for_timeout(60)
        if pg.evaluate("document.documentElement.scrollWidth")>370 or pg.evaluate(W)>371: errs.append('OVF karte %d %s'%(n, pg.locator('.card').first.inner_text()[:40]))
        abs_|=set(pg.evaluate("[...document.querySelectorAll('.ab')].map(x=>x.dataset.ab)"))
        if n==12: pg.screenshot(path='/tmp/e1_read.png', full_page=True)
        if pg.locator('#rNext').is_disabled(): break
        pg.click('#rNext')
    print('gelesen', n, 'abk', sorted(abs_))
    for it in ch['items']:
        pg.goto(B+'#/f/psy/e1?q='+it['id']); pg.reload(); pg.wait_for_timeout(250); ovf('frage '+it['id'])
    print('karten', len(ch['cards']), 'fragen', len(ch['items']))
    pg.goto(B+'#/f/psy/e1?q=pe1-mc-08'); pg.reload(); pg.wait_for_timeout(300); pg.screenshot(path='/tmp/e1_mc.png'); print('mc:', pg.locator('.opt').count(), 'optionen')
    pg.goto(B+'#/suche?q=Myelinisierung'); pg.reload(); pg.wait_for_selector('.hit'); print('suche:', [h.split('\n')[1] for h in pg.locator('.hit').all_inner_texts()][:6])
    b.close()
print('errs',errs)
