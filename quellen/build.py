import re, json, os, shutil, importlib, datetime
from bs4 import BeautifulSoup
import tex

OUT = os.environ.get('LERNKISTE_OUT', '/home/claude/out2')
shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT)
VERSION = datetime.date.today().isoformat() + '.1'
NAME = 'Konstis Lernkiste'

# ---------------------------------------------------------------- Diff 1 Karten (feste IDs)
CARD_IDS = ['reelle-zahlen', 'archimedes', 'vollstaendigkeit', 'folge', 'monotonie', 'beschraenktheit', 'monoton-beschr',
            'grenzwert', 'eindeutigkeit', 'konvergenz', 'konv-beschr', 'ungleichung', 'schrankenlemma', '1-durch-nk',
            'aequivalenzen', 'betrag', 'grenzwertsaetze', 'best-divergent', 'kehrwerte']
DIFF_KW = [
    'Körper angeordnet Archimedisch vollständig reelle Zahlen Eigenschaften', 'Archimedes archimedisch Axiom',
    'Supremum Infimum obere Schranke kleinste Schranke Vollständigkeit', 'Folge Folgenglied Index Abbildung',
    'Monotonie monoton wachsend fallend streng', 'beschränkt Schranke obere untere Beschränktheit', 'monotone Folge beschränkt',
    'Grenzwert Limes Epsilon Umgebung Konvergenz Quantoren Definition', 'Eindeutigkeit Grenzwert eindeutig',
    'konvergent divergent Nullfolge Konvergenz', 'konvergent beschränkt Kontraposition', 'Ungleichung Grenzübergang kleiner gleich',
    'Schrankenlemma Sandwich Einschnürungssatz Einschließungssatz', 'Nullfolge Schrankenlemma Potenz',
    'Äquivalenz Grenzwert Nullfolge Betrag', 'Betrag umgekehrte Dreiecksungleichung',
    'Grenzwertsätze Summe Produkt Quotient Rechenregeln', 'bestimmt divergent uneigentlich konvergent unendlich', 'Kehrwert Nullfolge unendlich']

src = open('quelle.html', encoding='utf-8').read()
soup = BeautifulSoup(src, 'html.parser')
raw = soup.select('#data .c')
assert len(raw) == len(CARD_IDS) == len(DIFF_KW), (len(raw), len(CARD_IDS))
cards, search = [], []
for i, c in enumerate(raw):
    cid = 'diff1-k1-' + CARD_IDS[i]
    q = c.select_one('.q').decode_contents(); a = c.select_one('.a').decode_contents()
    red = c['data-red'] == '1'
    cards.append(dict(id=cid, red=red, src=c['data-src'], q=tex.convert(q), a=tex.convert(a)))
    search.append(dict(s='diff1', title=c['data-src'], label='Karteikarte · Kap. 1' + (' · rot markiert' if red else ''),
                       route=f'/f/diff1/k1?c={cid}', kw=DIFF_KW[i], text=tex.plain(q) + ' — ' + tex.plain(a)))

TYPES = {'mc': 'Multiple Choice', 'tf': 'Richtig/Falsch', 'gap': 'Lückentext'}
def test_text(it):
    if it['type'] == 'mc': t = it['q'] + ' ' + ' / '.join(it['options'])
    elif it['type'] == 'tf': t = it['statement'] + (' Richtig.' if it['answer'] else ' Falsch.')
    else: t = re.sub(r'\{\{(.*?)\}\}', lambda m: m.group(1).replace('|', '/'), it['text'])
    return tex.plain(t + ' ' + it.get('expl', ''))
def conv_item(it):
    it = dict(it)
    for k in ('q', 'statement', 'text', 'expl'):
        if k in it: it[k] = tex.convert(it[k])
    if 'options' in it: it['options'] = [tex.convert(o) for o in it['options']]
    it.pop('kw', None); it.pop('placeholder', None)
    if not it.get('warn'): it.pop('warn', None)
    return it
def tests_chapter(modname, sid, cid, title, sub, placeholder):
    m = importlib.import_module(modname)
    if not placeholder:
        for it in m.ITEMS:
            search.append(dict(s=sid, title=it['src'], label=TYPES[it['type']], route=f"/f/{sid}/{cid}?q={it['id']}", kw=it.get('kw', ''), text=test_text(it)))
    return dict(id=cid, title=title, sub=sub, kind='tests', placeholder=placeholder, items=[conv_item(i) for i in m.ITEMS])

import data_pers
NOT_EXAM = 'Voraussichtlich nicht klausurrelevant'
def pers_cards(key, title, sub, num, lab=None):
    out = []
    for c in data_pers.CARDS[key]:
        cid = f"psy-pers-{key}-{c['key']}"
        out.append(dict(id=cid, red=False, src=c['src'], q=tex.convert(c['q']), a=tex.convert(c['a'])))
        search.append(dict(s='psy', title=c['src'], label=f'Karteikarte · Kap. {lab or num}', route=f'/f/psy/{key}?c={cid}', kw=c['kw'].replace(' KLAERUNG', ''), text=tex.plain(c['q']) + ' — ' + tex.plain(c['a'])))
    return dict(id=key, group='pers', title=title, sub=sub, kind='cards', placeholder=False, cards=out)
def pers_chapter(key, title, num, lab=None):
    ch = pers_cards(key, title, 'Karteikarten, Multiple Choice, Richtig/Falsch, Lückentext, Zeit-Simulation', num, lab)
    its = [i for i in data_pers.ITEMS if i['src'] == ('Teil %d · Kap. %s' % (num, lab or num))]
    for it in its:
        search.append(dict(s='psy', title=it['src'], label=TYPES[it['type']], route=f"/f/psy/{key}?q={it['id']}", kw=it.get('kw', ''), text=test_text(it)))
    ch['items'] = [conv_item(i) for i in its]
    return ch
assert len({i['id'] for i in data_pers.ITEMS}) == len(data_pers.ITEMS)

import data_diag
def diag_chapter(key, title, num):
    out = []
    for c in data_diag.CARDS[key]:
        cid = f"psy-diag-{key}-{c['key']}"
        out.append(dict(id=cid, red=False, src=c['src'], q=tex.convert(c['q']), a=tex.convert(c['a'])))
        search.append(dict(s='psy', title=c['src'], label=f'Karteikarte · Diagnostik {num}', route=f'/f/psy/{key}?c={cid}', kw=c['kw'].replace(' KLAERUNG', ''), text=tex.plain(c['q']) + ' — ' + tex.plain(c['a'])))
    its = [i for i in data_diag.ITEMS if i['src'] == 'Diagnostik · Teil %d' % num]
    for it in its:
        search.append(dict(s='psy', title=it['src'], label=TYPES[it['type']], route=f"/f/psy/{key}?q={it['id']}", kw=it.get('kw', ''), text=test_text(it)))
    return dict(id=key, group='diag', title=title, sub='Karteikarten, Multiple Choice, Richtig/Falsch, Lückentext, Zeit-Simulation', kind='cards', placeholder=False, cards=out, items=[conv_item(i) for i in its])
assert len({i['id'] for i in data_diag.ITEMS}) == len(data_diag.ITEMS)
for _k, _l in data_diag.CARDS.items(): assert len({c['key'] for c in _l}) == len(_l)

import data_quer11
quer11 = tests_chapter('data_quer11', 'quer', 'k11', 'Kapitel 11 · Gewöhnliche DGL erster Ordnung', 'Karteikarten, Multiple Choice, Richtig/Falsch, Lückentext, Zeit-Simulation', False)
quer11['group'] = 'dgl'
quer11['cards'] = []
for c in data_quer11.CARDS:
    cid = f"quer-k11-{c['key']}"
    quer11['cards'].append(dict(id=cid, red=False, src=c['src'], q=tex.convert(c['q']), a=tex.convert(c['a'])))
    search.append(dict(s='quer', title=c['src'], label='Karteikarte · Kap. 11', route=f'/f/quer/k11?c={cid}', kw=c['kw'], text=tex.plain(c['q']) + ' — ' + tex.plain(c['a'])))
assert len({c['key'] for c in data_quer11.CARDS}) == len(data_quer11.CARDS)
assert len({i['id'] for i in data_quer11.ITEMS}) == len(data_quer11.ITEMS)
quer10 = tests_chapter('data_querschnitt', 'quer', 'k10', 'Kapitel 10 · Funktionen mehrerer Veränderlicher', 'Tests zum Skript', False)
quer10['group'] = 'mv'

# ---------------------------------------------------------------- Allgemein (Mathe): ein Pool für Querschnitt und Diff 1
# Gleiche IDs in beiden Fächern → Lernstand zählt einmal; Suche/Heute fällig/Gemischt fassen über 'u' bzw. die ID zusammen.
import data_allg
def allg_chapters(sid):
    """v48: „Allgemein“ als Gruppe mit Unterbereichen; jede Karte/Frage steht in genau einem Bereich (data_allg.AREA)."""
    out = []
    for aid, title in data_allg.AREAS:
        cs = [c for c in data_allg.CARDS if sid in c['subj'] and data_allg.AREA[c['key']] == aid]
        its = [dict((k, v) for k, v in i.items() if k != 'subj') for i in data_allg.ITEMS if sid in i['subj'] and data_allg.AREA[i['id']] == aid]
        if not cs and not its: continue
        ch = dict(id=aid, group='allg', title=title, sub='Karteikarten, Multiple Choice, Richtig/Falsch, Lückentext, Zeit-Simulation', kind='tests', placeholder=False,
                  items=[conv_item(i) for i in its], cards=[])
        for c in cs:
            cid = f"allg-{c['key']}"
            ch['cards'].append(dict(id=cid, red=False, src=c['src'], q=tex.convert(c['q']), a=tex.convert(c['a'])))
            search.append(dict(s=sid, u=cid, title=c['src'], label='Karteikarte · ' + title, route=f'/f/{sid}/{aid}?c={cid}', kw=c['kw'], text=tex.plain(c['q']) + ' — ' + tex.plain(c['a'])))
        for it in its:
            search.append(dict(s=sid, u=it['id'], title=it['src'], label=TYPES[it['type']] + ' · ' + title, route=f"/f/{sid}/{aid}?q={it['id']}", kw=it.get('kw', ''), text=test_text(it)))
        out.append(ch)
    return out
quer_allg = allg_chapters('quer')
diff1_allg = allg_chapters('diff1')

diff1_chapter = tests_chapter('data_diff1', 'diff1', 'k1', 'Kapitel 1 · Folgen und Grenzwerte', 'Karteikarten, Multiple Choice, Richtig/Falsch, Lückentext, Zeit-Simulation', False)
diff1_chapter['cards'] = cards

import data_diff1_k2
diff1_k2 = tests_chapter('data_diff1_k2', 'diff1', 'k2', 'Kapitel 2 · Vollständigkeit und Konvergenz', 'Karteikarten, Multiple Choice, Richtig/Falsch, Lückentext, Zeit-Simulation', False)
diff1_k2['cards'] = []
for c in data_diff1_k2.CARDS:
    cid = f"diff1-k2-{c['key']}"
    diff1_k2['cards'].append(dict(id=cid, red=False, src=c['src'], q=tex.convert(c['q']), a=tex.convert(c['a'])))
    search.append(dict(s='diff1', title=c['src'], label='Karteikarte · Kap. 2', route=f'/f/diff1/k2?c={cid}', kw=c['kw'], text=tex.plain(c['q']) + ' — ' + tex.plain(c['a'])))
assert len({c['key'] for c in data_diff1_k2.CARDS}) == len(data_diff1_k2.CARDS)
assert len({i['id'] for i in data_diff1_k2.ITEMS}) == len(data_diff1_k2.ITEMS)

# ---------------------------------------------------------------- Rechenschemata (v64)
import data_schema
def schema_chapter(sid, cid):
    st = [dict(n=x['n'], t=x['t'], goal=tex.convert(x['goal']), satz=tex.convert(x['satz']), fall=tex.convert(x['fall'])) for x in data_schema.STEPS]
    ex = [dict(t=x['t'], h=tex.convert(x['h'])) for x in data_schema.EXTRA]
    ts = [dict(id=t['id'], src=t['src'], q=tex.convert(t['q']), steps=[dict(n=p['n'], h=tex.convert(p['h'])) for p in t['steps']]) for t in data_schema.TASKS]
    for x in data_schema.STEPS:
        search.append(dict(s=sid, title='Rechenschema · Schritt %d' % x['n'], label='Rechenschema · ' + data_schema.TITLE, route=f"/f/{sid}/{cid}?st={x['n']}", kw=x['t'], text=x['t'] + ' — ' + tex.plain(x['goal'] + ' ' + x['satz'])))
    for t in data_schema.TASKS:
        search.append(dict(s=sid, title=t['src'], label='Rechenschema · Aufgabe', route=f"/f/{sid}/{cid}?t={t['id']}", kw=t['kw'], text=tex.plain(t['q'])))
    return dict(id=cid, group='schema', title=data_schema.TITLE, sub=data_schema.SUB, kind='schema', placeholder=False, steps=st, extra=ex, tasks=ts, example='rs-dgl1-t21')
quer_schema = schema_chapter('quer', 'rs-dgl1')
quer11['rel'] = dict(href='#/f/quer/rs-dgl1', t='Rechenschema: ' + data_schema.TITLE, d='Fahrplan mit Mustersätzen und Aufgaben zum Aufdecken')

# ---------------------------------------------------------------- Psycho Entwicklung: Quizfragen aus dem Moodlekurs (v66)
import data_entw_moodle
entw_mq = tests_chapter('data_entw_moodle', 'psy', 'mq', 'Quizfragen – Moodlekurs', 'Richtig/Falsch-Aussagen aus dem Moodle-Quiz, nach Woche wählbar', False)
entw_mq['group'] = 'entw'; entw_mq['weeks'] = [dict(n=n, t=t) for n, t in data_entw_moodle.WEEKS]
for e in search:
    if e['s'] == 'psy' and e['route'].startswith('/f/psy/mq?'): e['label'] = 'Richtig/Falsch · Moodle-Quiz'

# ---------------------------------------------------------------- Psycho Entwicklung: Einheit 1 (v67)
import data_entw1
def entw_chapter(mod, key, title, lab):
    out = []
    for c in mod.CARDS:
        cid = f"psy-entw-{key}-{c['key']}"
        out.append(dict(id=cid, red=False, src=c['src'], q=tex.convert(c['q']), a=tex.convert(c['a'])))
        search.append(dict(s='psy', title=c['src'], label='Karteikarte · ' + lab, route=f'/f/psy/{key}?c={cid}', kw=c['kw'].replace(' KLAERUNG', ''), text=tex.plain(c['q']) + ' — ' + tex.plain(c['a'])))
    for it in mod.ITEMS:
        search.append(dict(s='psy', title=it['src'], label=TYPES[it['type']], route=f"/f/psy/{key}?q={it['id']}", kw=it.get('kw', '').replace(' KLAERUNG', ''), text=test_text(it)))
    items = [conv_item(i) for i in mod.ITEMS]
    return dict(id=key, group='entw', title=title, sub='Karteikarten, Multiple Choice, Richtig/Falsch, Lückentext, Zeit-Simulation', kind='cards', placeholder=False, cards=out, items=items)
entw_e1 = entw_chapter(data_entw1, 'e1', 'Einheit 1 · Einführung, Methoden, Gehirn und Lernen', 'Entwicklung 1')

ALLG_GROUP = dict(id='allg', name='Allgemein', desc='Formeln, Begriffe, Beweistechniken und Rechenwege aus Skripten und Übungen')

CONTENT = dict(name=NAME, version=VERSION, subjects=[
    dict(id='diff1', name='Diff 1', desc='Differential- und Integralrechnung 1', exam='2027-02-19', groups=[
        dict(id='k1', name='Folgen und Grenzwerte', desc='Kapitel 1'),
        dict(id='k2', name='Vollständigkeit und Konvergenz', desc='Kapitel 2'),
        ALLG_GROUP], chapters=[
        dict(diff1_chapter, group='k1'), dict(diff1_k2, group='k2')] + diff1_allg),
    dict(id='quer', name='Querschnitt', desc='Mehrere Veränderliche, Differentialgleichungen', exam='2027-02-05', groups=[
        dict(id='mv', name='Funktionen mehrerer Veränderlicher', desc='Kapitel 10'),
        dict(id='dgl', name='Gewöhnliche Differentialgleichungen', desc='Kapitel 11 · erster Ordnung'),
        ALLG_GROUP,
        dict(id='schema', name='Rechenschemata', desc='Fahrpläne mit Mustersätzen, Aufgaben zum Aufdecken')], chapters=[
        quer10, quer11] + quer_allg + [quer_schema]),
    dict(id='psy', name='Psycho 2', desc='Persönlichkeit, Entwicklung, Diagnostik', exam='2027-01-29', examTime='8–10 Uhr', groups=[
        dict(id='pers', name='Persönlichkeitspsychologie', desc='Eigenschaften, Methoden, Theorien'),
        dict(id='entw', name='Entwicklungspsychologie', desc='Einheiten der Vorlesung, Quizfragen aus dem Moodlekurs'),
        dict(id='diag', name='Diagnostische Psychologie', desc='Beobachtung, Tests, Gütekriterien, Normen, Schulleistungstests')], chapters=[
        pers_chapter('k1', 'Kapitel 1 · Einführung und Eigenschaften', 1),
        pers_chapter('k2', 'Kapitel 2 · Methoden', 2),
        pers_chapter('k3a', 'Kapitel 3a · Geschichte und Eigenschaftsparadigma', 3, '3a'),
        pers_chapter('k3b', 'Kapitel 3b · Behaviorismus, Evolution, Informationsverarbeitung, Neurowissenschaft', 3, '3b'),
        pers_chapter('k4a', 'Kapitel 4a · Persönlichkeitserfassung', 4, '4a'),
        pers_chapter('k4b', 'Kapitel 4b · Schülerpersönlichkeit', 4, '4b'),
        dict(pers_chapter('k5a', 'Kapitel 5a · Stabilität, Genom und Umwelt', 5, '5a'), note=NOT_EXAM),
        dict(pers_chapter('k5b', 'Kapitel 5b · Geschlechtsunterschiede und Lehrkräfte', 5, '5b'), note=NOT_EXAM),
        diag_chapter('d1', 'Teil 1 · Grundlagen, Beobachtung, Tests, Interviews', 1),
        diag_chapter('d2', 'Teil 2 · Strategien, Bezugsnormen, Messfehler, Gütekriterien', 2),
        diag_chapter('d3', 'Teil 3 · Diagnostische Entscheidung, Normwerte, Normskalen', 3),
        diag_chapter('d4', 'Teil 4 · Schulleistungstests: Klassifikation, Konstruktion, Einsatz', 4),
        entw_e1, entw_mq]),
], search=search)
js = 'window.CONTENT = ' + json.dumps(CONTENT, ensure_ascii=False).replace('</', '<\\/') + ';\n'
assert 'http' not in re.sub(r'xmlns=\\"http://www.w3.org/1998/Math/MathML\\"', '', js), 'externe Verweise'
assert '\\\\(' not in js
open(f'{OUT}/content.js', 'w', encoding='utf-8').write(js)
print('content.js', len(js) // 1024, 'KB', len(search), 'Suchtreffer-Einträge')

# ---------------------------------------------------------------- Shell
shutil.copy('app.css', f'{OUT}/app.css'); shutil.copy('app.js', f'{OUT}/app.js'); shutil.copy('qr.svg', f'{OUT}/qr.svg')
os.makedirs(f'{OUT}/font', exist_ok=True); shutil.copy('font/nunito.woff', f'{OUT}/font/nunito.woff'); shutil.copy('font/OFL.txt', f'{OUT}/font/OFL.txt')
import hashlib, base64
THEME_JS = "try{var s=JSON.parse(localStorage.getItem('lernkiste-v1')||'null'),g=s&&s.settings,t=g&&g.theme;if(!t||t==='auto'||(t==='dark'&&!g.ui44))t=matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light';document.documentElement.setAttribute('data-theme',t)}catch(e){}"
CSP = ("default-src 'self'; script-src 'self' 'sha256-" + base64.b64encode(hashlib.sha256(THEME_JS.encode()).digest()).decode() + "'; "
       "style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; connect-src 'self' https://script.google.com https://script.googleusercontent.com https://qbdpzamygonpruaafcrt.supabase.co; "
       "object-src 'none'; base-uri 'none'; form-action 'none'")
open(f'{OUT}/index.html', 'w', encoding='utf-8').write(f'''<!DOCTYPE html>
<html lang="de" data-theme="light">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{NAME}</title>
<meta name="theme-color" content="#DFDDD4">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="apple-mobile-web-app-title" content="Lernkiste">
<link rel="manifest" href="manifest.webmanifest">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="icon" type="image/png" href="icon-192.png">
<link rel="preload" href="font/nunito.woff" as="font" type="font/woff" crossorigin>
<link rel="stylesheet" href="app.css">
<script>{THEME_JS}</script>
</head>
<body>
<main id="app"><div id="view"></div></main>
<div id="tabbar" class="tabbar"></div>
<noscript><p style="padding:20px">Diese App braucht JavaScript.</p></noscript>
<script src="content.js"></script>
<script src="app.js"></script>
</body>
</html>
''')

# ---------------------------------------------------------------- Weiterleitungen alter Seiten
ORDER = ['diff1-k1-' + x for x in CARD_IDS]
def stub(fn, route, extra=''):
    open(f'{OUT}/{fn}', 'w', encoding='utf-8').write(f'''<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><title>{NAME}</title>
<meta name="viewport" content="width=device-width, initial-scale=1"><meta name="theme-color" content="#DFDDD4">
<script>
var ids={json.dumps(ORDER)},h=location.hash.replace(/^#/,''),p={{}};h.split('&').forEach(function(x){{var k=x.split('=');if(k[0])p[k[0]]=k[1]||''}});
var r='{route}',q=[];{extra}
location.replace('index.html#'+r+(q.length?'?'+q.join('&'):''));
</script></head><body style="background:#DFDDD4;color:#1F261E;font-family:sans-serif;padding:20px"><a href="index.html" style="color:#3E4A3D">Weiter zu {NAME}</a></body></html>
''')
stub('diff1.html', '/f/diff1/k1', "if(p.k!==undefined&&ids[+p.k]){q.push('c='+ids[+p.k]);if(p.hl)q.push('hl='+p.hl)}")
stub('querschnitt.html', '/f/quer/k10', "if(p.q){q.push('q='+p.q);if(p.hl)q.push('hl='+p.hl)}")
stub('psycho2.html', '/f/psy', "if(p.q){q.push('q='+p.q);if(p.hl)q.push('hl='+p.hl)}")

# ---------------------------------------------------------------- Manifest, Icons, Service Worker
open(f'{OUT}/manifest.webmanifest', 'w', encoding='utf-8').write(json.dumps(dict(
    name=NAME, short_name='Lernkiste', description='Karteikarten und Tests fürs Studium', lang='de', start_url='./', scope='./',
    display='standalone', background_color='#DFDDD4', theme_color='#DFDDD4',
    icons=[dict(src='icon-192.png', sizes='192x192', type='image/png'), dict(src='icon-512.png', sizes='512x512', type='image/png')]),
    ensure_ascii=False, indent=2) + '\n')

from PIL import Image, ImageDraw, ImageFont
def icon(size, path):
    # v44: Design A1 – Schiefer-Fläche, helle Karte, K in Nunito, Salbei-Punkt
    S = size * 4; im = Image.new('RGB', (S, S), '#3E4A3D'); d = ImageDraw.Draw(im)
    m = int(S * .17); r = int(S * .11)
    d.rounded_rectangle([m, int(S * .22), S - m, int(S * .78)], r, fill='#EFEEE7')
    f = ImageFont.truetype('font/Nunito-wght.ttf', int(S * .40))
    try: f.set_variation_by_axes([800])
    except Exception: pass
    bb = d.textbbox((0, 0), 'K', font=f); w, h = bb[2] - bb[0], bb[3] - bb[1]
    d.text(((S - w) / 2 - bb[0], S * .5 - h / 2 - bb[1]), 'K', font=f, fill='#3E4A3D')
    cx, cy, rr = S - m - int(S * .075), int(S * .22) + int(S * .075), int(S * .04)
    d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill='#9CBF8C')
    im.resize((size, size), Image.LANCZOS).save(path)
icon(180, f'{OUT}/apple-touch-icon.png'); icon(192, f'{OUT}/icon-192.png'); icon(512, f'{OUT}/icon-512.png')

FILES = ['./', 'index.html', 'app.css', 'app.js', 'content.js', 'qr.svg', 'font/nunito.woff', 'diff1.html', 'querschnitt.html', 'psycho2.html',
         'manifest.webmanifest', 'apple-touch-icon.png', 'icon-192.png', 'icon-512.png']
open(f'{OUT}/sw.js', 'w', encoding='utf-8').write(f'''// Offline-Speicher für {NAME}.
// Bei jeder Änderung an Inhalten oder Code die Versionsnummer erhöhen (v8 -> v9 ...).
const CACHE = 'lernkiste-v67';
const FILES = {json.dumps(FILES)};

self.addEventListener('install', e => {{
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES.map(f => new Request(f, {{ cache: 'reload' }})))).then(() => self.skipWaiting()));
}});

self.addEventListener('activate', e => {{
  e.waitUntil(
    caches.keys()
      .then(keys => Promise.all(keys.filter(k => k !== CACHE).map(k => caches.delete(k))))
      .then(() => self.clients.claim())
  );
}});

// Erst aus dem Speicher antworten (sofort, auch offline), im Hintergrund aktualisieren.
self.addEventListener('fetch', e => {{
  if (e.request.method !== 'GET') return;
  e.respondWith(
    caches.open(CACHE).then(cache =>
      cache.match(e.request, {{ ignoreSearch: true }}).then(cached => {{
        const fresh = fetch(e.request)
          .then(res => {{ if (res && res.ok) cache.put(e.request, res.clone()); return res; }})
          .catch(() => cached);
        return cached || fresh;
      }})
    )
  );
}});
''')
print('fertig', os.listdir(OUT))
