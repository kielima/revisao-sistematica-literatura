import sys,copy,random,re
sys.path.insert(0,'/tmp/dzs')
from docx_tracked_lib import *
D='/tmp/dz/x/word/'
AUTH='Claude'; DATE='2026-12-05T12:00:00Z'
doc=load(D+'document.xml'); root=doc.getroot(); body=root.find(q('body'))
cm=load(D+'comments.xml'); cx=load(D+'commentsExtended.xml'); ci=load(D+'commentsIds.xml'); ce=load(D+'commentsExtensible.xml')
W14='http://schemas.microsoft.com/office/word/2010/wordml'
W15='http://schemas.microsoft.com/office/word/2012/wordml'
W16CID='http://schemas.microsoft.com/office/word/2016/wordml/cid'
W16CEX='http://schemas.microsoft.com/office/word/2018/wordml/cex'
nid=[20000]
def newid():
    nid[0]+=1; return str(nid[0])
used=set(re.findall(r'paraId="([0-9A-F]{8})"',open(D+'document.xml').read()+open(D+'comments.xml').read()))
def pid():
    while True:
        v='%08X'%random.randint(0x10000000,0x7FFFFFFF)
        if v not in used: used.add(v); return v
cid=[max(int(x) for x in cm.getroot().xpath('//w:comment/@w:id',namespaces=NS))]
def el(tag,**a):
    e=etree.Element(q(tag))
    for k,v in a.items(): e.set(q(k),v)
    return e
def run(text,rpr=None):
    r=el('r')
    if rpr is not None: r.append(copy.deepcopy(rpr))
    t=el('t'); t.text=text; t.set('{http://www.w3.org/XML/1998/namespace}space','preserve'); r.append(t); return r
def ins(*runs):
    i=el('ins',id=newid(),author=AUTH,date=DATE)
    for r in runs: i.append(r)
    return i
def todel(r):
    for t in r.findall(q('t')): t.tag=q('delText')
    d=el('del',id=newid(),author=AUTH,date=DATE); r.addprevious(d); d.append(r); return d
def add_comment(text):
    cid[0]+=1; c=str(cid[0]); p_id=pid(); dur='%08X'%random.randint(0x10000000,0x7FFFFFFF)
    com=el('comment',id=c,author=AUTH,date=DATE,initials='C')
    p=el('p'); p.set('{%s}paraId'%W14,p_id); p.set('{%s}textId'%W14,'77777777')
    r1=el('r'); rp=el('rPr'); rp.append(el('rStyle',val='CommentReference')); r1.append(rp); r1.append(el('annotationRef')); p.append(r1)
    p.append(run(text)); com.append(p); cm.getroot().append(com)
    e=etree.SubElement(cx.getroot(),'{%s}commentEx'%W15); e.set('{%s}paraId'%W15,p_id); e.set('{%s}done'%W15,'0')
    e=etree.SubElement(ci.getroot(),'{%s}commentId'%W16CID); e.set('{%s}paraId'%W16CID,p_id); e.set('{%s}durableId'%W16CID,dur)
    e=etree.SubElement(ce.getroot(),'{%s}commentExtensible'%W16CEX); e.set('{%s}durableId'%W16CEX,dur); e.set('{%s}dateUtc'%W16CEX,DATE)
    return c
def anchor(first,last,c):
    """commentRangeStart before first, End + reference after last (siblings in a paragraph)"""
    first.addprevious(el('commentRangeStart',id=c))
    e=el('commentRangeEnd',id=c); last.addnext(e)
    r=el('r'); rp=el('rPr'); rp.append(el('rStyle',val='CommentReference')); r.append(rp); r.append(el('commentReference',id=c)); e.addnext(r)
def find_p(sub):
    hits=[p for p in body.iter(q('p')) if sub in ptext(p)]
    assert len(hits)==1,(sub,len(hits)); return hits[0]
def replace_in(p,old,new,comment):
    """old must lie inside one visible run that is a direct child of p"""
    rs=[r for r in vis_runs(p) if old in rtext(r)]
    assert len(rs)==1 and rs[0].getparent() is p,(old,len(rs))
    r=rs[0]; t=rtext(r); i=t.index(old); rpr=r.find(q('rPr'))
    parts=[(t[:i],'keep'),(old,'del'),(t[i+len(old):],'keep')]
    first=None
    for txt,kind in parts:
        if not txt: continue
        nr=run(txt,rpr); r.addprevious(nr)
        if kind=='del':
            d=todel(nr); iv=ins(run(new,rpr)); d.addnext(iv); first=(d,iv)
    r.getparent().remove(r)
    anchor(first[0],first[1],add_comment(comment))
def new_par_after(ref,segments,comment,template=None):
    """segments: list of (text, rPr-element-or-None); paragraph mark inserted"""
    p=el('p'); p.set('{%s}paraId'%W14,pid()); p.set('{%s}textId'%W14,'77777777')
    tpl=template if template is not None else ref
    ppr=tpl.find(q('pPr'))
    ppr=copy.deepcopy(ppr) if ppr is not None else el('pPr')
    for x in ppr.findall(q('rPr')): ppr.remove(x)
    for x in ppr.findall(q('sectPr')): ppr.remove(x)
    prp=el('rPr'); prp.append(el('ins',id=newid(),author=AUTH,date=DATE)); ppr.append(prp)
    p.append(ppr)
    iv=ins(*[run(t,r) for t,r in segments]); p.append(iv)
    ref.addnext(p); anchor(iv,iv,add_comment(comment)); return p

# 1. título da secção
h=find_p('Normalização dos dados e medida de efeito')
assert ptext(h)=='Normalização dos dados e medida de efeito'
replace_in(h,'Normalização','Harmonização e normalização',
  'Harmonização (pedido da Kiê, 05/12/2026): o procedimento descrito nesta secção é uma harmonização no sentido de Heath e Mann (2012) e não só uma normalização.')
# 2. frase de abertura
p850=find_p('incluindo a etapa de normalização dos dados')
replace_in(p850,'a etapa de normalização dos dados','as etapas de harmonização e normalização dos dados',
  'Harmonização (Kiê, 05/12/2026): acompanha o novo título da secção.')
# 3. parágrafo novo depois do título
p852=find_p('A heterogeneidade das unidades funcionais adotadas nos estudos primários')
new_par_after(h,[
 ('Em metanálises de ACV, a harmonização é uma abordagem metanalítica que trata a inconsistência de métodos e premissas entre as estimativas publicadas (Heath; Mann, 2012). Nesta pesquisa, a harmonização abrangeu a base de cálculo das emissões, em kg CO₂eq por metro cúbico de concreto, a normalização pela resistência e pela vida útil, o tratamento dos créditos e a desagregação dos módulos da EN 15804, descritos a seguir. Não foram harmonizados o método de caracterização do GWP (horizonte temporal e versão do IPCC), a base de dados de inventário de fundo nem a regra de alocação dos coprodutos adotados por cada estudo, que permanecem como fontes de heterogeneidade entre os estudos.',None)],
 'Harmonização (Kiê, 05/12/2026). Definição de Heath e Mann (2012, J. Ind. Ecol., v. 16, n. S1, p. S8-S11), lida na página do OSTI (osti.gov/biblio/1041356): «Harmonization is a meta-analytical approach that addresses inconsistency in methods and assumptions». POR CONFIRMAR: obter o PDF e conferir a página exata. O que foi e não foi harmonizado: metanalise/DECISOES_METANALISE.md (créditos F1–F9, etapas F39, A4 F38/F59, vida útil F33/F73).',
 template=p852)
# 4. limitações
lim=find_p('Outras vêm das aproximações adotadas')
new_par_after(lim,[
 ('Por fim, a harmonização dos dados foi parcial. Os valores de CO₂eq foram usados tal como publicados quanto ao método de caracterização do GWP, à base de dados de inventário de fundo e à regra de alocação dos coprodutos, que variam entre os estudos, e a resistência não foi convertida do valor médio para o característico nem entre corpos de prova cúbicos e cilíndricos. Essas diferenças não puderam ser corrigidas sem dados que os estudos não publicam e somam-se à heterogeneidade estimada pelo modelo.',None)],
 'Harmonização (Kiê, 05/12/2026): limitação correspondente ao novo parágrafo da secção «Harmonização e normalização dos dados e medida de efeito». Exemplos no banco: KOCAK 4855 com GWP20; PATRISIA com alocação económica.')
# 5. referência
hig=find_p('HIGGINS, J. P. T.; THOMPSON, S. G. Quantifying heterogeneity')
lang=hig.find('w:r/w:rPr',NS)
bold=copy.deepcopy(lang); bold.insert(0,el('bCs')); bold.insert(0,el('b'))
prev=hig.getprevious()
assert ptext(prev).startswith('HAMAD')
new_par_after(prev,[
 ('HEATH, G. A.; MANN, M. K. Background and reflections on the life cycle assessment harmonization project. ',lang),
 ('Journal of Industrial Ecology',bold),
 (', v. 16, n. S1, p. S8-S11, 2012. DOI: 10.1111/j.1530-9290.2012.00478.x.',lang)],
 'Harmonização (Kiê, 05/12/2026): referência nova. Metadados confirmados no RePEc/IDEAS e no OSTI; PDF por obter.', template=hig)

for tree,name in ((doc,'document.xml'),(cm,'comments.xml'),(cx,'commentsExtended.xml'),(ci,'commentsIds.xml'),(ce,'commentsExtensible.xml')):
    tree.write(D+name,xml_declaration=True,encoding='UTF-8',standalone=True)
print('ok, comentários até',cid[0])
