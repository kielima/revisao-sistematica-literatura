"""D-052 (#1929): fluxograma do n8n redesenhado no Apêndice II.

Decisão da Kiê (07/12/2026, cartão): «Redesenhar e pôr no Apêndice II». O fluxo original do n8n já
não existe; a fonte é a captura de tela que ficou na v21 (word/media/image20.png, sem uso no texto).
Figura vertical, letra maior (pedido da Ana): dissertacao/figuras/apendiceII_fluxo_n8n.svg → .png.
A legenda usa SEQ Figura; como é a última figura do documento, nenhuma referência no texto muda.

Uso: python aplicar_D052_fluxo_n8n.py <pasta do docx descompactado> <png>
"""
import sys, copy, random, re, csv, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from docx_tracked_lib import *

D = sys.argv[1].rstrip('/') + '/word/'

AUTH = 'Claude'; DATE = '2026-12-07T20:00:00Z'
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



import shutil, re as _re
PNG = sys.argv[2]
R = D + '_rels/document.xml.rels'
rels = open(R, encoding='utf8').read()
rid = 'rId%d' % (max(int(x) for x in _re.findall(r'Id="rId(\d+)"', rels)) + 1)
shutil.copy(PNG, D + 'media/apendiceII_fluxo_n8n.png')
rels = rels.replace('</Relationships>', '<Relationship Id="%s" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="media/apendiceII_fluxo_n8n.png"/></Relationships>' % rid)
open(R, 'w', encoding='utf8').write(rels)
from PIL import Image
w, h = Image.open(PNG).size
CX = 5040000; CY = round(CX * h / w)
nfig = len(_re.findall(r'SEQ Figura', etree.tostring(root).decode())) + 1  # instrText e fldSimple/@w:instr
docpr = max(int(x) for x in root.xpath('//wp:docPr/@id', namespaces={'wp': 'http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing'})) + 1

def tracked_para(p):
    """marca o parágrafo inteiro como inserido: runs dentro de w:ins e a marca de parágrafo também"""
    ppr = p.find(q('pPr'))
    if ppr is None: ppr = el('pPr'); p.insert(0, ppr)
    rpr = ppr.find(q('rPr'))
    if rpr is None: rpr = el('rPr'); ppr.append(rpr)
    rpr.insert(0, el('ins', id=newid(), author=AUTH, date=DATE))
    kids = [k for k in p if k.tag != q('pPr')]
    i = ins()
    for k in kids: p.remove(k); i.append(k)
    p.append(i); return p

# modelos: a Figura 7 (fluxograma metodológico) — legenda, desenho, fonte
blip = root.xpath('//a:blip[@r:embed=$r]', namespaces={**NS, 'a': 'http://schemas.openxmlformats.org/drawingml/2006/main', 'r': 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'},
                  r=_re.search(r'Id="(rId\d+)"[^>]*fluxograma_metodologia', rels).group(1))[0]
pdraw = blip
while pdraw.tag != q('p'): pdraw = pdraw.getparent()
pcap = pdraw.getprevious(); pfon = pdraw.getnext()
assert 'SEQ Figura' in etree.tostring(pcap).decode() and ptext(pfon).startswith('Fonte')

anc = [p for p in body.iter(q('p')) if ptext(p).strip() == 'API: Gemini 2.0 flash']
assert len(anc) == 1; anc = anc[0]
base = anc.getnext()  # parágrafo vazio a seguir; o modelo do texto do apêndice
intro = copy.deepcopy(anc)
for k in [k for k in intro if k.tag != q('pPr')]: intro.remove(k)
intro.append(run('A Figura %d apresenta o fluxo de triagem configurado na plataforma n8n, redesenhado a partir da captura de tela do fluxo. '
                 'O prompt enviado ao modelo em cada execução do agente de IA é transcrito a seguir.' % nfig))
cap = copy.deepcopy(pcap)
ts = cap.findall('.//' + q('t'))
ts[-1].text = ' - Fluxo de triagem dos resumos configurado na plataforma n8n'
ts[-2].text = str(nfig)
dr = copy.deepcopy(pdraw)
A = '{http://schemas.openxmlformats.org/drawingml/2006/main}'; WP = '{http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing}'
PIC = '{http://schemas.openxmlformats.org/drawingml/2006/picture}'; REL = '{http://schemas.openxmlformats.org/officeDocument/2006/relationships}'
dr.find('.//' + WP + 'extent').set('cy', str(CY)); dr.find('.//' + A + 'ext').set('cy', str(CY))
dp = dr.find('.//' + WP + 'docPr'); dp.set('id', str(docpr)); dp.set('name', 'Fluxo n8n'); dp.set('descr', 'Fluxo vertical de seis nós do n8n usado na primeira versão da triagem')
cp = dr.find('.//' + PIC + 'cNvPr'); cp.set('id', str(docpr)); cp.set('name', 'apendiceII_fluxo_n8n.png'); cp.set('descr', 'Fluxo de triagem no n8n')
dr.find('.//' + A + 'blip').set(REL + 'embed', rid)
fon = copy.deepcopy(pfon)
fts = fon.findall('.//' + q('t')); fts[0].text = 'Fonte: Autoria própria, redesenhada a partir da captura de tela do fluxo no n8n.'
for t in fts[1:]: t.getparent().getparent().remove(t.getparent())
new = [tracked_para(x) for x in (intro, cap, dr, fon)]
at = anc
for x in new: at.addnext(x); at = x
c = add_comment('D-052 (#1929, decisão da Kiê de 07/12/2026: «Redesenhar e pôr no Apêndice II»). Fonte: a captura de tela do n8n que estava na v21 '
                '(sem uso no texto). Redesenho vertical e com letra maior, como pediu a Ana. Nós e ligações copiados da captura; a saída «false» do If '
                'aparece ligada ao laço, como na captura. Arquivo-fonte: dissertacao/figuras/apendiceII_fluxo_n8n.svg (repositório).')
anchor(intro, intro[1], intro[1], c)
for tree, name in ((doc, 'document.xml'), (cm, 'comments.xml'), (cx, 'commentsExtended.xml'), (ci, 'commentsIds.xml'), (ce, 'commentsExtensible.xml')):
    tree.write(D + name, xml_declaration=True, encoding='UTF-8', standalone=True)
print('ok: Figura', nfig, rid, 'docPr', docpr, 'comentários até', cid[0])
