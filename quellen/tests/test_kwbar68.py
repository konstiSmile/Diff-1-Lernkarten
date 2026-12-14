# v68: Begriffe-Leiste schließen per ✕, Tippen daneben, Wischen, nächste Frage
from playwright.sync_api import sync_playwright
errs = []; B = 'http://localhost:8765/index.html'
INIT = "if(!localStorage.getItem('lernkiste-v1'))localStorage.setItem('lernkiste-v1',JSON.stringify({settings:{statsAsked:1,obDone:1}}));"
def ok(c, m):
    print(('OK  ' if c else 'FEHLER ') + m)
    if not c: errs.append(m)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    ctx = b.new_context(viewport={'width': 390, 'height': 780}, service_workers='block', has_touch=True); ctx.add_init_script(INIT)
    pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(str(e)))
    def start():
        pg.goto(B + '#/'); pg.wait_for_timeout(150); pg.goto(B + '#/f/psy/d1'); pg.wait_for_selector('.mode')
        pg.locator('.mode').nth(2).click(); pg.wait_for_selector('.kwbtn')
    def on():
        pg.click('.kwbtn'); pg.wait_for_selector('.kwbar')
        ws = pg.evaluate("[...document.querySelectorAll('.card .kw')].map(x=>x.textContent)")
        i = [k for k, w in enumerate(ws) if len(w) >= 8][0]
        pg.locator('.card .kw').nth(i).click(); pg.wait_for_selector('#kwExpl')
    nbars = lambda: pg.locator('.kwbar').count()
    start(); on()
    pg.screenshot(path='/home/claude/kwbar68.png')
    ok(pg.locator('.kwbar .kwx').is_visible(), '✕ sichtbar')
    pg.click('.kwbar .kwx'); pg.wait_for_timeout(250); ok(nbars() == 0, '✕ schließt')
    on(); pg.click('#kwExpl'); pg.wait_for_selector('.pvwrap'); pg.locator('.pvok').first.click(); pg.wait_for_timeout(200)
    ok(nbars() == 1, 'nach Erklärung bleibt Leiste offen')
    prog = pg.inner_text('.lhead') if pg.locator('.lhead').count() else ''
    pg.mouse.click(195, 30); pg.wait_for_timeout(250)
    ok(nbars() == 0, 'Tippen daneben schließt')
    ok(pg.locator('#tfrow button.picked, #fb *').count() == 0, 'dabei nicht geantwortet')
    on(); pg.locator('.card').click(position={'x': 10, 'y': 10}); pg.wait_for_timeout(200)
    ok(nbars() == 1, 'Tippen in die Karte lässt Leiste offen')
    # Wischen nach unten
    bb = pg.locator('.kwbar').bounding_box(); x, y = bb['x'] + 40, bb['y'] + 30
    pg.evaluate("""([x,y])=>{const el=document.querySelector('.kwbar');const t=(n,yy)=>el.dispatchEvent(new TouchEvent(n,{bubbles:true,touches:n==='touchend'?[]:[new Touch({identifier:1,target:el,clientX:x,clientY:yy})]}));t('touchstart',y);t('touchmove',y+40);t('touchmove',y+90);t('touchend',y+90);}""", [x, y])
    pg.wait_for_timeout(250); ok(nbars() == 0, 'Wischen schließt')
    # Überspringen → nächste Frage, keine Leiste übrig
    on(); pg.click('.kwbar .kwx'); pg.wait_for_timeout(100)
    pg.click('.kwbtn'); pg.wait_for_selector('.kwbar')
    pg.evaluate("document.querySelector('#skip').click()"); pg.wait_for_timeout(300)
    ok(nbars() == 0, 'nächste Frage: keine alte Leiste')
    pg.click('.kwbtn'); pg.wait_for_timeout(150); ok(nbars() == 1, 'neue Frage: Modus geht wieder an')
    pg.click('.kwbtn'); pg.wait_for_timeout(150); ok(nbars() == 0, 'Lupe schließt wieder')
    b.close()
print('FEHLER:', errs) if errs else print('ALLES GRÜN')
