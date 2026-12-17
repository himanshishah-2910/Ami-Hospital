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
def icon(n):
    k = re.sub(r'\W', '-', n); used[k] = n
    return f'<svg class="ico" viewBox="0 0 48 48" aria-hidden="true"><use href="#o-{k}"/></svg>'
def sprite(html):
    s = ''
    for k in sorted(used):
        if f'#o-{k}"' not in html: continue
        x = open(f'{ICONS}/outline/{k}.svg').read()
        x = re.sub(r'^.*?<svg[^>]*>|</svg>\s*$', '', x, flags=re.S)
        x = re.sub(r'fill="(?!none)[^"]*"', 'fill="currentColor"', x)
        x = re.sub(r'\b(id="|url\(#)([\w-]+)', lambda m: f'{m[1]}{k}-{m[2]}', x)
        s += f'<symbol id="o-{k}" viewBox="0 0 48 48">{x.strip()}</symbol>'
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

def sec(title, sub, body, mist=False, id='', more=None):
    """Every section on the site uses this one pattern."""
    m = f'<p class="mid"><a class="more" href="{more[0]}">{t(more[1])}</a></p>' if more else ''
    s = f'<p>{t(sub)}</p>' if sub else ''
    return f'<section class="{"mist" if mist else ""}"{f" id={chr(34)}{id}{chr(34)}" if id else ""}><div class="sec in"><div class="hd"><h2>{t(title)}</h2>{s}</div>{body}{m}</div></section>'
def own(k, w, h, alt): return f'<figure class="pix"><img src="assets/img/{k}.jpg" width="{w}" height="{h}" alt="{alt}" loading="lazy"></figure>'
def ticks(x): return '<ul class="ticks">' + ''.join(f'<li>{t(k)}</li>' for k in x) + '</ul>'
def split(pic, title, text, body, flip=False, mist=False):
    return f'<section class="{"mist" if mist else ""}"><div class="sec in two{" flip" if flip else ""}">{pic}<div><h2>{t(title)}</h2><p>{t(text)}</p>{body}</div></div></section>'
def steps(items, n): return f'<ol class="cards c{n} num">' + ''.join(f'<li><b>{k + 1:02d}</b><h3>{t(a)}</h3>{b}</li>' for k, (a, b) in enumerate(items)) + '</ol>'

def face(d, lazy=True): return f'<span class="pic"><img src="assets/img/dr-{d["id"]}.jpg" width="900" height="1080" alt="{d["name"][0]}"{" loading=%slazy%s" % (chr(34), chr(34)) if lazy else ""}></span>'
def en(x): return f'<h2 class="en">{x}</h2>'  # these two headings stay in English in both languages
def facility(f):
    """One small block: symbol, name, one line. 24x7 calls, cashless opens WhatsApp."""
    ic, a, x = f; body = f'{icon(ic)}<span><b>{t(a)}</b>{t(x)}</span>'
    if a[0] == C.MAIN[0]: return f'<li class="hot"><a href="tel:{C.TEL}">{body}</a></li>'
    if a[0] == C.MAIN[1]: return '<li>' + out(wa('Hello Ami Hospital, I have a question about cashless treatment.'), body) + '</li>'
    return f'<li><div>{body}</div></li>'
def facilities(all_=True):
    """Home shows the main ones, the services page shows all, in groups."""
    if all_:
        b = '<div class="fgs">' + ''.join(f'<div><h3>{t(h)}</h3><ul class="fc">{"".join(map(facility, x))}</ul></div>' for h, x in C.FAC) + '</div>'
    else:
        by = {f[1][0]: f for _, x in C.FAC for f in x}
        b = f'<ul class="fc six">{"".join(facility(by[n]) for n in C.MAIN)}</ul><p class="mid"><a class="more" href="{L("services", "facilities")}">{t(("See all facilities", "બધી સુવિધાઓ જુઓ"))}</a></p>'
    return f'<section class="fac{" mist" if all_ else ""}"{" id=%sfacilities%s" % (chr(34), chr(34)) if all_ else ""}><div class="sec in"><div class="hd">{en("Our main facilities")}</div>{b}</div></section>'
def also():
    rows = ''.join(f'<div class="run{" back" if n % 2 else ""}{" key" if n == 0 else ""}"><ul>{"".join(f"<li>{t(x)}</li>" for x in r)}{"".join(f"<li aria-hidden=%strue%s>{t(x)}</li>" % (chr(34), chr(34)) for x in r)}</ul></div>' for n, r in enumerate(C.ALSO))
    return f'<section class="avail" id="also"><div class="in">{en("All these surgeries and treatments are available here")}</div>{rows}</section>'

def p_index():
    run = ''.join(f'<li><span class="node"></span>{t(x)}</li>' for x in C.STRIP) * 2
    dep = ''.join(f'<a href="{L("services", d["tab"])}">{face(d)}<span class="tx">{t(d["dept"])}<b>{t(d["name"])}</b><em class="exp">{t(d["exp"])}</em><small>{t(d["short"])}</small></span></a>' for d in C.DOCTORS)
    care = '<ul class="cards c4">' + ''.join(f'<li>{icon(i)}<h3>{t(a)}</h3><p>{t(b)}</p></li>' for i, a, b in C.CARE) + '</ul>'
    return f"""<section class="hero dark"><div class="in"><div><h1>{t(("Your care comes first.", "તમારી સંભાળ સૌથી પહેલાં."))}</h1>
<p>{t(("Surgery, orthopedics, medicine and dental care under one roof on Waghodia Road, Vadodara.", "વડોદરાના વાઘોડિયા રોડ પર સર્જરી, ઓર્થોપેડિક, મેડિસિન અને દાંતની સારવાર એક જ જગ્યાએ."))}</p>
<div class="acts">{WA_BTN}{CALL}</div>
<ul class="spots"><li><span>{t(("24×7 emergency, ICU and cashless facility", "24×7 ઇમરજન્સી, ICU અને કેશલેસ સુવિધા"))}</span></li><li><a href="{L("contact")}"><b>{C.RATING} / 5</b> {t((f"from {C.COUNT} Google reviews", f"Google ના {C.COUNT} રિવ્યૂ પરથી"))}</a></li></ul></div>
<div class="shot"><img src="assets/img/hero.jpg" width="1448" height="900" alt="Ami Hospital" fetchpriority="high"></div></div></section>
<div class="run" aria-hidden="true"><ul>{run}</ul></div>""" + \
    f'<div id="about">' + split(own('waiting', 1448, 1086, 'Waiting area'), ('Good treatment starts with listening', 'સારી સારવારની શરૂઆત સાંભળવાથી થાય છે'), ('Illness worries the whole family. Ami Hospital brings surgeons, an orthopedic doctor, a physician and a dentist together, so your family can get most of its care in one place, calmly and clearly.', 'બીમારી આખા પરિવારને ચિંતામાં મૂકે છે. અમી હોસ્પિટલમાં સર્જન, ઓર્થોપેડિક ડૉક્ટર, ફિઝિશિયન અને ડેન્ટિસ્ટ સાથે મળીને કામ કરે છે, જેથી પરિવારને મોટા ભાગની સારવાર એક જ જગ્યાએ, શાંતિથી અને સ્પષ્ટ સમજ સાથે મળે.'),
        ticks([('Your problem and choices explained in simple words', 'તમારી તકલીફ અને વિકલ્પોની સરળ શબ્દોમાં સમજ'), ('X-ray, sonography and laboratory in the hospital', 'એક્સ-રે, સોનોગ્રાફી અને લેબોરેટરી હોસ્પિટલમાં'), ('Sensitive problems heard in private', 'અંગત તકલીફો ખાનગીમાં સાંભળવામાં આવે છે')])) + '</div>' + \
    sec(('Which care do you need?', 'તમને કઈ સારવાર જોઈએ છે?'), ('Choose a department to meet the doctor and see what is treated.', 'વિભાગ પસંદ કરો, ડૉક્ટરને મળો અને જુઓ કઈ સારવાર થાય છે.'), f'<div class="depts">{dep}</div>', True) + \
    facilities(False) + \
    sec(('OPD, Monday to Saturday', 'OPD, સોમવારથી શનિવાર'), ('Message before you come so you wait less.', 'ઓછી રાહ જોવી પડે તે માટે આવતાં પહેલાં મેસેજ કરો.'), f'<div class="box">{opd_table()}</div>', True) + \
    sec(('How we look after you', 'અમે તમારી સંભાળ કેવી રીતે રાખીએ છીએ'), None, care) + \
    sec(('How cashless treatment works', 'કેશલેસ સારવાર કેવી રીતે થાય છે'), ('Approval and cover depend on your insurance company and policy.', 'મંજૂરી અને કવર તમારી વીમા કંપની અને પોલિસી પર આધાર રાખે છે.'), steps([(a, f'<p>{t(b)}</p>') for a, b in C.CASHLESS], 4), True)

H = [('Signs you may notice', 'દેખાતાં લક્ષણો'), ('How it is done', 'કેવી રીતે થાય છે'), ('Care afterwards', 'પછીની સંભાળ')]
ROWS = {r[1][0]: r for r in C.SURG}
TAG = {'O': ('OPD', 'OPD'), 'S': ('Operation', 'ઓપરેશન'), 'B': ('OPD or operation', 'OPD અથવા ઓપરેશન')}
def name(it):
    """One service: a name to point at or tap, and the details that open."""
    ty, a, b = it
    rows = ''.join('<dl>' + ''.join(f'<div><dt>{t(h)}</dt><dd>{t(x)}</dd></div>' for h, x in zip(H, ROWS[k][2:])) + '</dl>' for k in C.SURG_OF.get(a[0], []))
    return f'<div class="nm{" hi" if a[0] in C.HI else ""}"><button aria-expanded="false">{t(a)}</button><div class="dt" hidden><h3>{t(a)} <span class="tag {ty}">{t(TAG[ty])}</span></h3><p>{t(b)}</p>{rows}</div></div>'
assert {x for v in C.SURG_OF.values() for x in v} == set(ROWS), 'every surgery must be reachable'
def p_services():
    out_ = ''
    jump = ''.join(f'<a href="{L("services", d["tab"])}">{t(d["dept"])}</a>' for d in C.DOCTORS) + f'<a href="{L("services", "facilities")}">{t(("Facilities", "સુવિધાઓ"))}</a>'
    for n, d in enumerate(C.DOCTORS):
        opd = ''.join(f'<div><dt>{t(part(x))}</dt><dd>{rng(x, y)}</dd></div>' for x, y in d['opd'])
        op = [x for x in d['items'] if x[0] == 'S' or x[1][0] in C.SURG_OF]; od = [x for x in d['items'] if x not in op]
        grp = lambda h, x: f'<h3 class="gh">{t(h)}</h3><div class="names">{"".join(map(name, x))}</div>' if x else ''
        out_ += f'''<section class="{"mist" if n % 2 else ""}" id="{d["tab"]}"><div class="sec in prof"><aside><div class="face">{face(d, n > 0)}{now(d)}</div><div class="tm"><dl>{opd}</dl><small>{t(("OPD, Monday to Saturday", "OPD, સોમવારથી શનિવાર"))}</small>{out(book(d), ui("wa") + t(("Book on WhatsApp", "WhatsApp પર બુક કરો")), "btn")}</div></aside>
<div class="role-in"><div class="ttl"><h2>{t(d["name"])}</h2><b class="role">{t(d["role"])}</b><em class="exp">{t(d["exp"])}</em></div><p>{t(d["intro"])}</p><div class="pick">{grp(("Operations available", "ઉપલબ્ધ ઓપરેશન"), op)}{grp(("Treated in OPD", "OPD માં સારવાર"), od)}<div class="show" aria-live="polite"><p class="hint">{t(("Point at or tap a name to read more.", "વધુ વાંચવા નામ પર કર્સર લાવો અથવા ટૅપ કરો."))}</p></div></div></div></div></section>'''
    S = [(('Before the operation', 'ઓપરેશન પહેલાં'), [('Examination, reports and a fitness check', 'તપાસ, રિપોર્ટ અને ફિટનેસ ચેક'), ('Choices, risks, stay and cost explained to you and your family', 'વિકલ્પો, જોખમ, રોકાણ અને ખર્ચની તમને અને પરિવારને સમજ'), ('Help with cashless papers', 'કેશલેસના કાગળોમાં મદદ')]),
         (('On the day', 'ઓપરેશનના દિવસે'), [('Identity, side and procedure checked again', 'નામ, બાજુ અને ઓપરેશનની ફરી ખાતરી'), ('Anaesthesia and monitoring through the operation', 'એનેસ્થેસિયા અને સતત દેખરેખ'), ('Your family is told when it is over', 'ઓપરેશન પૂરું થાય ત્યારે પરિવારને જાણ')]),
         (('Going home and after', 'ઘરે ગયા પછી'), [('Pain relief, food and walking advice', 'દુખાવામાં રાહત, ખોરાક અને ચાલવાની સલાહ'), ('Medicines explained, with a follow-up date', 'દવાની સમજ અને ફોલો-અપની તારીખ'), ('A number to message if something feels wrong', 'તકલીફ લાગે તો મેસેજ કરવા માટે નંબર')])]
    return head(('Our services', 'અમારી સેવાઓ'), ('Meet each doctor and see the operations and OPD treatment available.', 'દરેક ડૉક્ટરને મળો અને ઉપલબ્ધ ઓપરેશન અને OPD સારવાર જુઓ.')) + f'<nav class="jump" aria-label="Departments"><div class="in">{jump}</div></nav>' + out_ + also() + facilities() + \
    sec(('If you need an operation, we stay with you', 'ઓપરેશન જરૂરી હોય તો દરેક પગલે અમે તમારી સાથે'), ('The right choice depends on your examination and reports.', 'યોગ્ય પસંદગી તમારી તપાસ અને રિપોર્ટ પર આધાર રાખે છે.'), steps([(a, ticks(b)) for a, b in S], 3) + f'<p class="adm"><b>{t(("Nayanaben A. Shah", "નયનાબેન એ. શાહ"))}</b>, {t(("Administration", "એડમિનિસ્ટ્રેશન"))}</p>')

def chips(key, items): return f'<div class="chips" data-for="{key}" role="group" aria-label="Filter">' + ''.join(f'<button data-v="{v}" aria-pressed="{"true" if v == "all" else "false"}">{t(x)}</button>' for v, x in items) + '</div>'
def p_gallery():
    g = ''.join(f'<button class="ph {k}"><img src="assets/img/{k}.jpg" width="{w}" height="{h}" alt="{x[0]}"><b>{t(x)}</b></button>' for k, w, h, x in C.PH)
    b = lambda d, x: f'<button data-d="{d}">{t(x)}</button>'
    return head(('Gallery', 'ગેલેરી'), ('See the hospital before you visit. Select a photo to enlarge it.', 'આવતાં પહેલાં હોસ્પિટલ જુઓ. મોટો કરવા ફોટો પર ક્લિક કરો.')) + f'<section class="sec in"><div class="grid">{g}</div></section><dialog id="view" aria-label="Photo"><img alt=""><div><p></p>{b(-1, ("Previous", "પાછળ"))}{b(1, ("Next", "આગળ"))}{b(0, ("Close", "બંધ કરો"))}</div></dialog>'

def p_contact():
    q = ''.join(f'<div class="nm" data-faq="{g}"><button aria-expanded="false">{t((a, c))}</button><div class="dt" hidden><h3>{t((a, c))}</h3><p>{t((b, d))}</p></div></div>' for g, a, b, c, d in C.FAQ)
    r = f'<div class="rate-row">{SCORE}<div class="acts">{out(C.MAP, ui("star") + t(("Read all reviews", "બધા રિવ્યૂ વાંચો")), "btn")}{out(C.MAP, t(("Write a review", "રિવ્યૂ લખો")), "btn line")}</div></div>'
    f = f'<div class="tools"><input id="find" type="search" aria-label="Search questions" data-en="Search, for example: root canal" data-gu="શોધો, જેમ કે: રૂટ કેનાલ">{chips("faq", C.FC)}</div><div class="faqs">{q}</div><p id="none" hidden>{t(("No question matches. Ask us on WhatsApp.", "આવો પ્રશ્ન મળ્યો નથી. WhatsApp પર પૂછો."))}</p>'
    reach = out(HELLO, f'{ui("wa")}<b>WhatsApp</b>{C.SHOW}', 'go') + f'<a href="tel:{C.TEL}">{ui("phone")}<b>{t(("Appointment", "એપોઇન્ટમેન્ટ"))}</b>{C.SHOW}</a>' + f'<a class="em" href="tel:{C.TEL}">{ui("phone")}<b>{t(("Emergency, 24×7", "ઇમરજન્સી, 24×7"))}</b>{C.SHOW}</a>' + out(C.MAP, f'{ui("pin")}<b>{t(("Directions", "રસ્તો"))}</b>{t(("Open in Google Maps", "Google Maps માં ખોલો"))}')
    ask = ''.join(out(wa(f'Hello Ami Hospital, I have a question about {d["dept"][0]}.'), t(d['dept'])) for d in C.DOCTORS) + out(wa('Hello Ami Hospital, I have a question about kidney stone treatment.'), t(('Kidney stone', 'પથરી'))) + out(wa('Hello Ami Hospital, I have a question about endoscopy.'), t(('Endoscopy', 'એન્ડોસ્કોપી'))) + out(wa('Hello Ami Hospital, I have a question about cashless treatment.'), t(('Cashless and insurance', 'કેશલેસ અને ઇન્શ્યોરન્સ'))) + out(wa('Hello Ami Hospital, I would like to ask about X-ray, sonography or laboratory tests.'), t(('X-ray, sonography, lab', 'એક્સ-રે, સોનોગ્રાફી, લેબ')))
    return head(('Reviews and contact', 'રિવ્યૂ અને સંપર્ક'), ('What patients say, answers to common doubts, and every way to reach us.', 'દર્દીઓ શું કહે છે, સામાન્ય શંકાઓના જવાબ, અને અમારો સંપર્ક કરવાની દરેક રીત.')) + \
    sec(('What our patients say', 'અમારા દર્દીઓ શું કહે છે'), ('Reviews are written by patients on Google. We do not edit them.', 'રિવ્યૂ દર્દીઓએ Google પર લખેલા છે. અમે તેમાં ફેરફાર કરતા નથી.'), r, id='reviews') + f'<div class="wide">{lanes()}</div>' + \
    sec(('Frequently asked questions', 'વારંવાર પૂછાતા પ્રશ્નો'), ('Select a question to open its answer. Your doctor’s advice comes first.', 'જવાબ ખોલવા પ્રશ્ન પર ક્લિક કરો. તમારા ડૉક્ટરની સલાહ સૌથી પહેલાં.'), f, True, 'faqs') + \
    sec(('Contact us', 'સંપર્ક કરો'), ('The quickest way to reach us is WhatsApp. In an emergency, call.', 'સૌથી ઝડપી રસ્તો WhatsApp છે. ઇમરજન્સીમાં ફોન કરો.'), f'<div class="reach">{reach}</div><h3 class="gh">{t(("What is your question about? WhatsApp opens with your message started.", "તમારો પ્રશ્ન શેના વિશે છે? WhatsApp માં મેસેજ તૈયાર ખુલશે."))}</h3><div class="ask">{ask}</div>', id='reach') + \
    split(own('building', 1448, 900, 'Ami Hospital building'), ('Visit us on Waghodia Road', 'વાઘોડિયા રોડ પર અમને મળો'), C.ADDR, f'<div class="acts">{out(C.MAP, ui("pin") + t(("Get directions", "રસ્તો જુઓ")), "btn")}<a class="btn line" href="{L("services")}">{t(("OPD timings", "OPD સમય"))}</a></div>', mist=True)

DESC = dict(index='Ami Hospital, Waghodia Road, Vadodara: surgery, orthopedics, medicine and dental care, with 24×7 emergency, ICU and cashless facility.', services='Doctors of Ami Hospital, Vadodara, their OPD timings, and the operations and treatment each one offers.', gallery='Photos of Ami Hospital, Waghodia Road, Vadodara.', contact='Google rating, 30 common questions, and WhatsApp, phone, address and directions for Ami Hospital, Vadodara.')
BODY = {k: globals()['p_' + k]() for k, _ in C.NAV}
BRAND = '<img src="assets/img/logo.svg" alt="" width="44" height="40">' + t(('Ami Hospital', 'અમી હોસ્પિટલ'))
END = f'<section class="end"><div class="in"><h2>{t(("Not sure whom to see?", "કયા ડૉક્ટરને બતાવવું તે ખબર નથી?"))}</h2><div><p>{t(("Tell us the problem on WhatsApp and we will guide you.", "WhatsApp પર તકલીફ લખો, અમે માર્ગદર્શન આપીશું."))}</p><div class="acts">{WA_BTN}{CALL}</div></div></div></section>'
LD = json.dumps({"@context": "https://schema.org", "@type": "Hospital", "name": "Ami Hospital", "telephone": C.TEL, "address": {"@type": "PostalAddress", "streetAddress": "Opp. Adarsh Hostel, near Ambe School, Bapod Jakat Naka, Waghodia Road", "addressLocality": "Vadodara", "addressRegion": "Gujarat", "postalCode": "390019", "addressCountry": "IN"}})

def shell(main, title, desc, page, bundle=False):
    nav = lambda: ''.join(f'<a href="{L(k)}"{" aria-current=%spage%s" % (chr(34), chr(34)) if k == page else ""}>{t(x)}</a>' for k, x in C.NAV)
    search = '<meta name="claude:search" content="Website for Ami Hospital on Waghodia Road, Vadodara, in English and Gujarati. Four pages: home with about, services by doctor with operations, everyday illnesses and facilities, gallery, and reviews with 30 searchable questions and contact through WhatsApp. White pages with navy and orange from the hospital logo.">' if bundle else ''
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
