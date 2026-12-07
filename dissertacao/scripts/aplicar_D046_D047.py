"""D-046 e D-047 — fecho da escrita da v21 (tópico «Fechar a escrita da v21 até 11/12», 07/12/2026).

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

AUTH = 'Claude'; DATE = '2026-12-07T17:30:00Z'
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

# ================= D-046 (D-013) =================
p = find_p('Algumas limitações vêm dos próprios dados.')
insert_after(p, 'e os estudos secundários foram incluídos apenas em parte.',
  ' A exigência de dado extraível na Etapa 2 também introduz um viés de relato: os 1.643 registros excluídos por ausência de dado podem diferir sistematicamente dos incluídos. É plausível que resultados favoráveis sejam quantificados com mais frequência, o que tenderia a subestimar a pegada média do conjunto, mas a direção desse viés não foi testada. O teste de Egger não o alcança, porque mede a assimetria apenas entre os estudos que publicaram a dispersão dos resultados.',
  'D-046 / D-013 (#1331, decisão de 23/08/2026): o Método (Triagem) promete que «a direção provável do viés é discutida nas limitações do trabalho», e as Limitações não a discutiam. Texto do rascunho do agente RSL (02/11) em dissertacao/D-013_ENUNCIADOS_1331_1332.md; 1.643 = FUNIL_PRISMA.csv (F56); ligação com o Egger da F71 (RESULTADOS_CONGELADOS_2026-11-28.md, secção 11).')
p = find_p('O limiar de 20 MPa corresponde à menor classe de resistência abrangida pela ABNT NBR 6118')
insert_after(p, 'para concretos estruturais, a classe C20', ' (ABNT, 2023, p. 22)',
  'D-046 / D-013 (#1332, decisão de 24/08/2026): mesma fonte já citada no capítulo 4 (Concreto Convencional) para a classe mínima C20 com armadura passiva. O enunciado da #1332 cita o «item 8.2.1» da edição de 2014; não foi conferido o número do item na edição de 2023, por isso fica só a página.')
insert_after(p, 'segundo qualquer uma das três normas.',
  ' Em contrapartida, um concreto C16/20, estrutural pelo Eurocódigo 2, fica fora do corpus.',
  'D-046 / D-013 (#1332), ponto 2 do checklist: dizer o custo da escolha conservadora. ⚠️ O Eurocódigo 2 (EN 1992-1-1) e o ACI 318 são citados neste parágrafo sem entrada nas Referências (S-07). Pela regra de 25/11 (nenhuma citação sem PDF na pasta 01_REFERÊNCIAS), falta a Kiê pôr os PDFs na pasta ou decidir tirar as duas normas do parágrafo; a referência entra depois, em ABNT NBR 6023, com edição e ano conferidos na norma.')

# ================= D-047 (S-03, S-05, S-06) =================
S03 = 'D-047 / S-03 (TAREFAS_DISSERTACAO.md): a análise já foi feita; Método no passado, como o resto da seção e como a Ana pediu para os Resultados.'
p = find_p('Esse acesso é requisito para a extração dos dados quantitativos que alimentarão a metanálise.')
replace_in(p, 'alimentarão', 'alimentaram', S03)
p = find_p('As análises estatísticas desta pesquisa serão conduzidas no ambiente R')
replace_in(p, 'serão conduzidas', 'foram conduzidas', S03)
replace_in(p, 'Os scripts desenvolvidos para a análise estarão disponíveis como material suplementar desta dissertação no repositório',
  'Os scripts desenvolvidos para a análise estão disponíveis como material suplementar desta dissertação no repositório', S03)
p = find_p('Os resultados da metanálise serão apresentados por meio de forest plots')
replace_in(p, 'serão apresentados', 'foram apresentados', S03)

S05 = ('D-047 / S-05: «a produção de cimento Portland é a principal fonte de CO₂ do setor» não tem fonte com essas palavras (D-040). '
       'Trocado pelo dado que o texto já sustenta: cerca de 8% das emissões globais de CO₂, Scrivener et al. (2018), cap. 1 (O Concreto e as Emissões de CO₂) e Estrutura do Trabalho. Se preferir manter a frase antiga, rejeite e indique a fonte.')
p = find_p('O setor da construção civil responde por cerca de 37%')
replace_in(p, 'e a produção de cimento Portland é a principal fonte de CO₂ do setor.',
  'e a produção do cimento Portland, principal ligante do concreto, responde por cerca de 8% das emissões globais de CO₂.', S05)
p = find_p('The construction sector accounts for approximately 37%')
replace_in(p, "and Portland cement production is the sector's main source of CO₂.",
  'and the production of Portland cement, the main binder in concrete, accounts for about 8% of global CO₂ emissions.', S05)

S06 = ('D-047 / S-06: a ABCIC é a Associação Brasileira da Construção Industrializada de Concreto (Lista de Abreviações; coautora do boletim CT-101). '
       'A entidade do cimento citada nesta seção é a ABCP (Associação Brasileira de Cimento Portland), que publica o Roadmap Net Zero (ABCP, 2025) e assina o Roadmap 2019 com o SNIC. ABCIC fica só onde a fonte a nomeia (CT-101).')
hs = [x for x in ALLP if ptext(x) == 'Associação Brasileira da Indústria de Cimento (ABCIC) e Sindicato Nacional da Indústria do Cimento (SNIC)']
assert len(hs) == 1, len(hs); p = hs[0]  # título da seção (o sumário atualiza com F9)
replace_in(p, 'Associação Brasileira da Indústria de Cimento (ABCIC)', 'Associação Brasileira de Cimento Portland (ABCP)', S06)
p = find_p('Capítulo 2 (Desmaterialização da Construção Civil)')
replace_in(p, 'Associação Brasileira da Indústria de Cimento (ABCIC)', 'Associação Brasileira de Cimento Portland (ABCP)', S06)
p = find_p('A ABCIC e o SNIC representam o setor cimenteiro brasileiro')
replace_in(p, 'A ABCIC e o SNIC', 'A ABCP e o SNIC', S06)
cells = [x for x in ALLP if ptext(x) == 'ABCIC']
assert len(cells) == 1, len(cells)
replace_in(cells[0], 'ABCIC', 'ABCP e SNIC', S06 + ' Na Tabela de síntese, a meta de −33% é do Roadmap 2019 (SNIC, 2019).')

for tree, name in ((doc, 'document.xml'), (cm, 'comments.xml'), (cx, 'commentsExtended.xml'), (ci, 'commentsIds.xml'), (ce, 'commentsExtensible.xml')):
    tree.write(D + name, xml_declaration=True, encoding='UTF-8', standalone=True)
print('ok, comentários até', cid[0])
