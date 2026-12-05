"""D-043: gráficos da página kielima.com/metanalise na dissertação v20, em alterações controladas.
Uso: python aplicar_D043_graficos.py <dir docx descompactado> <dir figuras_pagina>"""
import sys,copy,random,re,shutil,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from docx_tracked_lib import *
from PIL import Image
X=sys.argv[1]; D=X+'/word/'; FIG=sys.argv[2]
AUTH='Claude'; DATE='2026-12-05T13:00:00Z'
W14='http://schemas.microsoft.com/office/word/2010/wordml'
W15='http://schemas.microsoft.com/office/word/2012/wordml'
W16CID='http://schemas.microsoft.com/office/word/2016/wordml/cid'
W16CEX='http://schemas.microsoft.com/office/word/2018/wordml/cex'
WP='http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing'
A='http://schemas.openxmlformats.org/drawingml/2006/main'
PIC='http://schemas.openxmlformats.org/drawingml/2006/picture'
R='http://schemas.openxmlformats.org/officeDocument/2006/relationships'
PR='http://schemas.openxmlformats.org/package/2006/relationships'
doc=load(D+'document.xml'); root=doc.getroot(); body=root.find(q('body'))
cm=load(D+'comments.xml'); cx=load(D+'commentsExtended.xml'); ci=load(D+'commentsIds.xml'); ce=load(D+'commentsExtensible.xml')
rels=load(D+'_rels/document.xml.rels')
raw=open(D+'document.xml').read()
nid=[30000]
def newid(): nid[0]+=1; return str(nid[0])
used=set(re.findall(r'paraId="([0-9A-F]{8})"',raw+open(D+'comments.xml').read()))
def pid():
    while True:
        v='%08X'%random.randint(0x10000000,0x7FFFFFFF)
        if v not in used: used.add(v); return v
cid=[max(int(x) for x in cm.getroot().xpath('//w:comment/@w:id',namespaces=NS))]
docpr=[max(int(x) for x in re.findall(r'docPr id="(\d+)"',raw))]
rid=[max(int(x) for x in re.findall(r'Id="rId(\d+)"',open(D+'_rels/document.xml.rels').read()))]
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
    first.addprevious(el('commentRangeStart',id=c))
    e=el('commentRangeEnd',id=c); last.addnext(e)
    r=el('r'); rp=el('rPr'); rp.append(el('rStyle',val='CommentReference')); r.append(rp); r.append(el('commentReference',id=c)); e.addnext(r)
def find_p(sub,start=False):
    hits=[p for p in body.iter(q('p')) if (ptext(p).startswith(sub) if start else sub in ptext(p))]
    assert len(hits)==1,(sub,len(hits)); return hits[0]
def add_image(fname,name):
    src=os.path.join(FIG,fname); rid[0]+=1; r='rId%d'%rid[0]
    tgt='media/d043_'+fname; shutil.copy(src,D+tgt)
    e=etree.SubElement(rels.getroot(),'{%s}Relationship'%PR); e.set('Id',r)
    e.set('Type','http://schemas.openxmlformats.org/officeDocument/2006/relationships/image'); e.set('Target',tgt)
    w,h=Image.open(src).size; cxv=5582285; cyv=int(cxv*h/w)
    docpr[0]+=1; n=docpr[0]
    xml=f'''<w:r xmlns:w="{W}" xmlns:wp="{WP}" xmlns:a="{A}" xmlns:pic="{PIC}" xmlns:r="{R}"><w:rPr><w:noProof/></w:rPr><w:drawing><wp:inline distT="0" distB="0" distL="0" distR="0"><wp:extent cx="{cxv}" cy="{cyv}"/><wp:effectExtent l="0" t="0" r="0" b="0"/><wp:docPr id="{n}" name="{name}"/><wp:cNvGraphicFramePr><a:graphicFrameLocks noChangeAspect="1"/></wp:cNvGraphicFramePr><a:graphic><a:graphicData uri="{PIC}"><pic:pic><pic:nvPicPr><pic:cNvPr id="{n}" name="{fname}"/><pic:cNvPicPr><a:picLocks noChangeAspect="1"/></pic:cNvPicPr></pic:nvPicPr><pic:blipFill><a:blip r:embed="{r}"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill><pic:spPr bwMode="auto"><a:xfrm><a:off x="0" y="0"/><a:ext cx="{cxv}" cy="{cyv}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:noFill/></pic:spPr></pic:pic></a:graphicData></a:graphic></wp:inline></w:drawing></w:r>'''
    return etree.fromstring(xml)
def new_p(style=None,template=None,keepnext=False):
    p=el('p'); p.set('{%s}paraId'%W14,pid()); p.set('{%s}textId'%W14,'77777777')
    if template is not None and template.find(q('pPr')) is not None:
        ppr=copy.deepcopy(template.find(q('pPr')))
        for x in ppr.findall(q('rPr'))+ppr.findall(q('sectPr')): ppr.remove(x)
    else: ppr=el('pPr')
    if style:
        for x in ppr.findall(q('pStyle')): ppr.remove(x)
        ppr.insert(0,el('pStyle',val=style))
    if keepnext and ppr.find(q('keepNext')) is None: ppr.append(el('keepNext'))
    prp=el('rPr'); prp.append(el('ins',id=newid(),author=AUTH,date=DATE)); ppr.append(prp)
    p.append(ppr); return p
def caption_p(num,title):
    """legenda com campo SEQ complexo (fldChar), todo dentro de w:ins para a rejeição apagar tudo"""
    p=new_p('Caption',keepnext=True)
    def fc(t):
        r=el('r'); r.append(el('fldChar',fldCharType=t)); return r
    ri=el('r'); it=el('instrText'); it.text=' SEQ Gráfico \\* ARABIC '; it.set('{http://www.w3.org/XML/1998/namespace}space','preserve'); ri.append(it)
    rn=el('r'); rp=el('rPr'); rp.append(el('noProof')); rn.append(rp); t=el('t'); t.text=str(num); rn.append(t)
    p.append(ins(run('Gráfico '),fc('begin'),ri,fc('separate'),rn,fc('end'),run(' - '+title)))
    return p
BODYTPL=find_p('A heterogeneidade foi muito elevada. O teste Q')
FONTE='Fonte: Autoria própria (Lima, 2026), a partir do painel interativo da metanálise (kielima.com/metanalise).'
def bloco(after,intro,num,title,fname,comment,nota=None):
    """insere: parágrafo de texto (opcional), legenda, figura, fonte, nota — depois de `after`"""
    seq=[]
    if intro:
        p=new_p(template=BODYTPL); p.append(ins(run(intro))); seq.append(p)
    seq.append(caption_p(num,title))
    p=new_p('Figuras'); p.append(ins(add_image(fname,'Gráfico %d'%num))); seq.append(p)
    p=new_p('Fonte'); p.append(ins(run(FONTE))); seq.append(p)
    if nota:
        p=new_p('Fonte'); p.append(ins(run(nota))); seq.append(p)
    cur=after
    for p in seq: cur.addnext(p); cur=p
    first=seq[0].findall(q('ins'))[0]
    anchor(first,first,add_comment(comment))
    return cur
NOTA_FOREST=('Nota: o losango é a estimativa do modelo multinível (rma.mv, REML) e a barra, o seu intervalo de confiança de 95%; '
             'o círculo vazio é a mediana dos pares; n = número de pares.')
REG='Figura exportada da página kielima.com/metanalise (metanalise/figuras_pagina/, D-043, aprovado pela Kiê em 05/12/2026). '

# 1. Gráfico 7 — trocar a imagem já inserida (22/11) pelo funil por etapa da página
cap7=find_p('Gráfico 7 - Quantidade de estudos após cada etapa da RSL.')
fig7=cap7.getnext(); assert fig7.find(f'{q("pPr")}/{q("pStyle")}').get(q('val'))=='Figuras'
old=fig7.findall(q('ins'))
if old:  # imagem de 22/11 ainda por aceitar: substitui-se dentro da mesma inserção
    assert len(old)==1 and old[0].get(q('author'))=='Claude'
    for c in list(old[0]): old[0].remove(c)
    old[0].set(q('date'),DATE); old[0].append(add_image('funil_etapas.png','Gráfico 7 atualizado'))
else:    # imagem já aceite: apagar em alterações controladas e inserir a nova
    rs=[r for r in fig7.findall(q('r')) if r.find(q('drawing')) is not None]; assert len(rs)==1
    d=el('del',id=newid(),author=AUTH,date=DATE); rs[0].addprevious(d); d.append(rs[0])
    iv=ins(add_image('funil_etapas.png','Gráfico 7 atualizado')); d.addnext(iv); old=[iv]
fonte7=fig7.getnext(); assert ptext(fonte7)=='Fonte: Autoria própria.'
anchor(old[0],old[0],add_comment(REG+'Imagem trocada pelo funil por etapa da página (funil_etapas.png): 5.093 → 2.191 → 542 → 524 → 362 + 104, corte 4,0/7 (D-008). Substitui a imagem anterior do Gráfico 7.'))

# 2. Gráfico 8 — unidades de CO2 (Harmonização)
p=find_p('O numerador do índice é a emissão em kg CO₂eq por metro cúbico de concreto.',start=True)
bloco(p,'O Gráfico 8 mostra a base em que os estudos publicaram as emissões. A maior parte dos valores foi publicada em kg CO₂eq/m³ ou pôde ser convertida com números do próprio artigo; os valores em outras bases que não puderam ser convertidos sem assumir dados (por tonelada de material, por m² de área construída, por elemento estrutural, entre outras) e os valores incoerentes ou incompletos ficaram fora da análise.',
      8,'Base em que os estudos publicaram as emissões de CO₂eq (número de pares)','unidades_co2.png',
      REG+'Gráfico novo: unidades_co2.png (todos os estratos). Numeração automática (campo SEQ): fica 8 por vir antes dos resultados; atualizar campos (F9) depois de aceitar.')

# 3. Gráfico 9 — dispersão (5.1.1, depois da Tabela 12)
p=find_p('A heterogeneidade foi muito elevada. O teste Q').getprevious(); assert ptext(p).startswith('Fonte: Autoria própria')
bloco(p,'O Gráfico 9 mostra os 1.113 pares do estrato principal, por família de resistência. As emissões por metro cúbico variam muito dentro de cada faixa de resistência, o que é coerente com a heterogeneidade elevada descrita a seguir.',
      9,'Resistência à compressão e emissões de CO₂eq por metro cúbico dos pares do estrato principal, por família de resistência','dispersao_fck_co2_principal.png',
      REG+'Gráfico novo: dispersao_fck_co2_principal.png (estrato principal, sem desconto, cor por classe Convencional/HPC/UHPC).')

# 4. Gráficos 10 e 11 — forest ci e ci_t por classe (5.1.3, depois da Tabela 15)
p=find_p('Por metro cúbico, a relação se inverte.',start=True).getprevious(); assert ptext(p).startswith('Fonte: Autoria própria')
cur=bloco(p,'Os Gráficos 10 e 11 apresentam os mesmos resultados da Tabela 15 em forma de forest plot, para o ci e para o cit.',
      10,'ci por família de resistência (estrato principal)','forest_classes_ci_principal.png',
      REG+'Gráfico novo: forest_classes_ci_principal.png (11,02 / 9,16 / 6,07; total 10,54 [9,87–11,20], n = 1.113 — confere com a Tabela 12 e a Tabela 15).',nota=NOTA_FOREST)
bloco(cur,None,11,'cit por família de resistência (estrato principal)','forest_classes_cit_principal.png',
      REG+'Gráfico novo: forest_classes_cit_principal.png (0,207 / 0,172 / 0,091; total 0,196 [0,182–0,210] — confere com a Tabela 15). Pedido da Kiê: o ci_t também entra.',nota=NOTA_FOREST)

# 5. Gráfico 12 — mapa (depois da Tabela 19)
p=find_p('O teste de Egger, aplicado aos 191 pares',start=True).getprevious().getprevious(); assert ptext(p).startswith('Fonte: Autoria própria')
bloco(p,'O Gráfico 12 mostra a origem dos 466 artigos incluídos, pelo país do autor de correspondência.',
      12,'Artigos incluídos por país do autor de correspondência','mapa_paises.png',
      REG+'Gráfico novo: mapa_paises.png (todos os 466 artigos incluídos).')

# 6. Gráfico 13 — rede de citações (Trabalhos futuros)
p=find_p('Recomenda-se também refazer as comparações com fatores de emissão brasileiros',start=True)
bloco(p,'Por fim, a rede de citações entre os 466 artigos incluídos (Gráfico 13), com 560 ligações identificadas a partir das listas de referências, pode ser explorada numa análise bibliométrica que identifique os estudos mais influentes e os grupos de pesquisa da área.',
      13,'Linha temporal dos artigos incluídos e citações entre eles','rede_citacoes.png',
      REG+'Gráfico novo: rede_citacoes.png, em Trabalhos futuros (pedido da Kiê).')

for tree,name in ((doc,'document.xml'),(cm,'comments.xml'),(cx,'commentsExtended.xml'),(ci,'commentsIds.xml'),(ce,'commentsExtensible.xml'),(rels,'_rels/document.xml.rels')):
    tree.write(D+name,xml_declaration=True,encoding='UTF-8',standalone=True)
print('ok, comentários até',cid[0],'rId até',rid[0])
