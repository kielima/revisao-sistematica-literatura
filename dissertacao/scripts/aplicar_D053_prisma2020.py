"""D-053 (#1239): checklist PRISMA 2020 desta dissertação no Apêndice I.

Pedido da tarefa #1239: «Rodar o checklist PRISMA 2020 (27 itens) e declarar o que foi automático».
O texto de cada item é o de Page et al. (2021, BMJ 372:n160 — explanation and elaboration), lido no PDF
da pasta de referências. A coluna «Onde» aponta a seção da v21 (numeração conferida no PDF renderizado);
a coluna «Situação» diz Sim / Parcial / Não e o que falta. Nova tabela no fim do Apêndice I (seção em
paisagem), depois do PRISMA-P 2015; como é a última tabela, nenhuma remissão muda. Título do apêndice
passa a nomear os dois checklists.

Uso: python aplicar_D053_prisma2020.py <pasta do docx descompactado>
"""
import sys, copy, random, re, csv, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from docx_tracked_lib import *

D = sys.argv[1].rstrip('/') + '/word/'

AUTH = 'Claude'; DATE = '2026-12-07T20:30:00Z'  # D-053
_OLD_DATE = '2026-12-07T19:00:00Z'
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


I = [
 ('Título', '1', 'Identify the report as a systematic review', 'Capa e folha de rosto', 'Parcial. O título nomeia a metanálise («via Meta-análise»), mas não a revisão sistemática.'),
 ('Resumo', '2', 'See the PRISMA 2020 for Abstracts checklist', 'Resumo e Abstract', 'Parcial. Objetivo, fontes, número de estudos, resultado principal e limitação estão presentes; o checklist PRISMA 2020 for Abstracts não foi conferido item a item.'),
 ('Introdução: justificativa', '3', 'Describe the rationale for the review in the context of existing knowledge', '1.1 e 1.3', 'Sim.'),
 ('Introdução: objetivos', '4', 'Provide an explicit statement of the objective(s) or question(s) the review addresses', '1.4 e 1.5; Tabela 7 (questão principal)', 'Sim.'),
 ('Métodos: critérios de elegibilidade', '5', 'Specify the inclusion and exclusion criteria for the review and how studies were grouped for the syntheses', '3.1.1 (Etapas 1 a 4 e Tabela 7); 3.1.8 (famílias de resistência, ligante e reciclado)', 'Sim.'),
 ('Métodos: fontes de informação', '6', 'Specify all databases, registers, websites, organisations, reference lists, and other sources searched or consulted to identify studies. Specify the date when each source was last searched or consulted', '3.1.2 e 3.1.3', 'Sim. Sete bases, busca em 15 de abril de 2025; bases excluídas e motivo em 3.1.2. Listas de referências não foram consultadas; os estudos citados pelas 58 revisões ficam como candidatos (3.1.7).'),
 ('Métodos: estratégia de busca', '7', 'Present the full search strategies for all databases, registers, and websites, including any filters and limits used', '3.1.2 (string) e 3.1.3 (filtros)', 'Sim. A mesma string foi aplicada em todas as bases, sem adaptação de sintaxe.'),
 ('Métodos: processo de seleção', '8', 'Specify the methods used to decide whether a study met the inclusion criteria of the review, including how many reviewers screened each record and each report retrieved, whether they worked independently, and, if applicable, details of automation tools used in the process', '3.1.3 e 3.1.4; Apêndice II', 'Parcial. Automação declarada: remoção de duplicatas no Parsifal; primeira triagem no n8n com o Gemini 2.0 Flash (só registro histórico); Etapa 1 refeita por agentes de IA em lotes, com auditoria entre lotes. O texto não diz quantos revisores leram cada registro nas Etapas 2 a 4 nem se trabalharam de forma independente.'),
 ('Métodos: coleta de dados', '9', 'Specify the methods used to collect data from reports, including how many reviewers collected data from each report, whether they worked independently, any processes for obtaining or confirming data from study investigators, and, if applicable, details of automation tools used in the process', '3.1.5', 'Parcial. Extração com o Claude (Anthropic), saída em JSON com a página de cada dado e gravação por script Python. Faltam o número de revisores, a conferência humana e se houve contato com os autores. O texto remete o prompt de extração ao Apêndice II, que traz o prompt da triagem no n8n.'),
 ('Métodos: itens de dados', '10a', 'List and define all outcomes for which data were sought. Specify whether all results that were compatible with each outcome domain in each study were sought (for example, for all measures, time points, analyses), and, if not, the methods used to decide which results to collect', '3.1.8 (harmonização e medida de efeito)', 'Sim. Desfecho primário ci e secundário cit; regras para escolher o fck (medido ou de projeto), a idade do ensaio e o valor de CO₂ sem desconto.'),
 ('', '10b', 'List and define all other variables for which data were sought (such as participant and intervention characteristics, funding sources). Describe any assumptions made about any missing or unclear information', '3.1.5 (nove variáveis) e 3.1.8 (hierarquias de vida útil, idade e massa específica)', 'Sim. As premissas para dado ausente (vida útil por norma ou 50 anos; 2.400 kg/m³ no A4) estão declaradas.'),
 ('Métodos: risco de viés dos estudos', '11', 'Specify the methods used to assess risk of bias in the included studies, including details of the tool(s) used, how many reviewers assessed each study and whether they worked independently, and, if applicable, details of automation tools used in the process', '3.1.6', 'Parcial. Instrumento próprio de sete itens (QA a QG) e estratos de qualidade descritos; o texto não diz quem pontuou nem se houve avaliação em dupla ou automação.'),
 ('Métodos: medidas de efeito', '12', 'Specify for each outcome the effect measure(s) (such as risk ratio, mean difference) used in the synthesis or presentation of results', '3.1.8 (equações 1 e 2)', 'Sim. ci em kg CO₂eq/(m³·MPa) e cit em kg CO₂eq/(m³·MPa·ano).'),
 ('Métodos: síntese', '13a', 'Describe the processes used to decide which studies were eligible for each synthesis (such as tabulating the study intervention characteristics and comparing against the planned groups for each synthesis (item #5))', '3.1.8 (estrutura da metanálise; famílias e moderadores)', 'Sim.'),
 ('', '13b', 'Describe any methods required to prepare the data for presentation or synthesis, such as handling of missing summary statistics or data conversions', '3.1.8 (harmonização; seleção do modelo, variância sem dispersão publicada)', 'Sim.'),
 ('', '13c', 'Describe any methods used to tabulate or visually display results of individual studies and syntheses', '3.1.8 (análise estatística: forest plots)', 'Sim.'),
 ('', '13d', 'Describe any methods used to synthesise results and provide a rationale for the choice(s). If meta-analysis was performed, describe the model(s), method(s) to identify the presence and extent of statistical heterogeneity, and software package(s) used', '3.1.8 (seleção do modelo; heterogeneidade; análise estatística)', 'Sim. Modelo multinível de efeitos aleatórios, Q de Cochran e I², R com o pacote metafor.'),
 ('', '13e', 'Describe any methods used to explore possible causes of heterogeneity among study results (such as subgroup analysis, metaregression)', '3.1.8 (famílias e moderadores; importância relativa)', 'Sim.'),
 ('', '13f', 'Describe any sensitivity analyses conducted to assess robustness of the synthesised results', '3.1.6 (estrato de sensibilidade) e 3.1.8', 'Sim.'),
 ('Métodos: viés de relato', '14', 'Describe any methods used to assess risk of bias due to missing results in a synthesis (arising from reporting biases)', '3.1.8 (análise estatística) e 3.1.1', 'Sim. Teste de Egger nos pares com dispersão publicada e comparação entre periódicos e literatura cinzenta; viés de relato da Etapa 2 declarado em 3.1.1.'),
 ('Métodos: certeza da evidência', '15', 'Describe any methods used to assess certainty (or confidence) in the body of evidence for an outcome', '—', 'Não. Não se aplicou instrumento formal de certeza da evidência (como o GRADE).'),
 ('Resultados: seleção dos estudos', '16a', 'Describe the results of the search and selection process, from the number of records identified in the search to the number of studies included in the review, ideally using a flow diagram (see fig 1)', '3.1.7 (fluxograma PRISMA, Figura 11)', 'Sim.'),
 ('', '16b', 'Cite studies that might appear to meet the inclusion criteria, but which were excluded, and explain why they were excluded', 'Banco de dados (Lima, 2026)', 'Parcial. O critério de saída de cada registro está no banco de dados; o texto não cita estudos limítrofes excluídos.'),
 ('Resultados: características dos estudos', '17', 'Cite each included study and present its characteristics', '3.1.5 (Tabela 8, exemplos); banco de dados (Lima, 2026)', 'Parcial. Os 466 estudos e suas características estão no banco de dados; no texto aparecem só exemplos.'),
 ('Resultados: risco de viés nos estudos', '18', 'Present assessments of risk of bias for each included study', '3.1.6; banco de dados (Lima, 2026)', 'Parcial. A pontuação QA a QG de cada estudo está no banco de dados; o texto dá a distribuição e os estratos.'),
 ('Resultados: estudos individuais', '19', 'For all outcomes, present for each study (a) summary statistics for each group (where appropriate) and (b) an effect estimate and its precision (such as confidence/credible interval), ideally using structured tables or plots', '5.1; banco de dados e painel (kielima.com/metanalise)', 'Parcial. No texto, os forest plots são por família; os valores por estudo estão no banco de dados e no painel.'),
 ('Resultados: sínteses', '20a', 'For each synthesis, briefly summarise the characteristics and risk of bias among contributing studies', '5.1.1 e 5.1.3', 'Sim. Número de pares e de estudos e estrato de qualidade de cada síntese.'),
 ('', '20b', 'Present results of all statistical syntheses conducted. If meta-analysis was done, present for each the summary estimate and its precision (such as confidence/credible interval) and measures of statistical heterogeneity. If comparing groups, describe the direction of the effect', '5.1.1 e 5.1.3', 'Sim.'),
 ('', '20c', 'Present results of all investigations of possible causes of heterogeneity among study results', '5.1.3', 'Sim.'),
 ('', '20d', 'Present results of all sensitivity analyses conducted to assess the robustness of the synthesised results', '5.1.2', 'Sim.'),
 ('Resultados: viés de relato', '21', 'Present assessments of risk of bias due to missing results (arising from reporting biases) for each synthesis assessed', '5.1.4', 'Sim.'),
 ('Resultados: certeza da evidência', '22', 'Present assessments of certainty (or confidence) in the body of evidence for each outcome assessed', '6.6', 'Parcial. A confiabilidade é discutida de forma qualitativa, sem graduação formal.'),
 ('Discussão', '23a', 'Provide a general interpretation of the results in the context of other evidence', '6.1 a 6.5', 'Sim.'),
 ('', '23b', 'Discuss any limitations of the evidence included in the review', '6.6 e 7.1', 'Sim.'),
 ('', '23c', 'Discuss any limitations of the review processes used', '3.1.1 e 7.1', 'Sim.'),
 ('', '23d', 'Discuss implications of the results for practice, policy, and future research', '7 e 7.2', 'Sim.'),
 ('Outras informações: registro e protocolo', '24a', 'Provide registration information for the review, including register name and registration number, or state that the review was not registered', '—', 'Não. O texto não informa registro (por exemplo, PROSPERO ou OSF) nem declara que a revisão não foi registrada.'),
 ('', '24b', 'Indicate where the review protocol can be accessed, or state that a protocol was not prepared', '3.1.1 (Tabela 7) e Apêndice I (PRISMA-P 2015)', 'Parcial. O protocolo está descrito no texto; não há protocolo publicado à parte.'),
 ('', '24c', 'Describe and explain any amendments to information provided at registration or in the protocol', '3.1.4; registro de decisões no repositório (Lima, 2026)', 'Sim. A triagem foi reestruturada em quatro etapas depois da primeira versão no n8n.'),
 ('Outras informações: apoio', '25', 'Describe sources of financial or nonfinancial support for the review, and the role of the funders or sponsors in the review', 'Agradecimentos', 'Parcial. Apoio da CAPES (Código de Financiamento 001) declarado; o papel do financiador não é descrito.'),
 ('Outras informações: conflito de interesses', '26', 'Declare any competing interests of review authors', '—', 'Não. Falta a declaração de conflito de interesses.'),
 ('Outras informações: dados e código', '27', 'Report which of the following are publicly available and where they can be found: template data collection forms; data extracted from included studies; data used for all analyses; analytic code; any other materials used in the review', '3.1.1, 3.1.5 e 3.1.8; repositório (Lima, 2026) e painel (kielima.com/metanalise)', 'Sim. Banco de dados, scripts de triagem, extração e metanálise e registro das decisões em repositório público.'),
]
assert len(I) == 42
C = ('D-053 (#1239): checklist PRISMA 2020 conferido contra a v21. Texto dos itens copiado de Page et al. (2021, BMJ 372:n160), PDF da pasta de referências; '
     'seções conferidas na numeração renderizada da v21. Lacunas para a Kiê decidir (itens 24a, 26 e quem revisou nas Etapas 2 a 4) anotadas em TAREFAS_DISSERTACAO.md.')
kids = list(body)
ti = [e for e in kids if e.tag == q('p') and ptext(e).strip() == 'APÊNDICE I - prisma-p 2015 checklist']
assert len(ti) == 1; ti = ti[0]
tprisma = ti.getnext()
while tprisma.tag != q('tbl'): tprisma = tprisma.getnext()
cap_t = [e for e in kids if e.tag == q('p') and ptext(e).startswith('Tabela 11 - Fatores de emissão adotados')][0]
tbl_t = cap_t.getnext()
while tbl_t.tag != q('tbl'): tbl_t = tbl_t.getnext()
fonte_t = tbl_t.getnext(); assert ptext(fonte_t).startswith('Fonte:')
ntab = len(re.findall(r'SEQ Tabela', etree.tostring(root).decode())) + 1

def mark_par_ins(p):
    ppr = p.find(q('pPr'))
    if ppr is None: ppr = el('pPr'); p.insert(0, ppr)
    rpr = ppr.find(q('rPr'))
    if rpr is None: rpr = el('rPr'); ppr.append(rpr)
    rpr.insert(0, el('ins', id=newid(), author=AUTH, date=DATE))
def track_runs(p):
    for r in [r for r in p if r.tag == q('r')]:
        i = el('ins', id=newid(), author=AUTH, date=DATE); r.addprevious(i); i.append(r)

# título do apêndice
replace_in(ti, 'prisma-p 2015 checklist', 'checklists prisma-p 2015 e prisma 2020', C)
intro = el('p'); intro.append(run(
    'A Tabela %d confere o relato desta dissertação com os 27 itens do PRISMA 2020 (Page et al., 2021). Para cada item, indica-se a seção em que ele é relatado '
    'e se o relato é completo, parcial ou ausente. Os itens 8, 9 e 11 registram também as etapas executadas com ferramentas automáticas.' % ntab))
cap = copy.deepcopy(cap_t)
ts = [t for t in cap.iter(q('t'))]
assert ts[0].text == 'Tabela ' and ts[1].text == '11'
ts[1].text = str(ntab); ts[2].text = ' - Checklist PRISMA 2020 desta dissertação'
for t in ts[3:]: t.text = ''
H = ['Seção e tópico', 'Item', 'Item do checklist (Page et al., 2021)', 'Onde está relatado', 'Situação']
W_ = [2000, 700, 4960, 2600, 3700]
tbl = copy.deepcopy(tbl_t)
rows = tbl.findall(q('tr')); hdr, tpl = rows[0], rows[1]
for r in rows: tbl.remove(r)
grid = tbl.find(q('tblGrid'))
for g in list(grid): grid.remove(g)
for w in W_: grid.append(el('gridCol', w=str(w)))
tw = tbl.find(q('tblPr')).find(q('tblW'))
if tw is not None: tw.set(q('w'), str(sum(W_))); tw.set(q('type'), 'dxa')
def make_row(template, vals, header):
    tr = copy.deepcopy(template)
    tc0 = tr.find(q('tc'))
    for tc in tr.findall(q('tc')): tr.remove(tc)
    trpr = tr.find(q('trPr'))
    if trpr is None: trpr = el('trPr'); tr.insert(0, trpr)
    if header and trpr.find(q('tblHeader')) is None: trpr.insert(0, el('tblHeader'))
    if not header and trpr.find(q('cantSplit')) is None: trpr.insert(0, el('cantSplit'))
    trpr.append(el('ins', id=newid(), author=AUTH, date=DATE))
    for k, v in enumerate(vals):
        tc = copy.deepcopy(tc0); tc.find(q('tcPr')).find(q('tcW')).set(q('w'), str(W_[k]))
        p = tc.find(q('p'))
        rr = [x for x in p if x.tag == q('r')]
        rpr = copy.deepcopy(rr[0].find(q('rPr'))) if rr and rr[0].find(q('rPr')) is not None else el('rPr')
        for tag in ('sz', 'szCs'):
            e_ = rpr.find(q(tag))
            if e_ is None: e_ = el(tag); rpr.append(e_)
            e_.set(q('val'), '18')
        if k == 2 and not header: rpr.append(el('lang', val='en-US'))
        for x in rr: p.remove(x)
        for x in p.findall(q('ins')): p.remove(x)
        jc = p.find(q('pPr')).find(q('jc'))
        if jc is not None: jc.set(q('val'), 'center' if (k == 1 or header) else 'left')
        p.append(ins(run(v, rpr))); mark_par_ins(p)
        tr.append(tc)
    return tr
tbl.append(make_row(hdr, H, True))
for v in I: tbl.append(make_row(tpl, list(v), False))
fonte = copy.deepcopy(fonte_t)
ft = list(fonte.iter(q('t'))); assert len(ft) == 1
ft[0].text = 'Fonte: Autoria própria, com os itens de Page et al. (2021). Lima (2026) é o repositório público de dados e scripts desta pesquisa.'
fpp = fonte.find(q('pPr')); ind = el('ind', firstLine='0'); sp = fpp.find(q('spacing')); (sp.addnext(ind) if sp is not None else fpp.insert(0, ind))
kn = fpp.find(q('keepNext'))
if kn is not None: fpp.remove(kn)
for p in (intro, cap, fonte):
    track_runs(p); mark_par_ins(p)
tprisma.addnext(intro); intro.addnext(cap); cap.addnext(tbl); tbl.addnext(fonte)
anchor(intro, list(intro)[-1], list(intro)[-1], add_comment(C))
for tree, name in ((doc, 'document.xml'), (cm, 'comments.xml'), (cx, 'commentsExtended.xml'), (ci, 'commentsIds.xml'), (ce, 'commentsExtensible.xml')):
    tree.write(D + name, xml_declaration=True, encoding='UTF-8', standalone=True)
print('ok: Tabela', ntab, 'comentários até', cid[0])
