import sys,re,html,json,shutil,pathlib
sys.path.insert(0,'src'); import en,de,kit,shop as store
from stories import S as ST
from settings import links as amz,EU,US,NOTICE,PRICE,BANDS,DISC,DISCS
from art import SPRITE,CAN,SYM,SHOP
from PIL import Image
R=pathlib.Path('.');css=open('src/style.css').read();js=open('src/lab.js').read()+open('src/ui.js').read()+open('src/kit.js').read()
E=html.escape
M={'en':en,'de':de}
# feed order; buy, setup and cb live in en.py/de.py, the rest in stories.py
# the videos people are coming from right now, first in line under the search field
RECENT=['ret','tdeck','manet','cb','core','cell']
FEED=['tdeck','ask','gps','power','cb','hdd','week','law','mesh','orbit','rugged','clock','core','manet','cell','fido','ret','oct','battery','setup','buy']
TOPIC=dict(cb='radio',setup='radio',buy='radio')
TEASE=dict(en=dict(cb='A truck, a hill, a cabin and a city block each give a different answer.',setup='Antenna, firmware, region, preset. Miss the last one and your node sits in silence.',buy='One that works out of the packet, one for people who like to tinker, and one that needs no phone.'),
 de=dict(cb='Lkw, Hügel, Wochenendhaus und Häuserblock geben jeweils eine andere Antwort.',setup='Antenne, Firmware, Region, Preset. Vergisst du das Letzte, sitzt dein Knoten in der Stille.',buy='Eins, das sofort läuft, eins zum Basteln und eins, das gar kein Handy braucht.'))
VID=dict(cb=('nsl851jIYT0','G0GwdYttKcw'))
for k,v in ST.items():
    TOPIC[k]=v['topic'];VID[k]=v['vid']
    for i,l in enumerate(M):
        f,t,z,lead,b=v[l];M[l].N['files'][k]=f;TEASE[l][k]=z
        M[l].P[k]=dict(title=t,desc=z,img=v['img'],alt='',lead=lead,body=b,src=[(s[i],s[2] if isinstance(s[2],str) else s[2][l]) for s in v['src']])
# the tree of articles: branch, twig, leaves. Addresses never depend on it, so leaves can move freely
TREE=[('tech',[('first',['ask','buy','setup']),('mesh',['mesh','core']),('dev',['tdeck','rugged']),('cb',['cb','law']),('net',['manet','ret','fido'])]),
 ('live',[('power',['power','battery']),('load',['hdd','kit']),('nav',['gps'])]),
 ('odd',[('time',['week','clock','oct']),('sky',['orbit','cell'])])]
WHERE={k:(b,t) for b,T in TREE for t,L in T for k in L}
assert set(WHERE)==set(FEED)|{'kit'}
for l in M:
    TEASE[l]['kit']={'en':'Four questions and you get a kit with prices.','de':'Vier Fragen, und du bekommst eine Ausrüstung mit Preisen.'}[l];TEASE[l]['shop']=store.T[l]['desc']
    M[l].P['shop']=dict(title=store.T[l]['title'],desc=store.T[l]['desc'],lead=store.T[l]['lead'],body='',src=[])
DC=dict(en='<div class="dclock"><div><span>In Paris, 1794</span><b></b></div><div><span>On your watch</span><b></b></div></div>',de='<div class="dclock"><div><span>In Paris, 1794</span><b></b></div><div><span>Auf deiner Uhr</span><b></b></div></div>')
KP=dict(en=dict(title='Pack your can',desc='Four questions and you get an off-grid kit with prices, shops and an honest list of what it cannot do.'),de=dict(title='Pack deine Dose',desc='Vier Fragen, und du bekommst eine Ausrüstung mit Preisen, Shops und einer ehrlichen Liste, was sie nicht kann.'))
for l in M: M[l].P['kit']=dict(KP[l],body='',src=[])
# in texts: AMZ(card) right before another shop's link, because Amazon always comes first, AMZB(card) in brackets, AMZP(card) in brackets as an example, AMZLI(card) as list items,
# AMZNOTE = whose prices these are, AMZBANDS = the same plus "take the link for where you live"
def ads(l,x):
    a=lambda i:[f'<a{" rel=\"sponsored nofollow\"" if ad else ""} href="{u}">{t}</a>' for t,u,ad in amz(l,i)]
    eg=dict(en='like this one: ',de='zum Beispiel diese: ')[l]
    x=re.sub(r'AMZLI\((\w+)\)',lambda g:''.join(f'<li>{y}</li>' for y in a(g[1])),x)
    x=re.sub(r'AMZP\((\w+)\)',lambda g:f' ({eg}{", ".join(a(g[1]))})',x)
    x=re.sub(r'AMZL\((\w+)\)',lambda g:', '.join(a(g[1])),x)
    x=re.sub(r'AMZB\((\w+)\)',lambda g:f' ({", ".join(a(g[1]))})',x)
    x=re.sub(r'AMZ\((\w+)\)',lambda g:''.join(y+', ' for y in a(g[1])),x)
    x=re.sub(r'(?s)(<ul class="shops">)(.*?)</ul>',lambda g:g[1]+re.sub(r'(?s)<li>(<a [^>]*>)(.*?)</a>(.*?)</li>',shop,g[2])+'</ul>',x)
    return x.replace('AMZBANDS',PRICE[l]+BANDS[l]).replace('AMZNOTE',PRICE[l])
# English pages: which stores to show, US or Europe. Guessed from the time zone, switched by hand, kept in the browser. German pages have one store.
LAND='<span class="land" role="group" aria-label="Stores for"><button type="button" data-land="us">US</button><button type="button" data-land="eu">Europe</button></span>'
GUESS="<script>{let v;try{v=localStorage.getItem('land')}catch(e){}document.documentElement.dataset.land=v==='us'||v==='eu'?v:/^(Europe|Arctic)\\/|^Atlantic\\/(Canary|Madeira|Azores|Reykjavik|Faroe)/.test(Intl.DateTimeFormat().resolvedOptions().timeZone||'')?'eu':'us'}</script>"
# the line about the commission, right above the Amazon links of every section that has any
def tell(l,x):
    o=[]
    for y in re.split(r'(?=<h2|<section class="gear")',x):
        i=y.find('href="https://www.amazon.')
        if i>0:
            c=max(y.rfind(t,0,i) for t in('<p>','<ul','<div class="picks">','<div class="gl">','<div class="warn">'))
            for t in('<div class="picks">','<div class="gl">'):
                if t in y[:i]: c=y.find(t)
            y=y[:c]+f'<p class="disc">{DISC[l]}{LAND if l=="en" and "amazon.com" in y and "class=\"shops\"" in y else ""}</p>'+y[c:]
        o.append(y)
    return ''.join(o)
# a shop list item becomes a row: name, price, and what's left as a small line under it
def shop(g):
    a,n,t=g.groups()
    if '<span>' in n: return g[0]
    p=re.search(r'(?:ab )?(?:\$[\d.,]*\d|\d[\d,]*(?: bis \d[\d,]*)? €)',t)
    o='. '.join(y[0].upper()+y[1:] for y in (z.strip(' ,.') for z in ([t[:p.start()],t[p.end():]] if p else [t])) if y)
    return f'<li>{a.replace("<a ","<a class=az ") if "amazon." in a else a}<span>{n}</span>{f"<b>{p[0]}</b>" if p else ""}</a>{f"<small>{o}</small>" if o else ""}</li>'
# gear box under an article, from the same shops and prices as the kit
GEAR=dict(tdeck=['max','pro','deck'],mesh=['card','board'],core=['board'],ret=['board'],manet=['halow'],battery=['card','solar'],hdd=['rug','hdd'],cb=['cb','whip'],ask=['card'],power=['card','solar','bank','station','news'],setup=['card','board'],fido=['bridge'])
GN=dict(max=dict(en='LilyGO T-Deck Max',de='LilyGO T-Deck Max'),pro=dict(en='LilyGO T-Deck Pro, with Meshtastic, no 4G',de='LilyGO T-Deck Pro, mit Meshtastic, ohne 4G'),bank=dict(en='Power bank',de='Powerbank'),bridge=dict(en='Wi-Fi bridge, two boxes',de='WLAN-Brücke, zwei Kästen'),ht={},hdd=dict(en='2 TB external drive',de='Externe Festplatte, 2 TB'),rug=dict(en='Rugged: ADATA HD710 Pro, 2 TB',de='Robust: ADATA HD710 Pro, 2 TB'))
def gear(m,k):
    N=m.N;l=N['lang'];T=kit.T[l];c='us' if l=='en' else 'de';o=''
    pr=lambda p:f'${p:,.2f}'.replace('.00','') if c=='us' else (f'{p:.2f}'.replace('.',',')+' €').replace(',00','')
    for i in GEAR.get(k,[]):
        d=kit.ITEMS[c].get(i);z=amz(l,i)
        if not d and (not z or i=='halow'): continue
        row=lambda t,u,p='',cl='':f'<li><a{cl} href="{E(u)}"><span>{t}</span>{f"<b>{pr(p)}</b>" if p else ""}</a>'
        s=''
        if d:
            s=row(E(d['s']),d['u'],d['p'])+(f'<small>{T["x"][d["x"]]}</small>' if 'x' in d else '')+'</li>'
            if 'alt' in d: s+=row(*d['alt'])+'</li>'
        az=''.join(row(t,u,'',' class="az"'+(' rel="sponsored nofollow"' if ad else ''))+'</li>' for t,u,ad in z)
        n=GN.get(i,{}).get(l) or T['item'].get(i) or store.T[l]['item'].get(i,[''])[0] if not(c=='de' and i in T['itemde']) else T['itemde'][i]
        o+=f'<div><h3>{n or d["n"]}</h3><ul class="shops">{s+az if d and d.get("first") else az+s}</ul></div>'
    return o and f'<section class="gear" id="~shop"><h2>{N["gear"]}</h2><div class="gl">{o}</div><p class="note">{f'{T["ship"][0].upper()+T["ship"][1:]}, {m.D}. {PRICE[l]}' if '<b>' in o else ''}{BANDS[l] if set(GEAR[k])-{'rug','hdd','bank'} else ''}</p></section>'
DIM=lambda i:Image.open(f'src/assets/{i}.webp').size
def pic(i,l,sizes,x='loading="lazy"'):
    w,h=DIM(f'{i}-{l}');return f'<img src="ASSETS/{i}-{l}.webp" srcset="ASSETS/{i}-{l}-s.webp 480w, ASSETS/{i}-{l}.webp {w}w" sizes="{sizes}" width="{w}" height="{h}" alt="" {x}>'
def finder(m,link):
    N=m.N;l=N['lang']
    pop=''.join(f'<a href="{link(l,k)}"><img src="ASSETS/{m.P[k].get("img","can")}-{l}-s.webp" alt="" loading="lazy"><span><b>{N["short"][k]}</b><small>{TEASE[l].get(k) or m.P[k]["desc"]}</small></span></a>' for k in['shop','buy','setup','kit','tdeck'])
    return f'<dialog class="find" data-l="{l}" data-a="ASSETS" data-none="{E(N["none"])}" data-err="{E(N["err"])}" aria-label="{N["tabs"]["find"]}"><form><label>{N["find"]}<input type="search" id="q-{l}" placeholder="{N["hint"]}" autocomplete="off" enterkeyhint="search"></label><button type="button" class="x">{N["close"]}</button></form><div class="hits" aria-live="polite"><p>{N["popular"]}</p>{pop}</div></dialog>'
WAVES='<svg class="waves" viewBox="0 0 758 920" aria-hidden="true">'+''.join(f'<g transform="translate({x} {y})">'+''.join(f'<circle r="{q}" style="animation-delay:{n*.55+d}s"/>' for n,q in enumerate((70,130,190)))+'</g>' for x,y,d in((40,40,0),(716,55,1.6)))+'</svg>'
IC=dict(home='<path d="M4 5h16v5H4zM4 14h16M4 19h10"/>',buy='<path d="M3 4h3l2.5 11h9L20 8H7"/><circle cx="9.5" cy="19.5" r="1.3"/><circle cx="16.5" cy="19.5" r="1.3"/>',find='<circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21"/>',kit='<path d="M5 7v11c0 1.7 3 3 7 3s7-1.3 7-3V7"/><ellipse cx="12" cy="7" rx="7" ry="3"/><path d="M12 7V1.5"/>',shop='<path d="M4 9l1.500-5h13L20 9M4 9h16v0a2.700 2.700 0 0 1-5.300 0 2.700 2.700 0 0 1-5.400 0A2.700 2.700 0 0 1 4 9zM5.500 12v8h13v-8M10 20v-5h4v5"/>',setup='<path d="M12 21v-9M7.5 7.500a6 6 0 0 1 9 0M4.500 4.500a10.500 10.500 0 0 1 15 0"/><circle cx="12" cy="11" r="1.500"/>')
ic=lambda k:f'<svg viewBox="0 0 24 24" aria-hidden="true">{IC[k]}</svg>'
def tabs(m,k,link):
    N=m.N;l=N['lang']
    return f'<nav class="tabs" aria-label="{N["name"].replace("&","&amp;")}">'+''.join(f'<button type="button" data-find>{ic(i)}{t}</button>' if i=='find' else f'<a href="{link(l,i)}"{" aria-current=page" if i==k else ""}>{ic(i)}{t}</a>' for i,t in N['tabs'].items())+'</nav>'
def card(m,k,link,h='h2'):
    l=m.N['lang'];p=m.P[k]
    return f'<a class="card" data-t="{TOPIC[k]}" href="{link(l,k)}">{pic(p["img"],l,"(max-width:560px) 116px, (max-width:900px) 46vw, 360px").replace("<img ",f'<img style="view-transition-name:p-{k}" ',1)}<div><{h}>{p["title"]}</{h}><p>{TEASE[l][k]}</p></div></a>'
def tree(m,link):
    N=m.N;l=N['lang'];o=''
    for b,T in TREE:
        tw=''
        for t,L in T:
            lv=''.join(f'<li><a href="{link(l,k)}"><img src="ASSETS/{m.P[k].get("img","can")}-{l}-s.webp" alt="" loading="lazy"><span><b>{m.P[k]["title"]}</b><small>{TEASE[l][k]}</small></span></a></li>' for k in L)
            tw+=f'<details open><summary>{N["twig"][t]}<i>{len(L)}</i></summary><ul>{lv}</ul></details>'
        o+=f'<section class="branch" id="~{b}"><h3>{N["tree"][b]}</h3>{tw}</section>'
    return f'<section class="tree" id="~tree"><h2>{N["alltree"]}</h2><div class="boughs">{o}</div></section>'
# our own 3D pictures: src/photos.json lists item -> [picture] or [US picture, European picture] where the two links open different versions.
# Files: src/assets/ware-NAME.webp, 1000x750. No picture yet, then the drawing. Every big one carries the "3D" label.
PH=json.load(open('src/photos.json')) if pathlib.Path('src/photos.json').exists() else {}
def ware(i,l,w):
    if i in PH:
        F=PH[i];F=F if len(F)==1 or l=='en' else F[1:];o=''.join(f'<img{f" class={c}" if len(F)>1 else ""} src="ASSETS/ware-{x}.webp" alt="" width="{w}" height="{w*3//4}" loading="lazy">' for x,c in zip(F,('us','eu')))
        return f'<div class="pic">{o}<span>{"3D image" if l=="en" else "3D-Bild"}</span></div>'
    return f'<svg viewBox="-20 -70 160 230" aria-hidden="true">{SHOP.get(i) or SYM[i]}</svg>'
def shoppage(m,link):
    N=m.N;l=N['lang'];S=store.T[l];c='us' if l=='en' else 'de';o='';nav='';last=''
    pr=lambda p:f'${p:,.2f}' if c=='us' else f'{p:.2f}'.replace('.',',')+' €'
    here=lambda i:f'#~{i}' if DOCS else f'#{l}-shop~{i}'
    for br,s,I in store.SHELVES:
        I=[i for i in I if i in S['item']]
        t,x,to=S['shelf'][s]
        if br!=last: nav+=f'<p>{S["branch"][br]}</p>';last=br
        nav+=f'<a href="{here(s)}">{t}</a>'
        q=''
        for i in I:
            d=kit.ITEMS[c].get(i);n,z=S['item'][i]
            if '{a}' in z: z=z.format(a='<a href="@gps">',b='</a>')
            az=''.join(f'<li><a class="az" rel="sponsored nofollow" href="{E(u)}"><span>{a}</span></a></li>' for a,u,ad in amz(l,i));sh=''
            if d:
                w=kit.T[l]['x'][d['x']] if 'x' in d else ''
                sh=f'<li><a href="{E(d["u"])}"><span>{E(d["s"])}</span><b>{pr(d["p"])}</b></a>{f"<small>{w}</small>" if w else ""}</li>'
                if 'alt' in d: a,u,p=d['alt'];sh+=f'<li><a href="{E(u)}"><span>{E(a)}</span><b>{pr(p)}</b></a></li>'
            q+=f'<div class="ware" id="~{i}">{ware(i,l,400)}<div><h3>{n}</h3><p>{z}</p><ul class="shops">{sh+az if d and d.get("first") else az+sh}</ul></div></div>'
        o+=f'<section class="shelf" id="~{s}"><h2>{t}</h2><p>{x.format(a=f'<a href="@{to}">',b="</a>") if to else x}</p><div class="wares">{q}</div></section>'
    return f'<div class="top"><div class="wrap shophead"><h1>{S["title"]}</h1><p>{S["lead"]}</p><p>{S["pick"].format(a='<a href="@kit">',b="</a>")}</p></div></div><div class="wrap store"><nav class="aisle" aria-label="{S["title"]}">{nav}</nav><div><p class="disc stay">{DISCS[l]}{LAND if l=="en" else ""}</p>{o}<p class="note">{S["honest"]}</p></div></div>'
# goods that walk past at the top of the home page; every one opens its place in our own shop
WALK=['card','max','news','multi','solar','filter','rug','station','stove','knife','lamp','boots','compass']
def walk(m):
    l=m.N['lang'];I=store.T[l]['item'];W=[i for i in WALK if i in I]
    row=lambda h:''.join(f'<a href="@shop~{i}"{h}>{ware(i,l,64)}<span>{I[i][0]}</span></a>' for i in W)
    return f'<div class="walk"><b><a href="@shop">{m.N["walk"]}</a></b><div class="belt"><div>{row("")}</div><div aria-hidden="true">{row(" tabindex=-1")}</div></div></div>'
def home(m,link):
    N=m.N;l=N['lang'];k=FEED[0];p=m.P[k]
    w=kit.T[l]['q']['why'][1]
    chips=''.join(f'<a href="@kit~{i}">{v[0]}</a>' for i,v in w.items())
    band=f'<section class="band"><div class="bits" aria-hidden="true">{''.join(f'<svg viewBox="-20 -70 160 300">{SYM[i]}</svg>' for i in('board','ht','deck','solar','hdd'))}</div><div><h2>{N["kit"][0]}</h2><p>{N["kit"][1]}</p><p class="bq">{kit.T[l]["q"]["why"][0]}</p><div class="chips">{chips}</div></div></section>'
    cs=[card(m,x,link) for x in FEED[1:]]
    sb=N['shopband'];band+=f'<section class="shopband"><div><h2>{sb[0]}</h2><p>{sb[1]}</p><a class="btn" href="@shop">{sb[2]}</a></div><div class="goods" aria-hidden="true">{''.join(f'<svg viewBox="-20 -70 160 230">{SHOP[i]}</svg>' for i in('filter','news','boots','station','multi'))}</div></section>'
    return walk(m)+f'<div class="top"><div class="wrap hero"><div><h1>{N["h1"]}</h1><button type="button" class="seek" data-find>{ic("find")}<span>{N["find"]}</span></button><p class="rec">{N["recent"]}</p><div class="chips">{"".join(f'<a href="{link(l,i)}">{N["short"][i]}</a>' for i in RECENT)}</div></div><div class="cann">{WAVES}{pic("can",l,"(max-width:700px) 150px, 400px",'fetchpriority="high"')}</div></div></div><div class="wrap home"><a class="lead" href="{link(l,k)}">{pic(p["img"],l,"(max-width:700px) 92vw, 640px","").replace("<img ",f'<img style="view-transition-name:p-{k}" ',1)}<div><h2>{p["title"]}</h2><p>{TEASE[l][k]}</p><span class="btn">{N["read"]}</span></div></a><div class="feed">{"".join(cs[:3])}</div>{tree(m,link)}<div class="feed">{band}</div></div>'+m.ASK
def kitpage(m,link):
    N=m.N;l=N['lang'];T=kit.T[l];used={x for r in T['r'].values() for x in r[2]}
    d=dict(lang=l,country='us' if l=='en' else 'de',t=T,items=kit.ITEMS,date=m.D,amz={c:{i:amz(l,i) for i in {**EU,**US} if i in kit.ITEMS[c] or i in kit.ITEMS['us']} for c in(['us','de'] if l=='en' else ['de'])},notice=PRICE[l]+BANDS[l],disc=DISC[l],links={x:[m.P[x]['title'],link(l,x)] for x in used})
    return f'<div class="top kit"><div class="wrap"><div class="kleft">{CAN}<div class="klabel" aria-hidden="true"><b></b><span></span></div></div><div class="kpanel" aria-live="polite"></div><script type="application/json">{json.dumps(d,ensure_ascii=False).replace("</","<\\/")}</script></div></div>'
def page(m,k,link,A,docs):
    global DOCS;DOCS=docs
    N,p=m.N,m.P[k];l=N['lang']
    nav=''.join(f'<a class="p{" toshop" if i=="shop" else ""}" href="{link(l,i)}"{" aria-current=page" if i==k else ""}>{ic(i) if i=="shop" else ""}{t}</a>' for i,t in N['nav'].items())
    sw='<span class="sw">'+''.join(f'<b lang="{x}">{x.upper()}</b>' if x==l else f'<a href="{link(x,k)}" hreflang="{x}" lang="{x}" aria-label="{M[x].N["name"]}, {"English" if x=="en" else "Deutsch"}">{x.upper()}</a>' for x in M)+'</span>'
    yt=f'<a class="yt" href="{N["channel"][1]}"><svg viewBox="0 0 28 20" width="28" height="20" aria-hidden="true"><rect width="28" height="20" rx="5" fill="#1a1720"/><path d="M11 5.5v9l8-4.5z" fill="#fff"/></svg>{N["channel"][0]}</a>'
    top=f'<div class="top"><nav class="wrap"><a class="logo" href="{link(l,"home")}">{E(N["name"])}</a>{nav}<button type="button" class="mag" data-find aria-label="{N["tabs"]["find"]}">{ic("find")}</button>{yt}{sw}</nav></div>'
    if k=='home': b=home(m,link)
    elif k=='kit': b=kitpage(m,link)
    elif k=='shop': b=shoppage(m,link)
    else:
        im=pic(p['img'],l,'(max-width:820px) 92vw, 480px','fetchpriority="high"').replace('alt=""',f'alt="{p["alt"]}"').replace('<img ',f'<img style="view-transition-name:p-{k}" ',1) if 'img' in p else ''
        gr=gear(m,k) if k!='cb' else ''
        crumb='<p class="crumb">'+f'<a href="@home~{WHERE[k][0]}">{N["tree"][WHERE[k][0]]}</a> <span>{N["twig"][WHERE[k][1]]}</span></p>' if k in WHERE else ''
        lead=f'<p>{p["lead"]}</p>' if 'lead' in p else ''
        v=VID.get(k,('',''))[list(M).index(l)]
        vid=f'<p><a class="btn" href="https://www.youtube.com/watch?v={v}">{N["watch"]}</a></p>' if v and k in ST else ''
        J=[(i,t) for i,t in re.findall(r'id="(~\w+)"[^>]*><h3>(.*?)</h3>',p['body'])]
        if k=='buy': J+=[('~bridge',GN['bridge'][l].split(',')[0]),('~drive',dict(en='Rugged drive',de='Robuste Festplatte')[l])]
        here=lambda i:f'#{i}' if docs else f'#{l}-{k}{i}'
        go=''.join(f'<a href="{here(i)}">{t}</a>' for i,t in J)
        if gr or k=='cb': go+=f'<a href="{here("~shop")}">{N["tobuy"]}</a>'
        if v: go+=f'<a href="https://www.youtube.com/watch?v={v}">{N["watch"]}</a>'
        mn=max(1,round(len(re.sub(r'<[^>]+>','',p['body']).split())/210))
        lead+=f'<div class="chips">{go}<span>{N["mins"].format(mn)}</span></div>' if k in FEED else ''
        src=f'<div class="src"><h2>{N["src"]}</h2><ul>'+''.join(f'<li><a href="{E(u)}">{t}</a></li>' for t,u in p['src'])+'</ul></div>' if p['src'] else ''
        nx=''
        if k in FEED:
            same=[x for x in FEED if TOPIC[x]==TOPIC[k]];i=same.index(k);o=[x for x in FEED if TOPIC[x]!=TOPIC[k]]
            J2=[same[(i+1)%len(same)],same[(i+2)%len(same)],o[FEED.index(k)%len(o)]] if k!='cell' else ['manet','mesh','cb']
            nx=f'<section class="wrap more"><h2>{N["next"]}</h2><div class="feed">'+''.join(card(m,x,link,'h3') for x in J2)+'</div></section>'
        b=f'<div class="top"><div class="wrap head"><div>{crumb}<h1>{p["title"]}</h1>{lead}</div>{im}</div></div><article class="wrap">{p["body"].replace("DCLOCK",DC[l])}{vid}{gr}{src}</article>'+(nx+m.ASK if k!='legal' else '<div style="height:50px"></div>')
    foot=NOTICE[l]
    f=f'<footer><div class="wrap"><p>{foot}</p><p><a href="{link(l,"legal")}">{N["legaltitle"]}</a> &nbsp; <a href="{N["channel"][1]}">{N["channel"][0]}</a></p><p>{N["rights"]}</p></div></footer>'
    x=top+'<main>'+b+'</main>'+f+tabs(m,k,link)+finder(m,link)
    keys='|'.join(sorted(m.N['files'],key=len,reverse=True))
    x=re.sub(rf'@({keys})(~\w+)?(?=")',lambda g:link(l,g[1])+(('#' if docs and g[2] else '')+(g[2] or '')),x)
    x=ads(l,x)
    if k not in('shop','kit','home','legal'): x=re.sub(r'(?s)(<article.*</article>)',lambda g:tell(l,g[1]),x)
    return x.replace('ASSETS',A)
# GitHub Pages
SITE='https://canned-stew-wifi.github.io/'
url=lambda l,k:SITE+('de/' if l=='de' else '')+('' if k=='home' else M[l].N['files'][k])
S=R/'docs';shutil.rmtree(S,ignore_errors=True);shutil.copytree('src/assets',S/'assets');(S/'de').mkdir()
# small copies for phones and lists, and a favicon that isn't 100 KB
def small(D):
    for f in D.glob('*.webp'):
        i=Image.open(f);i.thumbnail((480,640));i.save(f.with_name(f.stem+'-s.webp'),quality=74,method=6)
        if f.stem=='can-en': i.thumbnail((96,96));i.save(D/'icon.png')
# search index: one script per language, loaded when the search window is first used
WORDS=dict(tdeck='lilygo t-deck max plus blackberry pager epaper e-ink meck tastatur keyboard',ask='questions beginner cost price fragen anfänger kosten',gps='yacht spoofing jamming navigation störung',power='blackout outage power bank solar stromausfall akku battery',cb='cb radio trucker channel 19 uniden president antenna funkgerät walkie talkie antenne lkw',hdd='kiwix wikipedia hard drive festplatte download offline maps rugged waterproof ssd adata robust wasserdicht',week='days week wochentage',law='legal fcc license 915 868 amateur ham erlaubt lizenz bundesnetzagentur',mesh='meshtastic lora heltec node knoten',orbit='iss satellite space debris satellit weltraum',rugged='rugged phone smartphone handy outdoor blackview doogee ulefone',clock='decimal time uhr dezimalzeit',core='meshcore meshtastic',manet='openmanet halow wifi wi-fi camera video raspberry drone kamera wlan',cell='wifi wi-fi tower cell phone wlan funkmast router',fido='fidonet bbs mailbox modem binkterm',ret='reticulum nomadnet rnode sideband lxmf',oct='calendar gregorian kalender',battery='battery akku nrf52 esp32 heltec t1000-e',setup='setup flash firmware region preset longfast install einrichten',buy='buy shop price amazon heltec t1000-e t-deck kaufen shop preis',kit='kit configurator builder can dose konfigurator ausrüstung')
def index(l,href):
    m=M[l];o=[dict(t=p['title'],z=TEASE[l].get(k) or p['desc'],x=WORDS.get(k,''),u=href(k),i=f'{p.get("img","can")}-{l}',b=html.unescape(re.sub(r'\s+',' ',re.sub(r'AMZ\w*(\(\w+\))?|<script.*?</script>|<[^>]+>',' ',p.get('lead','')+' '+p['body'],flags=re.S)))) for k,p in m.P.items() if k not in('home','legal')]
    H=href('shop');o+=[dict(t=n,z=re.sub(r'\{\w\}','',z),x='shop buy kaufen '+store.T[l]['shelf'][s][0],u=H+('#' if '#' not in H else '')+'~'+i,i=f'can-{l}',b='') for _,s,I in store.SHELVES for i in I if i in store.T[l]['item'] for n,z in[store.T[l]['item'][i]]]
    b=GN['bridge'][l];h=re.search(r'id="~bridge">(.*?)<',m.P['buy']['body'])[1]
    o.append(dict(t=h,z=b,x='bridge directional antenna ueevii tp-link barn neighbor brücke richtfunk richtantenne scheune nachbar internet house haus',u=href('buy')+('#' if '#' not in href('buy') else '')+'~bridge',i=f'long-{l}',b=''))
    h=re.search(r'id="~drive">(.*?)<',m.P['buy']['body'])[1]
    o.append(dict(t=h,z=GN['rug'][l],x='rugged waterproof hard drive ssd shockproof adata ip68 festplatte robust wasserdicht stoßfest',u=o[-1]['u'].replace('~bridge','~drive'),i=f'hdd-{l}',b=''))
    return f'self.FIND_{l}={json.dumps(o,ensure_ascii=False)}'
small(S/'assets')
for l in M:(S/f'assets/find-{l}.js').write_text(index(l,lambda k,l=l:M[l].N['files'][k]))
(S/'.nojekyll').write_text('');(S/'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n')
(S/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{url(l,k)}</loc></url>\n' for l in M for k in M[l].P)+'</urlset>\n');(S/'assets/style.css').write_text(css.replace('ASSETS/',''));(S/'assets/site.js').write_text('{'+js+'}')
for l,m in M.items():
    up='' if l=='en' else '../'
    def link(L,k,l=l,up=up): return (up if L=='en' else ('de/' if l=='en' else ''))+M[L].N['files'][k]
    for k,p in m.P.items():
        t=p['title'] if k=='home' else p['title']+' | '+m.N['name']
        d=f'<!DOCTYPE html><html lang="{l}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{E(t)}</title><meta name="description" content="{E(p["desc"])}"><link rel="canonical" href="{url(l,k)}"><link rel="alternate" hreflang="en" href="{url("en",k)}"><link rel="alternate" hreflang="de" href="{url("de",k)}"><meta property="og:title" content="{E(p["title"])}"><meta property="og:description" content="{E(p["desc"])}"><meta property="og:image" content="{SITE}assets/{p.get("img","can")}-{l}.webp"><link rel="icon" href="{up}assets/icon.png"><meta name="theme-color" content="#ff5000">{GUESS if l=="en" else ""}<link rel="stylesheet" href="{up}assets/style.css"></head><body>{SPRITE if k=="kit" else ""}{page(m,k,link,up+"assets",True)}<script src="{up}assets/site.js"></script></body></html>'
        ((S/'de' if l=='de' else S)/m.N['files'][k]).write_text(d)
# preview: one page, views by hash (#en-kit~home = kit with the first answer given)
V=R/'preview';shutil.rmtree(V,ignore_errors=True);shutil.copytree(S/'assets',V/'assets')
for l in M:(V/f'assets/find-{l}.js').write_text(index(l,lambda k,l=l:f'#{l}-{k}'))
hl=lambda L,k:f'#{L}-{k}'
v=''.join(f'<div class="view" id="v-{l}-{k}" lang="{l}"{"" if (l,k)==("en","home") else " hidden"}>{page(m,k,hl,"assets",False)}</div>' for l,m in M.items() for k in m.P)
nav="const show=()=>{const e=document.getElementById('v-'+location.hash.slice(1).split('~')[0])||document.getElementById('v-en-home');document.querySelectorAll('.view').forEach(x=>x.hidden=x!==e);document.documentElement.lang=e.lang;const w=location.hash.split('~')[1],t=w&&[...e.querySelectorAll('[id]')].find(x=>x.id==='~'+w);if(t)t.scrollIntoView();else scrollTo(0,0)};addEventListener('hashchange',show);show();"
(V/'index.html').write_text(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Canned Stew &amp; Wi-Fi</title><meta name="claude:search" content="Draft of a two-language article website, English and German, for a YouTube channel about off-grid radio, being prepared and odd true stories. Orange front page with a stew can, a search window and a feed of articles, shop buttons under each radio, plus an interactive kit builder where a stew can fills up as you answer four questions."><style>{css.replace("ASSETS","assets")}</style></head><body>{SPRITE}{v}<script>{{{js}{nav}}}</script></body></html>')

# 404: people type addresses from a video by hand, so guess what they meant before giving up
AL=dict(kit='kit can pack builder dose konfigurator',buy='heltec kaufen',shop='shop shops store amazon gear laden ausrustung',tdeck='tdeck lilygo tdeckplus lilygotdeck',cb='cb cbradio cbfunk cbvsmesh',manet='manet halow openmanet',mesh='mesh lora',core='meshcore',fido='fido',ret='rns nomadnet',hdd='harddrive kiwix wikipedia festplatte',battery='battery akku',setup='start install',rugged='rugged phone handy smartphone',cell='wifi wlan tower',gps='gps spoofing yacht',law='law legal fcc erlaubt',power='power blackout stromausfall',ask='faq questions fragen',legal='impressum privacy datenschutz contact kontakt')
sq=lambda s:re.sub('[^a-z0-9]','',s.lower())
G={}
for l in('de','en'):
    for k,f in M[l].N['files'].items():
        if k!='home': G.setdefault(sq(f[:-5]),{})[l]=url(l,k)[len(SITE)-1:]
for k,v in AL.items():
    for w in v.split(): G.setdefault(w,{l:url(l,k)[len(SITE)-1:] for l in M})
T4=dict(en=('Somebody ate this page','The address is off by a letter or two, or the page never existed. Tell us what the video was about and we will find it.'),de=('Diese Seite hat jemand aufgegessen','In der Adresse stimmt ein Buchstabe nicht, oder es gab die Seite nie. Sag uns, worum es im Video ging, dann finden wir sie.'))
def lost(l):
    m=M[l];N=m.N;ab=lambda L,k:url(L,k)[len(SITE)-1:]
    x=f'<div id="l-{l}" lang="{l}"{" hidden" if l=="de" else ""}><div class="top"><nav class="wrap"><a class="logo" href="{ab(l,"home")}">{E(N["name"])}</a></nav><div class="wrap hero"><div><h1>{T4[l][0]}</h1><p>{T4[l][1]}</p><button type="button" class="seek" data-find>{ic("find")}<span>{N["find"]}</span></button><div class="chips">'+''.join(f'<a href="{ab(l,i)}">{N["short"][i]}</a>' for i in['shop','buy','setup','kit']+RECENT)+f'</div></div><div class="cann">{WAVES}{pic("can",l,"210px","")}</div></div></div>{tabs(m,"",ab)}{finder(m,ab)}</div>'
    return x.replace('ASSETS','/assets')
(S/'404.html').write_text('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Canned Stew &amp; Wi-Fi</title><script>{const G='+json.dumps(G)+',p=location.pathname.toLowerCase(),de=/^\\/de(\\/|$)/.test(p),w=p.replace(/^\\/de(?=\\/|$)/,"").replace(/\\.html?$|index/g,"").replace(/[^a-z0-9]/g,"");let k=G[w]?w:w.length>3&&(Object.keys(G).find(x=>x.startsWith(w))||Object.keys(G).filter(x=>x.length>3&&w.startsWith(x)).sort((a,b)=>b.length-a.length)[0]);const g=G[k];if(!w&&p!=="/")location.replace(de?"/de/":"/");else if(g)location.replace((de&&g.de||g.en||g.de)+location.hash);self.DE=de}</script><link rel="icon" href="/assets/icon.png"><link rel="stylesheet" href="/assets/style.css"></head><body>'+lost('en')+lost('de')+'<script>if(DE){document.getElementById("l-en").hidden=true;document.getElementById("l-de").hidden=false;document.documentElement.lang="de"}</script><script src="/assets/site.js"></script></body></html>')
