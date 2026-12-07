"""D-051: referências cruzadas a seções que ficaram com a numeração antiga + resto da S-06 (ABCIC).

Tópico «Fechar a escrita da v21» (07/12/2026). Numeração conferida nos títulos renderizados da v21
(LibreOffice → PDF): 1.2 Caracterização do UHPC; 3.1.4 Triagem; 3.1.5 Extração; 3.1.8 Metanálise;
3.2.2 ACV aplicada (abordagem atribucional); 3.2.8 AICV (EF 3.1). O sumário da v21 ainda mostra a
estrutura antiga (3.2.4 «Abordagem de Modelagem»…) até o Word atualizar os campos.

Alterações controladas, autor Claude, um comentário por mudança.
Uso: python aplicar_D051_referencias_secoes.py <pasta do docx descompactado>
"""
import sys, copy, random, re, csv, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from docx_tracked_lib import *

D = sys.argv[1].rstrip('/') + '/word/'

AUTH = 'Claude'; DATE = '2026-12-07T19:30:00Z'
TAG = ''
doc = load(D + 'document.xml'); root = doc.getroot(); body = root.find(q('body'))
for _e in list(body.iter(q('lastRenderedPageBreak'))): _e.getparent().remove(_e)  # marca de paginação, o Word recria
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



def C(t): return 'D-051 (referência cruzada): ' + t
p = find_p('é apresentada em detalhe no Capítulo 4.')
replace_in(p, 'é apresentada em detalhe no Capítulo 4.', 'é apresentada em detalhe na seção 1.2.',
           C('a caracterização do UHPC (composição, processos produtivos, degradação, viabilidade) está na seção 1.2; o Capítulo 4 trata dos outros concretos estruturais.'))
p = find_p('sustenta a opção metodológica adotada no capítulo 4.')
replace_in(p, 'adotada no capítulo 4.', 'adotada no Capítulo 3.', C('a metodologia é o Capítulo 3; o Capítulo 4 trata dos outros concretos estruturais.'))
p = find_p('Essa restrição justifica o uso das ferramentas descritas nas seções 4.1.4 e 4.1.5.')
replace_in(p, 'seções 4.1.4 e 4.1.5', 'seções 3.1.4 e 3.1.5', C('triagem (3.1.4) e extração com o Claude (3.1.5); a numeração 4.1.x era de uma versão anterior do sumário.'))
p = find_p('o modelo multinível descrito na seção 3.2.3')
replace_in(p, 'seção 3.2.3', 'seção 3.1.8', C('o modelo multinível está na seção 3.1.8 (Metanálise); a 3.2.3 é a Unidade Funcional da ACV.'))
p = find_p('Environmental Footprint EF 3.1 (seção 3.2.6)')
replace_in(p, 'Essa escolha também fundamenta, na seção anterior, a adoção', 'Essa escolha também fundamenta a adoção',
           C('o método de caracterização é apresentado depois, na seção 3.2.8 (AICV), e não na seção anterior.'))
replace_in(p, 'EF 3.1 (seção 3.2.6)', 'EF 3.1 (seção 3.2.8)', C('a AICV (EF 3.1) é a seção 3.2.8; a 3.2.6 é esta mesma seção (EN 15804).'))
p = find_p('abordagem atribucional adotada nesta pesquisa (seção 3.2.4)')
replace_in(p, '(seção 3.2.4)', '(seção 3.2.2)', C('a abordagem atribucional é definida na seção 3.2.2 (ACV aplicada a este trabalho); a 3.2.4 é a Fronteira do Sistema.'))
p = find_p('Associação Brasileira da Indústria de Cimento, ABCIC;')
replace_in(p, 'Associação Brasileira da Indústria de Cimento, ABCIC', 'Associação Brasileira de Cimento Portland, ABCP',
           'D-051 / S-06 (resto): a entidade do setor cimenteiro é a ABCP; a ABCIC é a Associação Brasileira da Construção Industrializada de Concreto. Mesma troca do título da seção 2.5 (D-047). Ficam com ABCIC as menções ao boletim CT-101, que ela coassina.')
for tree, name in ((doc, 'document.xml'), (cm, 'comments.xml'), (cx, 'commentsExtended.xml'), (ci, 'commentsIds.xml'), (ce, 'commentsExtensible.xml')):
    tree.write(D + name, xml_declaration=True, encoding='UTF-8', standalone=True)
print('ok, comentários até', cid[0])
