"""Builds every page from content.py.   python3 source/build.py
Pages are written to the folder above. Edit words in content.py, look in assets/css, behaviour in assets/js."""
import json, os, re, sys
from html import escape
from urllib.parse import quote
import content as C
HERE = os.path.dirname(os.path.abspath(__file__))
ICONS = os.path.join(HERE, 'icons')

def t(p): return f'<span lang="en">{p[0]}</span><span lang="gu">{p[1]}</span>'
def wa(msg): return f'https://wa.me/{C.WA}?text={quote(msg)}'
HELLO = wa('Hello Ami Hospital, I would like to book an appointment.')
def out(href, inner, cls=''): return f'<a{" class=%r" % cls if cls else ""} href="{href}" target="_blank" rel="noopener">{inner}</a>'.replace("'", '"')
L = lambda page, sub='': '{{L:%s:%s}}' % (page, sub)

used = {}
def icon(n, i=0, kind=None):
    k = re.sub(r'\W', '-', n); used[k] = n
    kind = kind or ('beat' if 'heart' in n or 'blood' in n or n.endswith('health') else 'sway' if any(w in n for w in ('tooth', 'odonto', 'bone', 'leg', 'arm', 'stetho', 'thermo', 'wand', 'glass', 'dental')) else 'bob')
    return f'<span class="ico {kind}" style="--t:-{(i * .7) % 4.6:.1f}s" aria-hidden="true"><svg viewBox="0 0 48 48"><use href="#o-{k}"/></svg><svg viewBox="0 0 48 48"><use href="#f-{k}"/></svg></span>'
def sprite(html):
    s = ''
    for k, n in sorted(used.items()):
        if f'#o-{k}"' not in html: continue
        for a, f in (('o', 'outline'), ('f', 'filled')):
            x = open(f'{ICONS}/{f}/{k}.svg').read()
            x = re.sub(r'^.*?<svg[^>]*>|</svg>\s*$', '', x, flags=re.S)
            x = re.sub(r'fill="(?!none)[^"]*"', 'fill="currentColor"', x)
            x = re.sub(r'\b(id="|url\(#)([\w-]+)', lambda m: f'{m[1]}{a}{k}-{m[2]}', x)
            s += f'<symbol id="{a}-{k}" viewBox="0 0 48 48">{x.strip()}</symbol>'
    return f'<svg width="0" height="0" style="position:absolute" aria-hidden="true">{s}</svg>' if s else ''
UI = {
 'phone': '<path d="M14 5c2 0 3 1 4 3l3 7c.6 2 0 3-1 4l-3 3c2 4 5 7 9 9l3-3c1-1 2.500-1.500 4-1l7 3c2 1 3 2 3 4 0 6-4 9-9 9C18 42 6 30 5 14c0-5 3-9 9-9Z"/>',
 'wa': '<path fill-rule="evenodd" d="M24 4a20 20 0 0 0-17 30L4 44l10-3A20 20 0 1 0 24 4Zm-7 9c1 0 2 0 2.500 1.300l2 4.700c.300 1-.300 1.700-1.800 3.400 2 3.500 4.500 5.400 7.800 6.800 1.500-2 2-2.800 3-2.400l5 2.400c1 .5.8 2 .3 3.300-1 2.500-4 3.500-6 3.300C21 35 13 27 12.500 19.500 12.400 16 15 13 17 13Z"/>',
 'pin': '<path fill-rule="evenodd" d="M24 3a16 16 0 0 1 16 16c0 11-10 19-16 26C18 38 8 30 8 19A16 16 0 0 1 24 3Zm0 10a6 6 0 1 0 0 12 6 6 0 0 0 0-12Z"/>',
 'star': '<path d="m24 4 6.200 13 14.300 1.900-10.500 9.900 2.700 14.200L24 36l-12.700 7 2.700-14.200L3.500 18.900 17.800 17Z"/>'}
def ui(n): return f'<svg class="ui" viewBox="0 0 48 48" aria-hidden="true">{UI[n]}</svg>'

def hm(m, ap=True):
    h, k = divmod(m, 60); s = f'{(h - 1) % 12 + 1}:{k:02d}'
    return s + (' PM' if h >= 12 else ' AM') if ap else s
def rng(a, b): return f'{hm(a, (a < 720) != (b < 720))} – {hm(b)}'
def part(a): return ('Morning', 'સવારે') if a < 720 else ('Afternoon', 'બપોરે') if a < 1020 else ('Evening', 'સાંજે')
def now(d): return f'<span class="now" data-opd="{json.dumps(d["opd"])}" hidden>{t(("Open now", "હાલ ચાલુ"))}</span>'
def book(d): return wa(f'Hello Ami Hospital, I would like to book with {d["name"][0]} ({d["role"][0]}).')
WA_BTN = out(HELLO, ui('wa') + t(('WhatsApp us', 'WhatsApp કરો')), 'btn')
CALL = f'<a class="btn line" href="tel:{C.TEL}">{ui("phone")}{C.SHOW}</a>'
STARS = '<span class="stars" aria-hidden="true">★★★★★</span>'

WINGS = '<svg class="w" viewBox="0 0 520 320" preserveAspectRatio="none" aria-hidden="true"><path fill="#d93f01" d="M40 20C140 62 270 30 370 84 450 128 500 190 520 270V120C470 70 400 40 320 30 210 16 120 44 40 20Z"/><path fill="#5553a0" d="M20 92C120 136 250 104 350 158 420 196 470 246 495 320H520V290C490 210 430 150 350 122 240 84 120 122 20 92Z"/><path fill="#32306f" d="M0 168C110 214 240 182 330 234 372 258 402 286 420 320H520V318C470 250 400 204 320 186 210 160 100 204 0 168Z"/></svg>'
def head(title, sub, ic=None):
    return f'<section class="top dark"><div class="in"><div><h1>{t(title)}</h1><p>{t(sub)}</p></div></div><div class="art">{WINGS}</div></section>'
def opd_table():
    rows = ''.join(f'<tr><th scope="row">{t(d["name"])}<small>{t(d["role"])}</small>{now(d)}</th>' + ''.join(f'<td><span>{rng(a, b)}</span></td>' for a, b in d['opd']) + '</tr>' for d in C.DOCTORS)
    return f'<table class="opd"><thead><tr><th>{t(("Doctor", "ડૉક્ટર"))}</th><th>{t(("Day OPD", "દિવસની OPD"))}</th><th>{t(("Evening OPD", "સાંજની OPD"))}</th></tr></thead><tbody>{rows}</tbody></table>'

def lanes():
    said = [(('Supportive staff', 'મદદરૂપ સ્ટાફ'), ('Mentioned by patients on Google', 'Google પર દર્દીઓએ જણાવ્યું')),
            (('The operation is explained before it is done', 'ઓપરેશન પહેલાં પૂરી સમજ'), ('Mentioned by patients on Google', 'Google પર દર્દીઓએ જણાવ્યું')),
            (('A friendly, cooperative atmosphere', 'મળતાવડું અને સહકારભર્યું વાતાવરણ'), ('Mentioned by patients on Google', 'Google પર દર્દીઓએ જણાવ્યું')),
            ((f'{C.RATING} out of 5 from {C.COUNT} reviews', f'{C.COUNT} રિવ્યૂમાંથી 5 માંથી {C.RATING}'), (f'Google, {C.ASOF[0]}', f'Google, {C.ASOF[1]}'))]
    ask = [(('Treated for piles, hernia or stones?', 'હરસ, હર્નિયા કે પથરીની સારવાર લીધી?'),), (('Knee, fracture or back treatment?', 'ઘૂંટણ, ફ્રેક્ચર કે કમરની સારવાર લીધી?'),), (('Had a tooth treated here?', 'અહીં દાંતની સારવાર લીધી?'),), (('Recovered from a fever or sugar problem?', 'તાવ કે સુગરની સારવાર લીધી?'),)]
    a = ''.join(out(C.MAP, f'<b>{t(x)}</b><small>{t(y)}</small>', 'rv') for x, y in said)
    b = ''.join(out(C.MAP, f'<b>{t(x)}</b><small>{t(("Share your experience on Google", "Google પર તમારો અનુભવ જણાવો"))}</small>', 'rv') for (x,) in ask)
    return f'<div class="lanes"><div class="lane"><div>{a}</div></div><div class="lane back"><div>{b}</div></div></div>'
SCORE = f'<div class="score"><b>{C.RATING}</b><div>{STARS}{t((f"{C.COUNT} reviews on Google, {C.ASOF[0]}", f"Google પર {C.COUNT} રિવ્યૂ, {C.ASOF[1]}"))}</div></div>'

def sec(label, title, sub, body, mist=False, id='', more=None):
    """Every section on the site uses this one pattern."""
    m = f'<p class="mid"><a class="more" href="{more[0]}">{t(more[1])}</a></p>' if more else ''
    s = f'<p>{t(sub)}</p>' if sub else ''
    return f'<section class="{"mist " if mist else ""}"{f" id={chr(34)}{id}{chr(34)}" if id else ""}><div class="sec in"><div class="hd"><h2>{t(title)}</h2>{s}</div>{body}{m}</div></section>'
def pane(ic_html): return f'<span class="pane"><i></i>{ic_html}</span>'
def cards(items, cls='c4'): return f'<ul class="cards {cls}">' + ''.join(f'<li>{icon(i, n)}<h3>{t(a)}</h3><p>{t(b)}</p></li>' for n, (i, a, b) in enumerate(items)) + '</ul>'
def stock(n, alt): return f'<figure class="pix"><img src="assets/img/stock-{n}.jpg" width="800" height="600" alt="{alt}" loading="lazy"><figcaption>{t(("Representative image", "પ્રતીકાત્મક ફોટો"))}</figcaption></figure>'
def ticks(x): return '<ul class="ticks">' + ''.join(f'<li>{t(k)}</li>' for k in x) + '</ul>'
def fac(): return '<ul class="fac">' + ''.join(f'<li>{pane(icon(i, n))}<span>{t(x)}</span></li>' for n, (i, x) in enumerate(C.FAC)) + '</ul>'
def split(pic, label, title, text, body, flip=False, mist=False):
    return f'<section class="{"mist" if mist else ""}"><div class="sec in two{" flip" if flip else ""}">{pic}<div><h2>{t(title)}</h2><p>{t(text)}</p>{body}</div></div></section>'
def own(k, w, h, alt): return f'<figure class="pix"><img src="assets/img/{k}.jpg" width="{w}" height="{h}" alt="{alt}" loading="lazy"></figure>'
def visit(mist=False):
    return split(own('building', 1448, 900, 'Ami Hospital building'), ('Location', 'સ્થળ'), ('Visit us on Waghodia Road', 'વાઘોડિયા રોડ પર અમને મળો'), C.ADDR, f'<div class="acts">{out(C.MAP, ui("pin") + t(("Get directions", "રસ્તો જુઓ")), "btn")}{CALL}</div>', mist=mist)

def p_index():
    dep = ''.join(f'<a href="{L("services", d["tab"])}">{pane(icon(d["icon"], n))}<span>{t(d["dept"])}<small>{t(d["name"]) if "name" in d else t(("Available here", "અહીં ઉપલબ્ધ"))}</small></span></a>' for n, d in enumerate(C.DOCTORS + [C.OTHER]))
    names = [d['dept'] for d in C.DOCTORS] + [x[0] for g, *x in C.SURG if g in ('lap', 'ortho', 'laser')]
    run = ''.join(f'<li><span class="node"></span>{t(x)}</li>' for x in names) * 2
    return f"""<section class="hero dark"><div class="in"><div><h1>{t(("Your care comes first.", "તમારી સંભાળ સૌથી પહેલાં."))}</h1>
<p>{t(("Surgery, orthopedics, medicine and dental care under one roof on Waghodia Road, Vadodara.", "વડોદરાના વાઘોડિયા રોડ પર સર્જરી, ઓર્થોપેડિક, મેડિસિન અને દાંતની સારવાર એક જ જગ્યાએ."))}</p>
<div class="acts">{WA_BTN}{CALL}</div>
<ul class="spots"><li><span>{t(("24×7 emergency, ICU and cashless facility", "24×7 ઇમરજન્સી, ICU અને કેશલેસ સુવિધા"))}</span></li><li><a href="{L("reviews")}"><b>{C.RATING} / 5</b> {t((f"from {C.COUNT} Google reviews", f"Google ના {C.COUNT} રિવ્યૂ પરથી"))}</a></li></ul></div>
<div class="shot"><img src="assets/img/hero.jpg" width="1448" height="900" alt="Ami Hospital" fetchpriority="high"></div></div></section>
<div class="run" aria-hidden="true"><ul>{run}</ul></div>""" + \
    split(own('waiting', 1448, 1086, 'Waiting area'), ('About us', 'અમારા વિશે'), ('A hospital that takes time for you', 'તમને સમય આપતી હોસ્પિટલ'), ('Illness worries the whole family. At Ami Hospital we keep things clear, calm and personal, from the first visit to the last dressing.', 'બીમારી આખા પરિવારને ચિંતામાં મૂકે છે. અમી હોસ્પિટલમાં પહેલી મુલાકાતથી છેલ્લા ડ્રેસિંગ સુધી દરેક વાત સ્પષ્ટ, શાંતિથી અને પોતાનાપણાથી થાય છે.'),
        ticks([('Surgery, orthopedics, medicine and dental in one place', 'સર્જરી, ઓર્થોપેડિક, મેડિસિન અને ડેન્ટલ એક જ જગ્યાએ'), ('X-ray, sonography and laboratory in the hospital', 'એક્સ-રે, સોનોગ્રાફી અને લેબોરેટરી હોસ્પિટલમાં'), ('Help with cashless papers', 'કેશલેસના કાગળોમાં મદદ')]) + f'<a class="btn line" href="{L("about")}">{t(("More about us", "અમારા વિશે વધુ"))}</a>') + \
    sec(('Our promise', 'અમારું વચન'), ('How we look after you', 'અમે તમારી સંભાળ કેવી રીતે રાખીએ છીએ'), None, cards(C.CARE), True) + \
    sec(('Departments', 'વિભાગો'), ('Which care do you need?', 'તમને કઈ સારવાર જોઈએ છે?'), ('Choose a department to see every problem it treats.', 'વિભાગ પસંદ કરો અને જુઓ કઈ તકલીફોની સારવાર થાય છે.'), f'<div class="depts">{dep}</div>', more=(L('services'), ('See all services', 'બધી સેવાઓ જુઓ'))) + \
    split(stock('surgery', 'An operation in progress'), ('Surgery', 'સર્જરી'), ('An operation, explained before it is done', 'ઓપરેશન પહેલાં પૂરી સમજ'), ('You will know why it is advised, how it is done and how you will be cared for afterwards.', 'ઓપરેશન કેમ જરૂરી છે, કેવી રીતે થશે અને પછી તમારી સંભાળ કેવી રીતે રખાશે તે તમને સમજાવાશે.'),
        ticks([('Laparoscopic: hernia, gall bladder, appendix', 'લેપ્રોસ્કોપિક: હર્નિયા, પિત્તાશય, એપેન્ડિક્સ'), ('Laser: piles, fissure, fistula, kidney stone', 'લેસર: હરસ, ફિશર, ભગંદર, કિડનીની પથરી'), ('Orthopedic: fracture, knee and hip replacement, spine', 'ઓર્થોપેડિક: ફ્રેક્ચર, ઘૂંટણ અને થાપાનો સાંધો, કરોડરજ્જુ')]) + f'<a class="btn line" href="{L("surgeries")}">{t(("Compare surgeries", "સર્જરીની સરખામણી"))}</a>', True, True) + \
    sec(('Timings', 'સમય'), ('OPD, Monday to Saturday', 'OPD, સોમવારથી શનિવાર'), ('Message before you come so you wait less.', 'ઓછી રાહ જોવી પડે તે માટે આવતાં પહેલાં મેસેજ કરો.'), f'<div class="box">{opd_table()}</div>', more=(L('doctors'), ('Meet the doctors', 'ડૉક્ટર્સને મળો'))) + \
    sec(('Facilities', 'સુવિધાઓ'), ('What you will find here', 'અહીં ઉપલબ્ધ સુવિધાઓ'), None, fac(), True, more=(L('gallery'), ('See photos of the hospital', 'હોસ્પિટલના ફોટા જુઓ'))) + \
    visit()

def p_about():
    st = ''.join(f'<li><b>{n + 1:02d}</b><h3>{t(a)}</h3><p>{t(b)}</p></li>' for n, (a, b) in enumerate(C.CASHLESS))
    return head(('About Ami Hospital', 'અમી હોસ્પિટલ વિશે'), ('A multispeciality hospital on Waghodia Road, Vadodara.', 'વડોદરાના વાઘોડિયા રોડ પર મલ્ટીસ્પેશ્યાલિટી હોસ્પિટલ.')) + \
    split(own('reception', 1050, 900, 'Reception'), ('Who we are', 'અમે કોણ છીએ'), ('Good treatment starts with listening', 'સારી સારવારની શરૂઆત સાંભળવાથી થાય છે'), ('Ami Hospital brings surgeons, an orthopedic doctor, a physician and a dentist together, so a family can get most of its care in one place. Emergency and ICU care are available day and night.', 'અમી હોસ્પિટલમાં સર્જન, ઓર્થોપેડિક ડૉક્ટર, ફિઝિશિયન અને ડેન્ટિસ્ટ સાથે મળીને કામ કરે છે, જેથી પરિવારને મોટા ભાગની સારવાર એક જ જગ્યાએ મળે. ઇમરજન્સી અને ICU દિવસ-રાત ઉપલબ્ધ છે.'), f'<div class="acts"><a class="btn line" href="{L("doctors")}">{t(("Meet the doctors", "ડૉક્ટર્સને મળો"))}</a></div>') + \
    sec(('Our values', 'અમારા મૂલ્યો'), ('What we stand for', 'અમે શું માનીએ છીએ'), None, cards(C.VALUES), True) + \
    split(stock('icu', 'Intensive care equipment'), ('Critical care', 'ગંભીર દર્દીઓની સંભાળ'), ('Emergency and ICU, day and night', 'ઇમરજન્સી અને ICU, દિવસ-રાત'), ('Accidents, chest pain, breathing trouble and severe pain cannot wait for OPD hours.', 'અકસ્માત, છાતીનો દુખાવો, શ્વાસની તકલીફ અને સખત દુખાવો OPD ના સમયની રાહ જોઈ શકતા નથી.'), f'<div class="acts"><a class="btn red" href="tel:{C.TEL}">{ui("phone")}<span>{t(("Emergency:", "ઇમરજન્સી:"))} {C.SHOW}</span></a></div>', True) + \
    sec(('Cashless', 'કેશલેસ'), ('How cashless treatment works', 'કેશલેસ સારવાર કેવી રીતે થાય છે'), ('Approval and cover depend on your insurance company and policy.', 'મંજૂરી અને કવર તમારી વીમા કંપની અને પોલિસી પર આધાર રાખે છે.'), f'<ol class="cards c4 num">{st}</ol>', True) + \
    sec(('Facilities', 'સુવિધાઓ'), ('What you will find here', 'અહીં ઉપલબ્ધ સુવિધાઓ'), None, fac(), more=(L('gallery'), ('See photos of the hospital', 'હોસ્પિટલના ફોટા જુઓ')))

TAG = {'O': ('OPD', 'OPD'), 'S': ('Operation', 'ઓપરેશન'), 'B': ('OPD or operation', 'OPD અથવા ઓપરેશન')}
def p_services():
    al = C.DOCTORS + [C.OTHER]
    tabs = ''.join(f'<button role="tab" id="t-{d["tab"]}" aria-controls="p-{d["tab"]}" aria-selected="{"false" if n else "true"}" tabindex="{-1 if n else 0}">{t(d["dept"])}</button>' for n, d in enumerate(al))
    pan = ''
    for n, d in enumerate(al):
        face = f'<img src="assets/img/{d["id"]}.webp" alt="" width="96" height="96">' if 'name' in d else icon(d['icon'])
        nm = f'<h2>{t(d["name"])}</h2><b>{t(d["role"])}</b> {now(d)}' if 'name' in d else f'<h2>{t(d["dept"])}</h2>'
        btn = out(book(d) if 'name' in d else wa('Hello Ami Hospital, I would like to know the visiting time for uro / endoscopy / cosmetic surgery.'), ui('wa') + t(('Book on WhatsApp', 'WhatsApp પર બુક કરો')), 'btn')
        li = ''.join(f'<li>{pane(icon(i, k))}<div class="tx"><h3>{t(a)}</h3><p>{t(b)}</p><span class="tag {ty}">{t(TAG[ty])}</span></div></li>' for k, (i, ty, a, b) in enumerate(d['items']))
        pan += f'<div role="tabpanel" id="p-{d["tab"]}" aria-labelledby="t-{d["tab"]}"{" hidden" if n else ""}><div class="who"><div class="face">{face}</div><div>{nm}</div><p>{t(d["intro"])}</p>{btn}</div><ul class="cards c4 tiles">{li}</ul></div>'
    return head(('Our services', 'અમારી સેવાઓ'), ('What each doctor treats, in OPD and in the operation theatre.', 'દરેક ડૉક્ટર OPD અને ઓપરેશન થિયેટરમાં કઈ સારવાર આપે છે.')) + f'<section class="sec in"><div class="chips" role="tablist" aria-label="Departments">{tabs}</div>{pan}</section>'

def chips(key, items): return f'<div class="chips" data-for="{key}" role="group" aria-label="Filter">' + ''.join(f'<button data-v="{v}" aria-pressed="{"true" if v == "all" else "false"}">{t(x)}</button>' for v, x in items) + '</div>'
def p_surgeries():
    H = [('Surgery', 'સર્જરી'), ('Signs you may notice', 'દેખાતાં લક્ષણો'), ('How it is done', 'કેવી રીતે થાય છે'), ('Care afterwards', 'પછીની સંભાળ')]
    rows = ''.join(f'<tr data-sg="{g}"><th scope="row">{t(r[0])}</th>' + ''.join(f'<td data-en="{H[k + 1][0]}" data-gu="{H[k + 1][1]}">{t(x)}</td>' for k, x in enumerate(r[1:])) + '</tr>' for g, *r in C.SURG)
    S = [(('Before the operation', 'ઓપરેશન પહેલાં'), [('Examination, reports and a fitness check', 'તપાસ, રિપોર્ટ અને ફિટનેસ ચેક'), ('Choices, risks, stay and cost explained to you and your family', 'વિકલ્પો, જોખમ, રોકાણ અને ખર્ચની તમને અને પરિવારને સમજ'), ('Help with cashless papers', 'કેશલેસના કાગળોમાં મદદ')]),
         (('On the day', 'ઓપરેશનના દિવસે'), [('Identity, side and procedure checked again', 'નામ, બાજુ અને ઓપરેશનની ફરી ખાતરી'), ('Anaesthesia and monitoring through the operation', 'એનેસ્થેસિયા અને સતત દેખરેખ'), ('Your family is told when it is over', 'ઓપરેશન પૂરું થાય ત્યારે પરિવારને જાણ')]),
         (('Going home and after', 'ઘરે ગયા પછી'), [('Pain relief, food and walking advice', 'દુખાવામાં રાહત, ખોરાક અને ચાલવાની સલાહ'), ('Medicines explained, with a follow-up date', 'દવાની સમજ અને ફોલો-અપની તારીખ'), ('A number to message if something feels wrong', 'તકલીફ લાગે તો મેસેજ કરવા માટે નંબર')])]
    st = ''.join(f'<li><b>{n + 1:02d}</b><h3>{t(a)}</h3>{ticks(b)}</li>' for n, (a, b) in enumerate(S))
    tab = f'{chips("sg", C.SG)}<div class="box"><table id="stable"><thead><tr>{"".join(f"<th>{t(h)}</th>" for h in H)}</tr></thead><tbody>{rows}</tbody></table></div><p class="note">{t((f"Severe pain, heavy bleeding, high fever or repeated vomiting should not wait. Call {C.SHOW} at any hour.", f"સખત દુખાવો, વધુ લોહી, ઊંચો તાવ કે વારંવાર ઊલટી હોય તો રાહ ન જુઓ. કોઈ પણ સમયે {C.SHOW} પર ફોન કરો."))}</p>'
    return head(('Surgeries', 'સર્જરી'), ('An operation is a big decision. Read what it involves, then ask us everything.', 'ઓપરેશન મોટો નિર્ણય છે. તેમાં શું થાય છે તે વાંચો, પછી અમને બધું પૂછો.')) + \
    sec(('Compare', 'સરખામણી'), ('Surgeries at a glance', 'સર્જરી એક નજરમાં'), ('The right choice depends on your examination and reports.', 'યોગ્ય પસંદગી તમારી તપાસ અને રિપોર્ટ પર આધાર રાખે છે.'), tab) + \
    sec(('Our care', 'અમારી સંભાળ'), ('We stay with you through it', 'દરેક પગલે અમે તમારી સાથે'), None, f'<ol class="cards c3 num">{st}</ol>', True)

def p_doctors():
    a = ''.join(f'<article><div class="pic"><img src="assets/img/{d["id"]}.webp" alt="{d["name"][0]}" loading="lazy">{now(d)}</div><div class="tx"><h2>{t(d["name"])}</h2><b>{t(d["role"])}</b><dl>{"".join(f"<div><dt>{t(part(x))}</dt><dd>{rng(x, y)}</dd></div>" for x, y in d["opd"])}</dl><div class="acts">{out(book(d), ui("wa") + t(("Book", "બુક કરો")), "btn")}<a class="btn line" href="{L("services", d["tab"])}">{t(("Services", "સેવાઓ"))}</a></div></div></article>' for d in C.DOCTORS)
    return head(('Our doctors', 'અમારા ડૉક્ટર્સ'), ('OPD runs from Monday to Saturday. Book on WhatsApp so you wait less.', 'OPD સોમવારથી શનિવાર ચાલે છે. ઓછી રાહ જોવી પડે તે માટે WhatsApp પર બુક કરો.')) + f'<section class="sec in"><div class="docs">{a}</div><p class="note mid"><b>{t(("Nayanaben A. Shah", "નયનાબેન એ. શાહ"))}</b>, {t(("Administration", "એડમિનિસ્ટ્રેશન"))}</p></section>'

def p_gallery():
    g = ''.join(f'<button class="ph {k}"><img src="assets/img/{k}.jpg" width="{w}" height="{h}" alt="{x[0]}"><b>{t(x)}</b></button>' for k, w, h, x in C.PH)
    b = lambda d, x: f'<button data-d="{d}">{t(x)}</button>'
    return head(('Gallery', 'ગેલેરી'), ('See the hospital before you visit. Select a photo to enlarge it.', 'આવતાં પહેલાં હોસ્પિટલ જુઓ. મોટો કરવા ફોટો પર ક્લિક કરો.')) + f'<section class="sec in"><div class="grid">{g}</div></section><dialog id="view" aria-label="Photo"><img alt=""><div><p></p>{b(-1, ("Previous", "પાછળ"))}{b(1, ("Next", "આગળ"))}{b(0, ("Close", "બંધ કરો"))}</div></dialog>'

def p_reviews():
    q = ''.join(f'<details data-faq="{g}"><summary>{t((a, c))}</summary><p>{t((b, d))}</p></details>' for g, a, b, c, d in C.FAQ)
    r = f'<div class="rate-row">{SCORE}<div class="acts">{out(C.MAP, ui("star") + t(("Read all reviews", "બધા રિવ્યૂ વાંચો")), "btn navy")}{out(C.MAP, t(("Write a review", "રિવ્યૂ લખો")), "btn line")}</div></div>'
    f = f'<input id="find" type="search" aria-label="Search questions" data-en="Search, for example: root canal" data-gu="શોધો, જેમ કે: રૂટ કેનાલ">{chips("faq", C.FC)}<div class="q">{q}</div><p id="none" hidden>{t(("No question matches. Ask us on WhatsApp.", "આવો પ્રશ્ન મળ્યો નથી. WhatsApp પર પૂછો."))}</p>'
    return head(('Reviews and FAQs', 'રિવ્યૂ અને પ્રશ્નો'), ('What patients say on Google, and answers to common doubts.', 'Google પર દર્દીઓ શું કહે છે, અને સામાન્ય શંકાઓના જવાબ.')) + \
    sec(('Reviews', 'રિવ્યૂ'), ('What our patients say', 'અમારા દર્દીઓ શું કહે છે'), ('Reviews are written by patients on Google. We do not edit them.', 'રિવ્યૂ દર્દીઓએ Google પર લખેલા છે. અમે તેમાં ફેરફાર કરતા નથી.'), r) + f'<div class="wide">{lanes()}</div>' + \
    sec(('FAQs', 'પ્રશ્નો'), ('Frequently asked questions', 'વારંવાર પૂછાતા પ્રશ્નો'), ('General answers. Your doctor’s advice comes first.', 'સામાન્ય જવાબ. તમારા ડૉક્ટરની સલાહ સૌથી પહેલાં.'), f, True, 'faqs')

def p_contact():
    r = out(HELLO, f'{ui("wa")}<b>WhatsApp</b>{C.SHOW}', 'go') + f'<a href="tel:{C.TEL}">{ui("phone")}<b>{t(("Appointment", "એપોઇન્ટમેન્ટ"))}</b>{C.SHOW}</a>' + f'<a class="em" href="tel:{C.TEL}">{ui("phone")}<b>{t(("Emergency, 24×7", "ઇમરજન્સી, 24×7"))}</b>{C.SHOW}</a>' + out(C.MAP, f'{ui("pin")}<b>{t(("Directions", "રસ્તો"))}</b>{t(("Open in Google Maps", "Google Maps માં ખોલો"))}')
    ask = ''.join(out(wa(f'Hello Ami Hospital, I have a question about {d["dept"][0]}.'), t(d['dept'])) for d in C.DOCTORS) + out(wa('Hello Ami Hospital, I have a question about uro, endoscopy or cosmetic surgery.'), t(C.OTHER['dept'])) + out(wa('Hello Ami Hospital, I have a question about cashless treatment.'), t(('Cashless and insurance', 'કેશલેસ અને ઇન્શ્યોરન્સ'))) + out(wa('Hello Ami Hospital, I would like to ask about X-ray, sonography or laboratory tests.'), t(('X-ray, sonography, lab', 'એક્સ-રે, સોનોગ્રાફી, લેબ')))
    return head(('Contact us', 'સંપર્ક કરો'), ('The quickest way to reach us is WhatsApp. In an emergency, call.', 'સૌથી ઝડપી રસ્તો WhatsApp છે. ઇમરજન્સીમાં ફોન કરો.')) + f'<section class="sec in"><div class="reach">{r}</div></section>' + \
    sec(('WhatsApp', 'WhatsApp'), ('What is your question about?', 'તમારો પ્રશ્ન શેના વિશે છે?'), ('Choose one and WhatsApp opens with your message started.', 'એક પસંદ કરો એટલે WhatsApp માં મેસેજ તૈયાર ખુલશે.'), f'<div class="ask">{ask}</div>', True) + visit() + \
    sec(('Timings', 'સમય'), ('OPD, Monday to Saturday', 'OPD, સોમવારથી શનિવાર'), None, f'<div class="box">{opd_table()}</div>', True) + \
    sec(('Reviews', 'રિવ્યૂ'), ('What our patients say', 'અમારા દર્દીઓ શું કહે છે'), None, f'<div class="rate-row">{SCORE}</div>') + f'<div class="wide last">{lanes()}</div>'

DESC = dict(index='Ami Hospital, Waghodia Road, Vadodara: surgery, orthopedics, medicine and dental care, with 24×7 emergency, ICU and cashless facility.', services='What each doctor at Ami Hospital, Vadodara treats, in OPD and by operation.', surgeries='Laparoscopic, uro, laser, orthopedic and dental surgeries at Ami Hospital, Vadodara, compared in a table.', doctors='Doctors at Ami Hospital, Vadodara and their OPD timings, Monday to Saturday.', gallery='Photos of Ami Hospital, Waghodia Road, Vadodara.', reviews='Google rating of Ami Hospital, Vadodara, and 30 common questions answered in English and Gujarati.', about='About Ami Hospital, Waghodia Road, Vadodara: our care, emergency, ICU and cashless treatment.', contact='WhatsApp, phone, address, directions and OPD timings of Ami Hospital, Vadodara.')
BODY = {k: globals()['p_' + k]() for k, _ in C.NAV}
BRAND = '<img src="assets/img/logo.svg" alt="" width="44" height="40">' + t(('Ami Hospital', 'અમી હોસ્પિટલ'))
END = f'<section class="end"><div class="in"><h2>{t(("Not sure whom to see?", "કયા ડૉક્ટરને બતાવવું તે ખબર નથી?"))}</h2><div><p>{t(("Tell us the problem on WhatsApp and we will guide you.", "WhatsApp પર તકલીફ લખો, અમે માર્ગદર્શન આપીશું."))}</p><div class="acts">{WA_BTN}{CALL}</div></div></div></section>'
LD = json.dumps({"@context": "https://schema.org", "@type": "Hospital", "name": "Ami Hospital", "telephone": C.TEL, "address": {"@type": "PostalAddress", "streetAddress": "Opp. Adarsh Hostel, near Ambe School, Bapod Jakat Naka, Waghodia Road", "addressLocality": "Vadodara", "addressRegion": "Gujarat", "postalCode": "390019", "addressCountry": "IN"}})

def shell(main, title, desc, page, bundle=False):
    nav = lambda: ''.join(f'<a href="{L(k)}"{" aria-current=%spage%s" % (chr(34), chr(34)) if k == page else ""}>{t(x)}</a>' for k, x in C.NAV)
    search = '<meta name="claude:search" content="Website for Ami Hospital on Waghodia Road, Vadodara, in English and Gujarati. Eight pages: home, about, services by doctor with animated icons, surgery comparison table, doctors with OPD timings, gallery, reviews with 30 searchable questions, and contact through WhatsApp. White pages with navy and orange from the hospital logo.">' if bundle else ''
    h = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>{search}
<meta name="description" content="{desc}">
<link rel="icon" href="assets/img/logo.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..125,400..700&family=IBM+Plex+Sans:wght@400;500;600&family=Anek+Gujarati:wght@400..700&display=swap">
<link rel="stylesheet" href="assets/css/style.css">
<script>try{{if(localStorage.getItem('ami-lang')==='gu')document.documentElement.lang='gu'}}catch(e){{}}</script>
<script type="application/ld+json">{LD}</script>
</head>
<body data-page="{page}"{" data-bundle" if bundle else ""}>
{{{{SPRITE}}}}
<header><div class="barin"><a class="brand" href="{L("index")}">{BRAND}</a><nav id="menu" aria-label="Main">{nav()}</nav><div class="lang" role="group" aria-label="Language"><button id="l-en" aria-pressed="true">Eng</button><button id="l-gu" aria-pressed="false">ગુજ</button></div>{WA_BTN.replace("WhatsApp us", "WhatsApp").replace("WhatsApp કરો", "WhatsApp").replace('class="btn"', 'class="btn" data-magnetic')}<button id="burger" aria-label="Menu" aria-expanded="false" aria-controls="menu"><i></i><i></i><i></i></button></div></header>
<main>{main}</main>
{END}
<footer><div class="in"><div><a class="brand" href="{L("index")}">{BRAND}</a><p>{t(C.ADDR)}</p></div><nav aria-label="Footer">{nav()}</nav><div><p style="margin-top:0"><a href="tel:{C.TEL}">{C.SHOW}</a><br>{t(("Emergency 24×7", "ઇમરજન્સી 24×7"))}<br>{t(("OPD Monday to Saturday", "OPD સોમવારથી શનિવાર"))}</p></div><small>{t(("The information on this website is general. Please see a doctor for advice about your own health.", "આ વેબસાઇટ પરની માહિતી સામાન્ય જાણકારી માટે છે. તમારી તબિયત અંગે ડૉક્ટરની સલાહ લો."))}</small></div></footer>
<nav class="bar" aria-label="Quick actions"><a href="tel:{C.TEL}">{ui("phone")}{t(("Call", "ફોન"))}</a>{out(C.MAP, ui("pin") + t(("Directions", "રસ્તો")))}{out(HELLO, ui("wa") + "WhatsApp")}</nav>
{out(HELLO, ui("wa") + t(("Chat with us", "WhatsApp કરો")), "float")}
<dialog id="hi" autofocus tabindex="-1" aria-labelledby="hi-t"><button class="x" aria-label="Close">×</button><div class="hi-top"><img src="assets/img/logo.svg" alt="" width="76" height="69"><h2 id="hi-t">{t(("Welcome to Ami Hospital", "અમી હોસ્પિટલમાં આપનું સ્વાગત છે"))}</h2></div><div class="hi-in"><p>{t(("Have a health question or need an appointment? Message us on WhatsApp.", "કોઈ તકલીફ છે કે એપોઇન્ટમેન્ટ જોઈએ છે? અમને WhatsApp પર મેસેજ કરો."))}</p>{WA_BTN}<button class="btn line later">{t(("Maybe later", "પછી"))}</button></div></dialog>
<div class="cursor" aria-hidden="true"><span class="cursor-glow"></span><span class="cursor-ring"></span><span class="cursor-dot"></span></div>
<script src="assets/js/reviews.js"></script><script src="assets/js/main.js"></script>
</body>
</html>
'''
    h = re.sub(r'\{\{L:(\w+):(\w*)\}\}', lambda m: ('#' + m[1] + ('-' + m[2] if m[2] else '')) if bundle else (m[1] + '.html' + ('#' + m[2] if m[2] else '')), h)
    return h.replace('{{SPRITE}}', sprite(h))

if __name__ == '__main__':
    dest = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..'))
    for k, x in C.NAV:
        title = 'Ami Hospital, Vadodara' if k == 'index' else f'{x[0]} | Ami Hospital, Vadodara'
        open(f'{dest}/{k}.html', 'w').write(shell(BODY[k], title, DESC[k], k))
    if len(sys.argv) > 2:  # one-file preview
        os.makedirs(sys.argv[2], exist_ok=True)
        m = ''.join(f'<div class="page" id="pg-{k}"{"" if k == "index" else " hidden"}>{BODY[k]}</div>' for k, _ in C.NAV)
        open(f'{sys.argv[2]}/index.html', 'w').write(shell(m, 'Ami Hospital Vadodara', DESC['index'], 'index', True))
    print('built', len(C.NAV), 'pages')
