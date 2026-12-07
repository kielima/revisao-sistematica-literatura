"""D-045 — «reciclado» com a definição ampla (F77-b, Kiê 07/12/2026:
«Adota a nova. Escória de alto forno e cinza entra como reciclado.»)

Atualiza a v21 em alterações controladas (autor Claude, um comentário por mudança):
método do moderador, 5.1.3 (texto e Tabelas 16–18), mesma resistência, região e
viés ajustados, Discussão, Conclusão, Resumo e Abstract.

Uso: python aplicar_D045_reciclado.py <pasta do docx descompactado> <pasta metanalise/resultados>
"""
import sys, copy, random, re, csv, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from docx_tracked_lib import *

D = sys.argv[1].rstrip('/') + '/word/'
RES = sys.argv[2].rstrip('/') + '/'
AUTH = 'Claude'; DATE = '2026-12-07T15:00:00Z'
TAG = 'F77-b (Kiê, 07/12/2026: «Adota a nova. Escória de alto forno e cinza entra como reciclado.»). '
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
def pv(p): return '< 0,001' if p < 0.001 else fnum(p, 3)

# ---------- dados F77-b ----------
coef = {(r['desfecho'], r['termo']): r for r in csv.DictReader(open(RES + 'f77b_coeficientes.csv')) if r['cenario'] == 'todos'}
def c16(des, termo):
    r = coef[(des, termo)]; d = 2 if des == 'ci' else 1
    e, l, h, p = (float(r[k]) for k in ('est', 'ic95_inf', 'ic95_sup', 'p'))
    if termo == 'intrcpt': return f"{fnum(e, d)} [{fnum(l, d)}–{fnum(h, d)}]"
    return f"{sg(e, d)} [{sg(l, d)} a {sg(h, d)}] ({pv(p)})"
imp = {(r['desfecho'], r['campo']): r for r in csv.DictReader(open(RES + 'f77b_importancia_relativa.csv')) if r['cenario'] == 'todos'}
def pct(x): x = max(0.0, float(x) * 100); return fnum(x, 1) + '%'
def daic(x): x = float(x); return ('−' if x < -0.05 else '') + fnum(x, 1)
comb = [r for r in csv.DictReader(open(RES + 'f77b_combinacoes.csv')) if r['cenario'] == 'todos' and r['est'] != 'NA']

# ---------- 1. Método ----------
p = find_p('O segundo moderador indica se a mistura contém material reciclado como agregado ou como fibra.')
replace_in(p, 'O segundo moderador indica se a mistura contém material reciclado como agregado ou como fibra.',
  'O segundo moderador indica se a mistura contém algum resíduo, seja como agregado ou fibra reciclados, seja como adição ou precursor álcali-ativado, como a cinza volante, a escória de alto-forno e a sílica ativa. Os dois moderadores se sobrepõem em parte, porque uma mistura em que o estudo substitui parte do cimento por cinza ou escória é, ao mesmo tempo, Portland com adições e reciclado.',
  'Definição nova do moderador «reciclado»: qualquer resíduo no traço (material_residuo = sim da revarredura de 04/10, qualquer papel), 730 de 1.498 pares. Antes contava só agregado ou fibra. Registo: metanalise/DECISOES_METANALISE.md F77-b; dissertacao/EDICOES_DISSERTACAO.md D-045.')

# ---------- 2. 5.1.3 texto ----------
uh = coef[('co2_kg_m3', 'familia_resUHPC')]; hp = coef[('co2_kg_m3', 'familia_resHPC')]
p = find_p('Por metro cúbico, a relação se inverte. Considerando o mesmo tipo de ligante')
replace_in(p, '492,5 kg CO₂eq/m³ a mais que o concreto convencional, e o HPC, 68,7',
  f"{fnum(float(uh['est']), 1)} kg CO₂eq/m³ a mais que o concreto convencional, e o HPC, {fnum(float(hp['est']), 1)}",
  'Coeficientes de família no CO₂ por m³ refeitos com o reciclado amplo (metanalise/resultados/f77b_coeficientes.csv).')
p = find_p('Além da família, cada par foi classificado por dois outros moderadores.')
replace_in(p, 'O segundo é a presença de material reciclado.',
  'O segundo é a presença de material reciclado, que inclui qualquer resíduo no traço: agregado ou fibra reciclados e também cinza volante, escória, sílica ativa e outros resíduos usados como adição ou precursor álcali-ativado.',
  'Definição nova do reciclado (ver Metodologia).')
g = lambda t: float(coef[('ci', t)]['est'])
replace_in(p, 'reduziu o ci em 6,11 e o Portland com adições em 1,84, em relação ao cimento Portland, ambos com p < 0,001. O ligante alternativo (p = 0,791) e o material reciclado (p = 0,879) não tiveram efeito significativo.',
  f"reduziu o ci em {fnum(-g('ligantealcali_ativado'), 2)} e o Portland com adições em {fnum(-g('liganteportland_adicoes'), 2)}, em relação ao cimento Portland, ambos com p < 0,001. O ligante alternativo (p = {pv(float(coef[('ci','ligantealternativo')]['p']))}) e o material reciclado (p = {pv(float(coef[('ci','recicladosim')]['p']))}) não tiveram efeito significativo no ci. Nas emissões por metro cúbico, porém, o material reciclado teve redução de {fnum(-float(coef[('co2_kg_m3','recicladosim')]['est']), 1)} kg CO₂eq/m³ (p = {pv(float(coef[('co2_kg_m3','recicladosim')]['p']))}).",
  'Modelo conjunto família + ligante + reciclado refeito (f77b_coeficientes.csv). Com o reciclado amplo, o efeito do Portland com adições diminui porque parte dele passa para o reciclado.')

# ---------- 3. Tabela 16 ----------
cap16 = find_p('Tabela 16 - Efeito de cada moderador no modelo conjunto')
tbl = cap16.getnext()
while tbl.tag != q('tbl'): tbl = tbl.getnext()
cells16 = {'Referência': ('intrcpt',), 'HPC': ('familia_resHPC',), 'UHPC': ('familia_resUHPC',),
           'Portland com adições': ('liganteportland_adicoes',), 'Álcali-ativado': ('ligantealcali_ativado',),
           'Ligante alternativo': ('ligantealternativo',), 'Reciclado': ('recicladosim',)}
n = 0
for tr in tbl.findall(q('tr')):
    tcs = tr.findall(q('tc')); lab = ptext(tcs[0].find(q('p')))
    if lab not in cells16: continue
    termo = cells16[lab][0]
    for tc, des in ((tcs[1], 'ci'), (tcs[2], 'co2_kg_m3')):
        pp = tc.find(q('p')); old = ptext(pp); new = c16(des, termo)
        if old != new: replace_in(pp, old, new); n += 1
assert n >= 12, n
anchor(cap16, vis_runs(cap16)[0], vis_runs(cap16)[-1], add_comment(f'Tabela 16 refeita com o reciclado amplo ({n} células): metanalise/resultados/f77b_coeficientes.csv, script metanalise/composicao_F77b.R. Valores antigos (definição agregado/fibra) em f67_coeficientes.csv.'))

# ---------- 4. Importância relativa ----------
p = find_p('Para saber qual moderador pesa mais, foram usadas as duas medidas')
I = lambda des, c, k: imp[(des, c)][k]
assert daic(I('co2_kg_m3','ligante','dAIC_ao_retirar')) == daic(I('co2_kg_m3','reciclado','dAIC_ao_retirar'))
replace_in(p, 'Sua retirada aumentou o AIC em 77,2, contra 32,9 da família, e a parcela que só ele explica foi de 16,1%, contra 4,1% da família. O material reciclado não acrescentou informação (ΔAIC de −2,0). No CO₂ por metro cúbico, as medidas discordaram: o ΔAIC colocou o ligante à frente (41,8 contra 20,4), e o R² marginal colocou a família (9,9% contra 4,2%). Juntos, os três moderadores explicaram 19,9% da variação do ci e 16,0% da variação do CO₂ por metro cúbico.',
  f"Sua retirada aumentou o AIC em {daic(I('ci','ligante','dAIC_ao_retirar'))}, contra {daic(I('ci','familia_res','dAIC_ao_retirar'))} da família, e a parcela que só ele explica foi de {pct(I('ci','ligante','R2m_exclusivo'))}, contra {pct(I('ci','familia_res','R2m_exclusivo'))} da família. O material reciclado não acrescentou informação ao ci (ΔAIC de {daic(I('ci','reciclado','dAIC_ao_retirar'))}). No CO₂ por metro cúbico, a família foi a mais importante pelas duas medidas (ΔAIC de {daic(I('co2_kg_m3','familia_res','dAIC_ao_retirar'))} e parcela exclusiva de {pct(I('co2_kg_m3','familia_res','R2m_exclusivo'))}), e o ligante e o material reciclado ficaram empatados no ΔAIC ({daic(I('co2_kg_m3','ligante','dAIC_ao_retirar'))}), com parcelas exclusivas de {pct(I('co2_kg_m3','ligante','R2m_exclusivo'))} e {pct(I('co2_kg_m3','reciclado','R2m_exclusivo'))}. Juntos, os três moderadores explicaram {pct(I('ci','ligante','R2m_completo'))} da variação do ci e {pct(I('co2_kg_m3','ligante','R2m_completo'))} da variação do CO₂ por metro cúbico.",
  'Importância relativa refeita (f77b_importancia_relativa.csv). No CO₂ por m³ a família passa à frente pelas duas medidas; o reciclado amplo passa a contar no CO₂ por m³.')
sa = {r['campo']: r for r in csv.DictReader(open(RES + 'f77b_importancia_relativa.csv')) if r['cenario'] == 'sem_armadura' and r['desfecho'] == 'ci'}
replace_in(p, '(ΔAIC de 65,3 para o ligante e 32,9 para a família)',
  f"(ΔAIC de {daic(sa['ligante']['dAIC_ao_retirar'])} para o ligante e {daic(sa['familia_res']['dAIC_ao_retirar'])} para a família)",
  'Cenário sem concreto armado refeito (f77b_importancia_relativa.csv, cenário sem_armadura).')

# ---------- 5. Tabela 17 ----------
cap17 = find_p('Tabela 17 - Importância relativa dos moderadores')
tbl = cap17.getnext()
while tbl.tag != q('tbl'): tbl = tbl.getnext()
mapd = {'ci': 'ci', 'CO₂ por m³': 'co2_kg_m3'}; mapc = {'Família': 'familia_res', 'Ligante': 'ligante', 'Reciclado': 'reciclado'}
n = 0
for tr in tbl.findall(q('tr')):
    tcs = tr.findall(q('tc')); a, b = ptext(tcs[0].find(q('p'))), ptext(tcs[1].find(q('p')))
    if a not in mapd: continue
    r = imp[(mapd[a], mapc[b])]
    for tc, new in ((tcs[2], daic(r['dAIC_ao_retirar'])), (tcs[3], f"{pct(r['R2m_so_este_campo'])} / {pct(r['R2m_exclusivo'])}")):
        pp = tc.find(q('p')); old = ptext(pp)
        if old != new: replace_in(pp, old, new); n += 1
first_run = vis_runs(cap17)[0]
anchor(cap17, first_run, vis_runs(cap17)[-1], add_comment(f'Tabela 17 refeita com o reciclado amplo ({n} células): metanalise/resultados/f77b_importancia_relativa.csv.'))

# ---------- 6. Combinações ----------
nome = {'Convencional': 'Convencional', 'HPC': 'HPC', 'UHPC': 'UHPC'}
lig = {'portland': 'Portland', 'portland_adicoes': 'Portland com adições', 'alcali_ativado': 'álcali-ativado', 'alternativo': 'alternativo'}
rec = {'sim': 'sim', 'nao': 'não'}
cci = sorted([r for r in comb if r['desfecho'] == 'ci'], key=lambda r: float(r['est']))
cco = {r['combinacao']: r for r in comb if r['desfecho'] == 'co2_kg_m3'}
def ck(r): fa, li, re_ = [x.strip() for x in r['combinacao'].split('|')]; return fa, li, re_
by = {ck(r): float(r['est']) for r in cci}
p = find_p('A Tabela 18 mostra as combinações de família, ligante e reciclado')
replace_in(p, 'Os menores ci foram os do HPC álcali-ativado (5,23) e do concreto convencional álcali-ativado (5,44), seguidos do UHPC com Portland e adições (7,09). O maior foi o do concreto convencional com ligante alternativo (12,63), e o do concreto convencional só com cimento Portland foi de 12,29. Não houve dados suficientes para avaliar o UHPC álcali-ativado, que reúne apenas 3 pares de 2 estudos.',
  f"Os menores ci foram os do HPC álcali-ativado com reciclado ({fnum(by[('HPC','alcali_ativado','sim')],2)}) e do concreto convencional álcali-ativado com reciclado ({fnum(by[('Convencional','alcali_ativado','sim')],2)}), seguidos do UHPC com Portland e adições sem reciclado ({fnum(by[('UHPC','portland_adicoes','nao')],2)}). O maior foi o do concreto convencional só com cimento Portland e sem reciclado ({fnum(by[('Convencional','portland','nao')],2)}), pouco acima do mesmo concreto com reciclado ({fnum(by[('Convencional','portland','sim')],2)}). Não houve dados suficientes para avaliar o UHPC álcali-ativado, que reúne apenas 3 pares de 2 estudos, nem o ligante alternativo, que não chegou a 10 pares de 3 estudos em nenhuma combinação.",
  'Combinações refeitas (f77b_combinacoes.csv): 13 combinações com pelo menos 10 pares de 3 estudos (eram 10).')
cap18 = find_p('Tabela 18 - Combinações com pelo menos 10 pares de 3 estudos')
tbl = cap18.getnext()
while tbl.tag != q('tbl'): tbl = tbl.getnext()
rows = tbl.findall(q('tr')); data = rows[1:]
tpl = copy.deepcopy(data[0])
for tr in data:  # apagar linhas antigas
    trpr = tr.find(q('trPr'))
    if trpr is None: trpr = el('trPr'); tr.insert(0, trpr)
    trpr.append(el('del', id=newid(), author=AUTH, date=DATE))
    for pp in tr.iter(q('p')):
        for r in list(vis_runs(pp)):
            for tt in r.findall(q('t')): tt.tag = q('delText')
            d = el('del', id=newid(), author=AUTH, date=DATE); r.addprevious(d); d.append(r)
last = data[-1]
for r in cci:
    fa, li, re_ = ck(r); co = cco[r['combinacao']]
    vals = [f"{nome[fa]} · {lig[li]} · {rec[re_]}", f"{r['k']} / {r['estudos']}",
            f"{fnum(float(r['est']),2)} [{fnum(float(r['ic95_inf']),2)}–{fnum(float(r['ic95_sup']),2)}]",
            f"{fnum(float(co['est']),1)} [{fnum(float(co['ic95_inf']),1)}–{fnum(float(co['ic95_sup']),1)}]"]
    tr = copy.deepcopy(tpl); trpr = tr.find(q('trPr'))
    if trpr is None: trpr = el('trPr'); tr.insert(0, trpr)
    trpr.append(el('ins', id=newid(), author=AUTH, date=DATE))
    for tc, v in zip(tr.findall(q('tc')), vals):
        pp = tc.find(q('p')); rs = pp.findall(q('r')); rpr = rs[0].find(q('rPr'))
        for x in rs: pp.remove(x)
        ppr = pp.find(q('pPr')); prp = ppr.find(q('rPr'))
        if prp is None: prp = el('rPr'); ppr.append(prp)
        prp.append(el('ins', id=newid(), author=AUTH, date=DATE))
        pp.append(ins(run(v, rpr)))
        if pp.get('{%s}paraId' % W14): pp.set('{%s}paraId' % W14, pid())
    last.addnext(tr); last = tr
anchor(cap18, vis_runs(cap18)[0], vis_runs(cap18)[-1], add_comment(f'Tabela 18 refeita com o reciclado amplo: linhas antigas apagadas e {len(cci)} linhas novas (f77b_combinacoes.csv, ordem crescente de ci).'))

# ---------- 7. Mesma resistência ----------
mr = {(r['modelo'], r['termo']): r for r in csv.DictReader(open(RES + 'f77b_mesma_resistencia.csv'))}
M = lambda t, k: float(mr[('potencia_principal', t)][k])
def pc(t): return fnum(-M(t, 'pct'), 1)
p = find_p('Para separar os dois efeitos, comparou-se o ci de concretos com a mesma resistência.')
replace_in(p, '53,3% menor que o cimento Portland (IC 95% de −59,5% a −46,2%), e o Portland com adições teve ci 16,3% menor (de −21,2% a −11,0%), ambos com p < 0,001. O material reciclado (−5,1%; p = 0,231) e o ligante alternativo (+18,9%; p = 0,384) não diferiram significativamente do cimento Portland.',
  f"{pc('ligantealcali_ativado')}% menor que o cimento Portland (IC 95% de −{fnum(-M('ligantealcali_ativado','pct_inf'),1)}% a −{fnum(-M('ligantealcali_ativado','pct_sup'),1)}%), e o Portland com adições teve ci {pc('liganteportland_adicoes')}% menor (de −{fnum(-M('liganteportland_adicoes','pct_inf'),1)}% a −{fnum(-M('liganteportland_adicoes','pct_sup'),1)}%), ambos com p < 0,001. O material reciclado reduziu o ci em {pc('recicladosim')}% (de −{fnum(-M('recicladosim','pct_inf'),1)}% a −{fnum(-M('recicladosim','pct_sup'),1)}%; p = {pv(M('recicladosim','p'))}), efeito que se manteve com a curva logarítmica (p = {pv(float(mr[('curva_log_sensibilidade','recicladosim')]['p']))}), mas não com a reta (p = {pv(float(mr[('reta_sensibilidade','recicladosim')]['p']))}). O ligante alternativo (+{fnum(M('ligantealternativo','pct'),1)}%; p = {pv(M('ligantealternativo','p'))}) não diferiu significativamente do cimento Portland.",
  'Modelo «mesma resistência» refeito (f77b_mesma_resistencia.csv). Com o reciclado amplo, o reciclado passa a ser significativo no modelo de potência (principal) e na curva logarítmica, mas não na reta; álcali −53,3% → −50,3% e adições −16,3% → −12,0%.')

# ---------- 8. Região e viés (ajustados) ----------
rg = {(r['desfecho'], r['termo']): r for r in csv.DictReader(open(RES + 'f77b_regiao_continente.csv'))}
vi = {r['termo']: r for r in csv.DictReader(open(RES + 'f77b_vies_publicacao.csv'))}
p = find_p('A região geográfica não explicou as diferenças de ci entre os estudos')
replace_in(p, '(p = 0,514)', f"(p = {pv(float(rg[('ci','QM continente (com familia+ligante+reciclado)')]['p']))})",
  'Ajuste por região refeito com o reciclado amplo (metanalise/regiao_F77b.R → f77b_regiao_continente.csv).')
p = find_p('A comparação entre periódicos e literatura cinzenta não mostrou diferença.')
replace_in(p, '(p = 0,447)', f"(p = {pv(float(vi['cinzenta - periodico (ajustado familia+ligante+reciclado+continente)']['p']))})",
  'Ajuste do viés refeito com o reciclado amplo (metanalise/vies_F77b.R → f77b_vies_publicacao.csv).')

# ---------- 9. Discussão ----------
U = fnum(float(uh['est']), 1)
p = find_p('Por metro cúbico, porém, a relação se inverte.')
replace_in(p, '492,5', U, 'Mesmo valor da Tabela 16 refeita.')
p = find_p('Entre os três moderadores analisados, o tipo de ligante foi o que mais influenciou o ci.')
replace_in(p, 'aumentou o AIC em 77,2, contra 32,9 da família de resistência, e a parcela da variação que só ele explica foi de 16,1%, contra 4,1%. Comparando concretos com a mesma resistência, o ligante álcali-ativado teve ci 53,3% menor que o cimento Portland, e o Portland com adições, 16,3% menor.',
  f"aumentou o AIC em {daic(I('ci','ligante','dAIC_ao_retirar'))}, contra {daic(I('ci','familia_res','dAIC_ao_retirar'))} da família de resistência, e a parcela da variação que só ele explica foi de {pct(I('ci','ligante','R2m_exclusivo'))}, contra {pct(I('ci','familia_res','R2m_exclusivo'))}. Comparando concretos com a mesma resistência, o ligante álcali-ativado teve ci {pc('ligantealcali_ativado')}% menor que o cimento Portland, e o Portland com adições, {pc('liganteportland_adicoes')}% menor.",
  'Números da Tabela 17 e da análise «mesma resistência» refeitas.')
p = find_p('O material reciclado não alterou o ci (p = 0,879)')
replace_in(p, 'O material reciclado não alterou o ci (p = 0,879) nem as emissões por metro cúbico (p = 0,143). Esse resultado é coerente',
  f"Com a definição adotada, que conta como reciclado qualquer resíduo no traço, o material reciclado não alterou o ci no modelo conjunto (p = {pv(float(coef[('ci','recicladosim')]['p']))}), mas reduziu as emissões em {fnum(-float(coef[('co2_kg_m3','recicladosim')]['est']),1)} kg CO₂eq/m³ (p = {pv(float(coef[('co2_kg_m3','recicladosim')]['p']))}) e, na mesma resistência, o ci em {pc('recicladosim')}% (p = {pv(M('recicladosim','p'))}). Esse efeito se sobrepõe em parte ao do ligante, porque cinzas e escórias são, ao mesmo tempo, resíduos e adições, e por isso a redução atribuída ao Portland com adições diminuiu quando elas passaram a contar como reciclado. Quando só o agregado e a fibra reciclados são considerados, o material reciclado não altera o ci (p = 0,879) nem as emissões por metro cúbico (p = 0,143). Esse resultado é coerente",
  'Discussão do reciclado reescrita para a definição ampla. Os p = 0,879 e 0,143 continuam válidos para a definição antiga (só agregado/fibra), secção 9 dos resultados congelados — servem de comparação com Marinković et al. (2023).')
p = find_p('As combinações com menor ci foram as do HPC e do concreto convencional')
replace_in(p, 'com ligante álcali-ativado, com 5,23 e 5,44 kg',
  f"com ligante álcali-ativado e com resíduo no traço, com {fnum(by[('HPC','alcali_ativado','sim')],2)} e {fnum(by[('Convencional','alcali_ativado','sim')],2)} kg",
  'Combinações da Tabela 18 refeita.')
replace_in(p, 'com ci de 7,09', f"com ci de {fnum(by[('UHPC','portland_adicoes','nao')],2)}", 'Combinações da Tabela 18 refeita.')
A = fnum(-M('ligantealcali_ativado', 'pct'), 0); Ad = fnum(-M('liganteportland_adicoes', 'pct'), 0)
p = find_p('A região do autor de correspondência também não explicou as diferenças.')
replace_in(p, 'em 53% na mesma resistência', f"em {A}% na mesma resistência", 'Análise «mesma resistência» refeita: −50,3%.')

# ---------- 10. Conclusão ----------
p = find_p('Quanto ao primeiro objetivo específico, o ci médio foi de 11,02')
replace_in(p, '492,5', U, 'Mesmo valor da Tabela 16 refeita.')
p = find_p('Entre as contribuições da pesquisa, destacam-se quatro.')
replace_in(p, 'reduziu o ci em 53%, e o Portland com adições, em 16%.', f"reduziu o ci em {A}%, e o Portland com adições, em {Ad}%.",
  'Análise «mesma resistência» refeita: −50,3% e −12,0%.')

# ---------- 11. Resumo e Abstract ----------
p = find_p('O setor da construção civil responde por cerca de 37%')
replace_in(p, '492,5', U, 'Resumo: valor da Tabela 16 refeita.')
replace_in(p, 'reduziu o ci em 53%', f"reduziu o ci em {A}%", 'Resumo: análise «mesma resistência» refeita.')
p = find_p('The construction sector accounts for approximately 37%')
replace_in(p, '492.5', U.replace(',', '.'), 'Abstract: valor da Tabela 16 refeita.')
replace_in(p, 'reduced ci by 53%', f"reduced ci by {A}%", 'Abstract: análise «mesma resistência» refeita.')

for tree, name in ((doc, 'document.xml'), (cm, 'comments.xml'), (cx, 'commentsExtended.xml'), (ci, 'commentsIds.xml'), (ce, 'commentsExtensible.xml')):
    tree.write(D + name, xml_declaration=True, encoding='UTF-8', standalone=True)
print('ok, comentários até', cid[0])
