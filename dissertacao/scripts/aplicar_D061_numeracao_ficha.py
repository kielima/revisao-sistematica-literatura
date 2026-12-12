"""D-061 (#1944): numeração das tabelas e ficha catalográfica.
(1) Os resultados em cache dos campos SEQ Tabela das legendas 13 a 22 estavam um número atrás (duas «Tabela 12»);
    os campos e as chamadas no texto já estavam certos. Atualiza-se só o número em cache, como o Word faria com F9.
(2) Ficha catalográfica (caixa de texto, nas duas versões Choice/Fallback): título, ano, folhas, orientadora,
    entradas secundárias. Folhas = estimativa do PDF do LibreOffice; a Kiê confere no Word.
(3) Folha de rosto: «Orientadora: Prof. Dr.» -> «Orientadora: Profa. Dra.».
Edições (2) e (3) em alterações controladas e aceites logo a seguir (regra da Kiê de 07/12/2026), mantendo os comentários.
Uso: python aplicar_D061_numeracao_ficha.py <pasta do docx descompactado> <folhas>
"""
import sys, copy, random, re, csv, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from docx_tracked_lib import *

D = sys.argv[1].rstrip('/') + '/word/'

AUTH = 'Claude'; DATE = '2026-12-12T22:45:00Z'
TAG = ''
doc = load(D + 'document.xml'); root = doc.getroot(); body = root.find(q('body'))
cm = load(D + 'comments.xml'); cx = load(D + 'commentsExtended.xml'); ci = load(D + 'commentsIds.xml'); ce = load(D + 'commentsExtensible.xml')
W14 = 'http://schemas.microsoft.com/office/word/2010/wordml'
W15 = 'http://schemas.microsoft.com/office/word/2012/wordml'
W16CID = 'http://schemas.microsoft.com/office/word/2016/wordml/cid'
W16CEX = 'http://schemas.microsoft.com/office/word/2018/wordml/cex'
XMLSP = '{http://www.w3.org/XML/1998/namespace}space'
nid = [max([int(x) for x in root.xpath('//w:ins/@w:id|//w:del/@w:id', namespaces=NS)] + [30000]) + 1000]
def newid():
    nid[0] += 1; return str(nid[0])
used = set(re.findall(r'paraId="([0-9A-F]{8})"', open(D + 'document.xml').read() + open(D + 'comments.xml').read()))
def pid():
    while True:
        v = '%08X' % random.randint(0x10000000, 0x7FFFFFFF)
        if v not in used: used.add(v); return v
cid = [max(int(x) for x in cm.getroot().xpath('//w:comment/@w:id', namespaces=NS))]
def el(tag, **a):
    e = etree.Element(q(tag))
    for k, v in a.items(): e.set(q(k), v)
    return e
def run(text, rpr=None):
    r = el('r')
    if rpr is not None: r.append(copy.deepcopy(rpr))
    t = el('t'); t.text = text; t.set(XMLSP, 'preserve'); r.append(t); return r
def ins(*runs):
    i = el('ins', id=newid(), author=AUTH, date=DATE)
    for r in runs: i.append(r)
    return i
def add_comment(text):
    cid[0] += 1; c = str(cid[0]); p_id = pid(); dur = '%08X' % random.randint(0x10000000, 0x7FFFFFFF)
    com = el('comment', id=c, author=AUTH, date=DATE, initials='C')
    p = el('p'); p.set('{%s}paraId' % W14, p_id); p.set('{%s}textId' % W14, '77777777')
    r1 = el('r'); rp = el('rPr'); rp.append(el('rStyle', val='CommentReference')); r1.append(rp); r1.append(el('annotationRef')); p.append(r1)
    p.append(run(TAG + text)); com.append(p); cm.getroot().append(com)
    e = etree.SubElement(cx.getroot(), '{%s}commentEx' % W15); e.set('{%s}paraId' % W15, p_id); e.set('{%s}done' % W15, '0')
    e = etree.SubElement(ci.getroot(), '{%s}commentId' % W16CID); e.set('{%s}paraId' % W16CID, p_id); e.set('{%s}durableId' % W16CID, dur)
    e = etree.SubElement(ce.getroot(), '{%s}commentExtensible' % W16CEX); e.set('{%s}durableId' % W16CEX, dur); e.set('{%s}dateUtc' % W16CEX, DATE)
    return c
def at_p(e, p):
    while e.getparent() is not p: e = e.getparent()
    return e
def anchor(p, first, last, c):
    first = at_p(first, p); last = at_p(last, p)
    first.addprevious(el('commentRangeStart', id=c))
    e = el('commentRangeEnd', id=c); last.addnext(e)
    r = el('r'); rp = el('rPr'); rp.append(el('rStyle', val='CommentReference')); r.append(rp); r.append(el('commentReference', id=c)); e.addnext(r)
ALLP = list(body.iter(q('p')))
def find_p(sub):
    hits = [p for p in ALLP if sub in ptext(p)]
    assert len(hits) == 1, (sub, len(hits)); return hits[0]
def replace_in(p, old, new, comment=None):
    """troca `old` (pode atravessar runs) por `new` em alteração controlada; devolve (primeiro del, ins)"""
    runs = vis_runs(p); txt = ''.join(rtext(r) for r in runs)
    assert txt.count(old) == 1, (old, txt.count(old), txt[:80])
    a = txt.index(old); b = a + len(old); pos = 0; dels = []
    for r in runs:
        t = rtext(r); s, e = pos, pos + len(t); pos = e
        if e <= a or s >= b: continue
        assert all(c.tag in (q('rPr'), q('t')) for c in r), 'run com elementos especiais'
        rpr = r.find(q('rPr')); i0 = max(a, s) - s; i1 = min(b, e) - s
        for piece, kind in ((t[:i0], 'k'), (t[i0:i1], 'd'), (t[i1:], 'k')):
            if not piece: continue
            nr = run(piece, rpr); r.addprevious(nr)
            if kind == 'd':
                for tt in nr.findall(q('t')): tt.tag = q('delText')
                d = el('del', id=newid(), author=AUTH, date=DATE); nr.addprevious(d); d.append(nr); dels.append((d, rpr))
        r.getparent().remove(r)
    last_d, rpr0 = dels[-1][0], dels[0][1]
    iv = ins(run(new, rpr0))
    if last_d.getparent() is p: last_d.addnext(iv)
    else: at_p(last_d, p).addnext(iv)
    if comment: anchor(p, dels[0][0], iv, add_comment(comment))
    return dels[0][0], iv

def fnum(x, d): return f"{abs(x):,.{d}f}".replace(',', 'X').replace('.', ',').replace('X', '.')
def sg(x, d): return ('−' if x < 0 else '+') + fnum(x, d)




FOLHAS = sys.argv[2]
def find_all(sub):
    hits = [p for p in ALLP if sub in ptext(p)]
    assert hits, sub; return hits
# (1) cache dos SEQ Tabela
seq = 0; fixed = []
for p in ALLP:
    sty = p.find('w:pPr/w:pStyle', NS)
    if sty is None or sty.get(q('val')) != 'Caption': continue
    instr = ''.join((x.text or '') for x in p.iter(q('instrText')))
    fs = ' '.join(f.get(q('instr')) for f in p.iter(q('fldSimple')))
    if 'SEQ Tabela' not in instr + fs: continue
    seq += 1
    if 'SEQ Tabela' in fs:
        res = [t for f in p.iter(q('fldSimple')) if 'SEQ Tabela' in f.get(q('instr')) for t in f.iter(q('t'))]
    else:
        res = []; state = 0
        for r in p.iter(q('r')):
            fc = r.find(q('fldChar'))
            if fc is not None:
                ft = fc.get(q('fldCharType'))
                if ft == 'begin': state = 1
                elif ft == 'separate' and state == 1: state = 2
                elif ft == 'end': state = 0
                continue
            if state == 2: res += r.findall(q('t'))
    cur = ''.join(t.text or '' for t in res)
    if cur != str(seq):
        res[0].text = str(seq)
        for t in res[1:]: t.text = ''
        fixed.append((cur, seq))
print('cache SEQ Tabela corrigido:', fixed)

# (2) ficha catalográfica
CF = 'D-061 (#1944): ficha catalográfica corrigida pelos dados da folha de rosto (título, 2026, orientadora). O número de folhas é estimativa; conferir no Word e, se a biblioteca exigir, regerar no gerador do SBI com estes dados.'
TIT = 'Descarbonização da infraestrutura urbana : avaliação da eco-eficiência do UHPC via meta-análise e ACV paramétrica / Kiê Tiburcio de Lima. - Campinas: PUC-Campinas, 2026.'
reps = [
  ('Lima, Kiê T.', 'Lima, Kiê T.', 'Lima, Kiê Tiburcio de'),
  ('A definir : A definir / Kiê T. Lima.', 'A definir : A definir / Kiê T. Lima. - Campinas: PUC- Campinas, 2025.', TIT),
  ('v.il.', '50 v.il.', FOLHAS + ' f. : il.'),
  ('Coorientador: Prof. Dr. Ana', 'Orientador: . Coorientador: Prof. Dr. Ana Elisabete Paganelli Guimarães de Ávila Jacintho', 'Orientadora: Ana Elisabete Paganelli Guimarães de Ávila Jacintho.'),
  ('Dissertação (Mestrado em Sistemas de infraestrutura', 'infraestrutura Urbana) - Programa', 'Infraestrutura Urbana) - Programa'),
  ('Dissertação (Mestrado em Sistemas de', 'Campinas, Campinas, 2025.', 'Campinas, Campinas, 2026.'),
  ('1. Concreto. 2. Revisão', '2. Revisão Sistemática de Literatura. 3. Metanálise. I. , . II. Jacintho, Prof. Dr. Ana Elisabete Paganelli Guimarães de Ávila III. Pontifícia Universidade Católica de Campinas. Escola Politécnica. Programa de Pós-graduação em Sistemas de Infraestrutura Urbana. IV. Título.',
     '2. Revisão sistemática de literatura. 3. Metanálise. I. Jacintho, Ana Elisabete Paganelli Guimarães de Ávila. II. Pontifícia Universidade Católica de Campinas. Escola Politécnica. Programa de Pós-graduação em Sistemas de Infraestrutura Urbana. III. Título.'),
]
first = True
for key, old, new in reps:
    hits = [p for p in find_all(key) if old in ptext(p)]
    assert len(hits) == 2, (key, len(hits))
    for p in hits:
        replace_in(p, old, new, CF if first else None)
        first = False
# (3) folha de rosto
p = [x for x in ALLP if ptext(x).startswith('Orientadora: Prof. Dr. Ana')]
assert len(p) == 1
replace_in(p[0], 'Prof. Dr. Ana', 'Profa. Dra. Ana', 'D-061: tratamento da orientadora no feminino, como nos Agradecimentos.')

# aceitar só as revisões desta edição (autor Claude, DATE)
def unwrap(e):
    par = e.getparent(); i = par.index(e)
    for c in list(e): par.insert(i, c); i += 1
    par.remove(e)
n = 0
for e in list(root.iter(q('del'))):
    if e.get(q('date')) == DATE and e.get(q('author')) == AUTH: e.getparent().remove(e); n += 1
for e in list(root.iter(q('ins'))):
    if e.get(q('date')) == DATE and e.get(q('author')) == AUTH: unwrap(e); n += 1
print('revisões aceites:', n)
for tree, name in ((doc, 'document.xml'), (cm, 'comments.xml'), (cx, 'commentsExtended.xml'), (ci, 'commentsIds.xml'), (ce, 'commentsExtensible.xml')):
    tree.write(D + name, xml_declaration=True, encoding='UTF-8', standalone=True)
print('ok, comentários até', cid[0])

# (4) caixa da ficha mais alta (Choice/DrawingML), para caber o texto corrigido: moldura 3,61 -> 4,40 M EMU,
#     caixa principal 2,36 -> 3,20 M EMU, caixa das palavras-chave desce para y = 3,38 M EMU.
s = open(D + 'document.xml', encoding='utf8').read()
i = s.find('Sistema de Bibliotecas'); j = s.find('mc:Fallback', i); seg = s[i:j]; H = 4400000
for a, b in [('<wp:extent cx="5391150" cy="3609975"/>', '<wp:extent cx="5391150" cy="%d"/>' % H),
    ('<a:ext cx="5391000" cy="3610080"/><a:chOff x="0" y="0"/><a:chExt cx="5391000" cy="3610080"/>', '<a:ext cx="5391000" cy="%d"/><a:chOff x="0" y="0"/><a:chExt cx="5391000" cy="%d"/>' % (H, H)),
    ('<a:off x="0" y="0"/><a:ext cx="5391000" cy="3610080"/></a:xfrm><a:custGeom>', '<a:off x="0" y="0"/><a:ext cx="5391000" cy="%d"/></a:xfrm><a:custGeom>' % H),
    ('<a:off x="1008360" y="47520"/><a:ext cx="3917880" cy="2361600"/>', '<a:off x="1008360" y="47520"/><a:ext cx="3917880" cy="3200000"/>'),
    ('<a:off x="1008360" y="2601000"/><a:ext cx="4341600" cy="956160"/>', '<a:off x="1008360" y="3380000"/><a:ext cx="4341600" cy="956160"/>')]:
    assert seg.count(a) == 1, a; seg = seg.replace(a, b)
open(D + 'document.xml', 'w', encoding='utf8').write(s[:i] + seg + s[j:])
print('caixa da ficha ampliada')
