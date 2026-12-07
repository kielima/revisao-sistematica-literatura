"""D-050 (#1932): Tabela dos concretos com agregado natural e reciclado (pedido da Ana), no fim de 4.3 Concreto Reciclado,
e renumeração das remissões às Tabelas 12–21 (passam a 13–22; as legendas renumeram sozinhas pelo campo SEQ).

Base: D-046 e D-047 — fecho da escrita da v21 (tópico «Fechar a escrita da v21 até 11/12», 07/12/2026).

D-046 (D-013, #1331/#1332): direção do viés de relato nas Limitações; fonte da NBR 6118 e
caso do C16/20 no parágrafo do limiar de 20 MPa.
D-047 (S-03, S-05, S-06 de TAREFAS_DISSERTACAO.md): verbos no futuro no Método; frase sem
fonte no Resumo/Abstract; ABCIC trocada por ABCP onde o texto fala do setor cimenteiro.

Alterações controladas, autor Claude, um comentário por mudança.
Uso: python aplicar_D046_D047.py <pasta do docx descompactado>
"""
import sys, copy, random, re, csv, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from docx_tracked_lib import *

D = sys.argv[1].rstrip('/') + '/word/'

AUTH = 'Claude'; DATE = '2026-12-07T19:00:00Z'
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

def insert_after(p, anchor_text, new, comment=None):
    """insere `new` logo depois de `anchor_text` (que tem de existir uma vez e acabar dentro de um run simples)"""
    runs = vis_runs(p); txt = ''.join(rtext(r) for r in runs)
    assert txt.count(anchor_text) == 1, (anchor_text, txt.count(anchor_text))
    b = txt.index(anchor_text) + len(anchor_text); pos = 0
    for r in runs:
        t = rtext(r); s, e = pos, pos + len(t); pos = e
        if s < b <= e:
            assert all(c.tag in (q('rPr'), q('t')) for c in r), 'run com elementos especiais'
            rpr = r.find(q('rPr')); k = b - s
            if k < len(t):
                r2 = run(t[k:], rpr); r.addnext(r2)
                for tt in r.findall(q('t')): r.remove(tt)
                tt = el('t'); tt.text = t[:k]; tt.set(XMLSP, 'preserve'); r.append(tt)
            iv = ins(run(new, rpr)); at_p(r, p).addnext(iv)
            if comment: anchor(p, iv, iv, add_comment(comment))
            return iv
    raise AssertionError('âncora não encontrada')


C = ('D-050 / #1932 (pedido da Ana, 11/11: «Montar uma tabela com esses concretos e os consumos típicos dos materiais em cada um deles»; trazida de volta pela Kiê a 07/12). '
     'Valores lidos nos PDFs da pasta de referências: Buttler (2003) — traço 1 : 1,4 : 2,4 em massa e a/c 0,41 (p. 100), consumo teórico de cimento (Tabela 5.10, p. 111), a/c por dosagem (Tabela 5.40, p. 137), fc28 médio (Tabela 5.44, p. 145); '
     'Marinković et al. (2023, p. 15, Tabela 4) — mistura de resistência média assumida pelos autores. Areia e graúdo de Buttler calculados por nós: traço × consumo de cimento (por isso arredondados). Kiê: conferir se quer também HPC e UHPC nesta tabela ou se ficam só os reciclados.')
kids = list(body)
anchor_p = [e for e in kids if e.tag == q('p') and ptext(e).startswith('Na perspectiva comparativa desta dissertação, o concreto reciclado')]
assert len(anchor_p) == 1; anchor_p = anchor_p[0]
ph = [e for e in kids if e.tag == q('p') and ptext(e).startswith('MONTAR UMA TABELA COM ESSES CONCRETOS')]
assert len(ph) == 1; ph = ph[0]
cap_t = [e for e in kids if e.tag == q('p') and ptext(e).startswith('Tabela 11 - Fatores de emissão adotados')][0]
tbl_t = cap_t.getnext()
while tbl_t.tag != q('tbl'): tbl_t = tbl_t.getnext()
fonte_t = tbl_t.getnext()
assert ptext(fonte_t).startswith('Fonte:')

def mark_par_ins(p):
    ppr = p.find(q('pPr'))
    if ppr is None: ppr = el('pPr'); p.insert(0, ppr)
    rpr = ppr.find(q('rPr'))
    if rpr is None: rpr = el('rPr'); ppr.append(rpr)
    rpr.append(el('ins', id=newid(), author=AUTH, date=DATE))
def track_runs(p):
    for r in [r for r in p if r.tag == q('r')]:
        i = el('ins', id=newid(), author=AUTH, date=DATE); r.addprevious(i); i.append(r)

# 1. apagar o marcador da Ana (texto e marca de parágrafo)
for r in [r for r in ph if r.tag == q('r')]:
    for t in r.findall(q('t')): t.tag = q('delText')
    d = el('del', id=newid(), author=AUTH, date=DATE); r.addprevious(d); d.append(r)
ppr = ph.find(q('pPr')); rpr = ppr.find(q('rPr')); rpr.append(el('del', id=newid(), author=AUTH, date=DATE))

# 2. parágrafo de texto
intro = el('p'); intro.append(run('A Tabela 12 reúne consumos de materiais por metro cúbico de concretos com agregado graúdo natural e reciclado. '
  'Nos traços de Buttler (2003), produzidos em laboratório com a mesma proporção em massa (1 : 1,4 : 2,4) e com agregado reciclado obtido da britagem de corpos de prova de concreto, '
  'a troca do agregado natural pelo reciclado reduziu o consumo teórico de cimento de 475 para 430 a 441 kg/m³, porque o agregado reciclado é menos denso, '
  'e exigiu relação água/cimento maior, de 0,45 a 0,48, para manter o abatimento. '
  'Mesmo assim, a resistência à compressão aos 28 dias ficou entre 95% e 111% da do concreto de referência, diferente das perdas de 30% a 40% citadas acima para a substituição integral (Wang et al., 2023). '
  'Na mistura de resistência média adotada por Marinković et al. (2023, p. 15) para comparar impactos, o mesmo volume de agregado graúdo corresponde a 1.100 kg de agregado natural ou a 925 kg de agregado reciclado, com o mesmo consumo de cimento.'))
# 3. legenda (cópia da da Tabela 11, com SEQ)
cap = copy.deepcopy(cap_t)
ts = [t for t in cap.iter(q('t'))]
assert ts[0].text == 'Tabela ' and ts[1].text == '11'
ts[1].text = '12'
ts[2].text = ' - Consumos de materiais por metro cúbico de concretos com agregado graúdo natural e reciclado'
# 4. tabela
H = ['Concreto', 'Cimento (kg/m³)', 'Areia natural (kg/m³)', 'Graúdo natural (kg/m³)', 'Graúdo reciclado (kg/m³)', 'Relação a/c', 'fc,28 (MPa)']
R = [['Referência, agregado natural (Buttler, 2003)', '475', '665', '1.140', '–', '0,41', '44,5'],
     ['CR1, reciclado de concreto com 1 dia', '441', '617', '–', '1.058', '0,45', '47,7'],
     ['CR7, reciclado de concreto com 7 dias', '430', '602', '–', '1.032', '0,48', '45,3'],
     ['CR28, reciclado de concreto com 28 dias', '438', '613', '–', '1.051', '0,45', '49,2'],
     ['CRNA28, reciclado de concreto não adensado com 28 dias', '430', '602', '–', '1.032', '0,48', '42,5'],
     ['Resistência média, agregado natural (Marinković et al., 2023)', '350', '800', '1.100', '–', 'n.i.', 'n.i.'],
     ['Resistência média, agregado reciclado (Marinković et al., 2023)', '350', '800', '–', '925', 'n.i.', 'n.i.']]
W_ = [2459] + [1100] * 6
tbl = copy.deepcopy(tbl_t)
rows = tbl.findall(q('tr'))
hdr, tpl = rows[0], rows[1]
for r in rows: tbl.remove(r)
grid = tbl.find(q('tblGrid'))
for g in list(grid): grid.remove(g)
for w in W_: grid.append(el('gridCol', w=str(w)))
def make_row(template, vals, bold):
    tr = copy.deepcopy(template)
    tc0 = tr.find(q('tc'))
    for tc in tr.findall(q('tc')): tr.remove(tc)
    trpr = tr.find(q('trPr'))
    if trpr is None: trpr = el('trPr'); tr.insert(0, trpr)
    trpr.append(el('ins', id=newid(), author=AUTH, date=DATE))
    for k, v in enumerate(vals):
        tc = copy.deepcopy(tc0); tc.find(q('tcPr')).find(q('tcW')).set(q('w'), str(W_[k]))
        p = tc.find(q('p'))
        rr = [x for x in p if x.tag == q('r')]
        rpr = copy.deepcopy(rr[0].find(q('rPr')))
        for x in rr: p.remove(x)
        for x in p.findall(q('ins')): p.remove(x)
        if k == 0: p.find(q('pPr')).find(q('jc')).set(q('val'), 'left')
        p.append(ins(run(v, rpr))); mark_par_ins(p)
        tr.append(tc)
    return tr
tbl.append(make_row(hdr, H, True))
for v in R: tbl.append(make_row(tpl, v, False))
# 5. fonte e nota
fonte = copy.deepcopy(fonte_t)
ft = list(fonte.iter(q('t'))); assert len(ft) == 1
ft[0].text = 'Fonte: Autoria própria, com base em Buttler (2003, p. 100, 111, 137 e 145) e Marinković et al. (2023, p. 15).'
nota = copy.deepcopy(fonte)
list(nota.iter(q('t')))[0].text = ('Nota: nos traços de Buttler (2003), a areia e o agregado graúdo foram calculados pelo traço em massa 1 : 1,4 : 2,4 sobre o consumo teórico de cimento; '
              'CR1, CR7 e CR28 indicam a idade, em dias, do concreto britado para produzir o agregado reciclado. '
              'A mistura de Marinković et al. (2023) leva ainda 3,5 kg/m³ de plastificante e não informa a relação água/cimento nem a resistência. n.i. = não informado.')
for fpar in (fonte, nota):
    fpp = fpar.find(q('pPr')); ind = el('ind', firstLine='0')
    sp = fpp.find(q('spacing')); (sp.addnext(ind) if sp is not None else fpp.insert(0, ind))
nota.find(q('pPr')).find(q('jc')).set(q('val'), 'both')
kn = fonte.find(q('pPr')).find(q('keepNext'))
if kn is not None: fonte.find(q('pPr')).remove(kn)
# inserir
for p in (intro, cap, fonte, nota):
    track_runs(p); mark_par_ins(p)
anchor_p.addnext(intro); intro.addnext(cap); cap.addnext(tbl); tbl.addnext(fonte); fonte.addnext(nota)
anchor(intro, list(intro)[-1], list(intro)[-1], add_comment(C))

# 6. renumerar remissões (de cima para baixo nos números maiores primeiro)
RN = ('D-050: a Tabela nova (concretos reciclados) entra antes dos Resultados; as tabelas seguintes avançam um número. '
      'As legendas e a Lista de Tabelas renumeram sozinhas (campo SEQ, atualizar ao abrir); estas remissões estão em texto simples e foram corrigidas à mão.')
ALLP = list(body.iter(q('p')))
def fp(sub):
    h = [p for p in ALLP if sub in ptext(p) and not re.match(r'^Tabela \d+ -', ptext(p))]
    assert len(h) == 1, (sub, len(h)); return h[0]
pairs = [('A Tabela 21 resume', 'Tabela 21', 'Tabela 22'),
         ('emissão do caso-base (Tabela 11). A Tabela 20 reúne', 'A Tabela 20', 'A Tabela 21'),
         ('com intervalos de confiança sobrepostos (Tabela 19)', 'Tabela 19', 'Tabela 20'),
         ('A Tabela 18 mostra as', 'Tabela 18', 'Tabela 19'),
         ('seção de Metanálise (Tabela 17)', 'Tabela 17', 'Tabela 18'),
         ('e o HPC, 67,3 a mais (Tabela 16)', 'Tabela 16', 'Tabela 17'),
         ('apresentam os mesmos resultados da Tabela 15', 'Tabela 15', 'Tabela 16'),
         ('à medida que a resistência aumentou (Tabela 15)', 'Tabela 15', 'Tabela 16'),
         ('o SIDAC multiplicados por 1, 1,5 e 2,5 (Tabela 14)', 'Tabela 14', 'Tabela 15'),
         ('A Tabela 13 reúne', 'Tabela 13', 'Tabela 14'),
         ('entre 9,87 e 11,20 (Tabela 12)', 'Tabela 12', 'Tabela 13')]
for sub, old, new in pairs:
    replace_in(fp(sub), old, new, RN)

for tree, name in ((doc, 'document.xml'), (cm, 'comments.xml'), (cx, 'commentsExtended.xml'), (ci, 'commentsIds.xml'), (ce, 'commentsExtensible.xml')):
    tree.write(D + name, xml_declaration=True, encoding='UTF-8', standalone=True)
print('ok, comentários até', cid[0])
