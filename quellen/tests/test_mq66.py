# Psycho Entwicklung: Quizfragen – Moodlekurs mit Wochenwahl (v66)
from playwright.sync_api import sync_playwright
errs=[]; B='http://localhost:8765/index.html'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx=b.new_context(viewport={'width':370,'height':780},service_workers='block'); ctx.add_init_script("if(!localStorage.getItem('lernkiste-v1'))localStorage.setItem('lernkiste-v1',JSON.stringify({settings:{statsAsked:1,obDone:1}}))")
    pg=ctx.new_page(); pg.on('pageerror',lambda e:errs.append(str(e)))
    ovf=lambda t: errs.append(f'OVF {t}') if pg.evaluate("document.documentElement.scrollWidth")>370 else None
    pg.goto(B+'#/f/psy'); pg.wait_for_selector('.tile')
    print("psy:", [t.replace("\n"," | ") for t in pg.locator(".tile").all_inner_texts()])
    pg.click('.tile:has-text("Entwicklung")'); pg.wait_for_timeout(300); pg.click('.tile:has-text("Quizfragen")'); pg.wait_for_selector('.mode'); print('-> ', pg.url.split('#')[1], pg.inner_text('h1'))
    def modes(): return [pg.inner_text(f'.mode >> nth={i}').replace('\n',' ') for i in range(pg.locator('.mode').count())]
    print('alle:', modes()); ovf('hub'); pg.screenshot(path='/tmp/mq_hub.png')
    pg.click('[data-wk="3"]'); pg.wait_for_timeout(150); print('w3:', modes(), pg.locator('.wkchips .on').inner_text())
    pg.click('[data-n="0"]'); pg.click('.mode:has-text("Richtig / Falsch")'); pg.wait_for_selector('#tfrow')
    seen=set()
    for k in range(12):
        if not pg.locator('#tfrow').count(): break
        seen.add(pg.locator('.chips2 .tchip >> nth=1').inner_text()); pg.click('#tfrow .yes'); pg.wait_for_timeout(80)
        if k==0: pg.screenshot(path='/tmp/mq_q.png'); ovf('frage')
        nx=pg.locator('#next')
        if nx.count(): nx.click()
        pg.wait_for_timeout(80)
    print('quellen in runde:', seen); ovf('runde'); pg.screenshot(path='/tmp/mq_end.png')
    pg.goto(B+'#/f/psy/mq'); pg.reload(); pg.wait_for_selector('.mode'); print('nach runde w3:', modes()[0], '|', pg.locator('#wrong').inner_text() if pg.locator('#wrong').count() else '-')
    pg.click('[data-wk="0"]'); pg.wait_for_timeout(150); print('alle wieder:', modes()[0], '|', pg.locator('#wrong').inner_text() if pg.locator('#wrong').count() else '-')
    pg.click('#readQ'); pg.wait_for_selector('#rNext'); print('lesen:', pg.inner_text('.status').replace('\n',' '))
    pg.goto(B+'#/suche?q=Frontalcortex'); pg.reload(); pg.wait_for_selector('.hit'); print('suche:', pg.locator('.hit').first.inner_text().replace('\n',' | ')[:120])
    pg.locator('.hit').first.click(); pg.wait_for_timeout(300); print('einzel:', pg.inner_text('.qtext')[:60] if pg.locator('.qtext').count() else pg.url)
    pg.goto(B+'#/f/psy'); pg.reload(); pg.wait_for_selector('.tile'); print('psy nach:', [t.replace('\n',' | ') for t in pg.locator('.tile').all_inner_texts() if 'Entw' in t])
    b.close()
print('errs',errs)
