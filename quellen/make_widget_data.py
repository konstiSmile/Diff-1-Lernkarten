import json,re,html,os
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
# Erzeugt widget-data.json (Richtig/Falsch-Aussagen) fuer das Lernkiste-Widget aus content.js
s=open(os.path.join(ROOT,'content.js'),encoding='utf8').read()
d=json.loads(s[s.index('{'):s.rindex('}')+1])
SUP=dict(zip('0123456789+-n','⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻ⁿ'))
SUB=dict(zip('0123456789+-','₀₁₂₃₄₅₆₇₈₉₊₋'))
SYM={r'\pi':'π',r'\varphi':'φ',r'\varepsilon':'ε',r'\infty':'∞',r'\to':'→',r'\neq':'≠',r'\le':'≤',r'\ge':'≥',
 r'\in':'∈',r'\cdot':'·',r'\times':'×',r'\cup':'∪',r'\subseteq':'⊆',r'\alpha':'α',r'\psi':'ψ',r'\sum':'Σ',
 r'\mathbb R':'ℝ',r'\mathbb N':'ℕ',r'\mathbb Q':'ℚ',r'\sin':'sin',r'\cos':'cos',r'\tan':'tan',r'\ln':'ln',r'\lim':'lim',
 r'\det':'det',r'\operatorname{Spur}':'Spur',r'\operatorname{Hess}':'Hess',r'\operatorname{grad}':'grad',
 r'\bigl':'',r'\bigr':'',r'\left':'',r'\right':'',r'\,':' ',r'\ ':' '}
def grp(t,i):
    # t[i]=='{' -> return content,end
    dep=0
    for j in range(i,len(t)):
        if t[j]=='{':dep+=1
        elif t[j]=='}':
            dep-=1
            if dep==0:return t[i+1:j],j+1
    return t[i+1:],len(t)
def arg(t,i):
    if i<len(t) and t[i]=='{':return grp(t,i)
    if i<len(t) and t[i]=='\\':
        m=re.match(r'\\[A-Za-z]+',t[i:]);return m.group(0),i+len(m.group(0))
    return t[i:i+1],i+1
def tex(t):
    out='';i=0
    while i<len(t):
        c=t[i]
        if c=='\\':
            if t.startswith(r'\frac',i):
                a,i=arg(t,i+5);b,i=arg(t,i)
                A,B=tex(a),tex(b)
                out+=('('+A+')' if len(A)>1 else A)+'/'+('('+B+')' if len(B)>1 else B);continue
            if t.startswith(r'\sqrt',i):
                i+=5;n=''
                if i<len(t) and t[i]=='[':
                    j=t.index(']',i);n=tex(t[i+1:j]);i=j+1
                a,i=arg(t,i);A=tex(a)
                out+=({'':'√','n':'ⁿ√'}.get(n,n+'√'))+('('+A+')' if len(A)>1 else A);continue
            if t.startswith(r'\operatorname',i):
                a,i=grp(t,i+13);out+=a;continue
            for k in sorted(SYM,key=len,reverse=True):
                if t.startswith(k,i):out+=SYM[k];i+=len(k);break
            else:
                out+=t[i];i+=1
            continue
        if c in '^_':
            a,i=arg(t,i+1);A=tex(a);m=SUP if c=='^' else SUB
            out+=''.join(m.get(x,None) or ('\0') for x in A) if all(x in m for x in A) else (('^' if c=='^' else '_')+('('+A+')' if len(A)>1 else A));continue
        if c in '{}':i+=1;continue
        out+=c;i+=1
    return out
def clean(h):
    h=re.sub(r'<math.*?<annotation[^>]*>(.*?)</annotation>.*?</math>',lambda m:tex(html.unescape(m.group(1))),h,flags=re.S)
    h=re.sub(r'<[^>]+>','',h);h=html.unescape(h)
    return re.sub(r'\s+',' ',h).strip()
def short(sid,title,src):
    if sid=='psy':
        return re.sub(r' · Folie \d+$','',src) if src else title
    m=re.match(r'(Kapitel \d+) ·',title)
    if title.startswith('Beweis- und'): return 'Beweistechniken'
    return m.group(1) if m else title
res={};bad=0
for sub in d['subjects']:
    L=[]
    for ch in sub['chapters']:
        for it in ch.get('items',[]):
            if it['type']!='tf':continue
            st=clean(it['statement'])
            if '\\' in st or '\0' in st: bad+=1;print('SKIP',it['id'],st);continue
            src=(it.get('src') or '').strip()
            L.append([it['id'],short(sub['id'],ch['title'],src),st,1 if it['answer'] else 0])
    res[sub['id']]={'name':sub['name'],'items':L}
    print(sub['id'],len(L))
json.dump(res,open(os.path.join(ROOT,'widget-data.json'),'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
print('bad',bad)
