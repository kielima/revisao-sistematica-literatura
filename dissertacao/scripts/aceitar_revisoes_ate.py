"""Aceita, num .docx descompactado, as revisões (w:ins, w:del, w:rPrChange, marcas de parágrafo)
com data anterior a CORTE; mantém as de CORTE em diante. Remove os comentários anteriores a CORTE,
exceto os ids passados em --manter.
Uso: python aceitar_revisoes_ate.py <dir> 2026-12-05 [--manter id,id]"""
import sys,os,re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from docx_tracked_lib import *
X=sys.argv[1]; CORTE=sys.argv[2]
MANTER=set(sys.argv[4].split(',')) if len(sys.argv)>4 and sys.argv[3]=='--manter' else set()
D=X+'/word/'
def old(e): return (e.get(q('date')) or '')[:10] < CORTE
def unwrap(e):
    par=e.getparent(); i=par.index(e)
    for c in list(e): par.insert(i,c); i+=1
    par.remove(e)
def accept(tree):
    root=tree.getroot(); n=0
    # mudanças de formatação
    for e in list(root.iter(q('rPrChange'),q('pPrChange'),q('sectPrChange'),q('tblPrChange'),q('trPrChange'),q('tcPrChange'))):
        if old(e): e.getparent().remove(e); n+=1
    # linhas de tabela inseridas/apagadas
    for tr in list(root.iter(q('tr'))):
        trpr=tr.find(q('trPr'))
        if trpr is None: continue
        for m in trpr.findall(q('ins')):
            if old(m): trpr.remove(m); n+=1
        for m in trpr.findall(q('del')):
            if old(m): tr.getparent().remove(tr); n+=1; break
    # marcas de parágrafo inseridas
    for rpr in list(root.iter(q('rPr'))):
        if rpr.getparent().tag!=q('pPr'): continue
        for m in rpr.findall(q('ins')):
            if old(m): rpr.remove(m); n+=1
    # conteúdo apagado / inserido
    for e in list(root.iter(q('del'))):
        if e.getparent() is not None and e.getparent().tag!=q('rPr') and e.getparent().tag!=q('trPr') and old(e):
            e.getparent().remove(e); n+=1
    for e in list(root.iter(q('ins'))):
        if e.getparent() is not None and e.getparent().tag not in (q('rPr'),q('trPr')) and old(e):
            unwrap(e); n+=1
    # marcas de parágrafo apagadas: juntar com o parágrafo seguinte (repetir até não haver mais)
    while True:
      alvo=[p for p in root.iter(q('p')) if p.find(q('pPr')) is not None and p.find(q('pPr')).find(q('rPr')) is not None
            and any(old(m) for m in p.find(q('pPr')).find(q('rPr')).findall(q('del')))]
      if not alvo: break
      for p in alvo[:1]:
            ppr=p.find(q('pPr'))
            rpr=ppr.find(q('rPr')) if ppr is not None else None
            dm=[m for m in (rpr.findall(q('del')) if rpr is not None else []) if old(m)]
            if not dm: continue
            for m in dm: rpr.remove(m)
            nxt=p.getnext()
            if nxt is not None and nxt.tag==q('p'):
                for c in list(nxt):
                    if c.tag==q('pPr'): continue
                    p.append(c)
                # o parágrafo resultante fica com as propriedades do seguinte (como no Word)
                nppr=nxt.find(q('pPr'))
                if nppr is not None:
                    if ppr is not None: p.remove(ppr)
                    p.insert(0,nppr)
                nxt.getparent().remove(nxt)
            elif not ''.join(p.itertext()).strip() and p.find('.//'+q('drawing')) is None and p.find('.//'+q('sectPr')) is None:
                p.getparent().remove(p)
            n+=1
    return n
tot=0
for f in sorted(os.listdir(D)):
    if not f.endswith('.xml'): continue
    if not re.match(r'(document|footnotes|endnotes|header\d+|footer\d+|comments)\.xml$',f): continue
    t=load(D+f); k=accept(t)
    if k: t.write(D+f,xml_declaration=True,encoding='UTF-8',standalone=True); tot+=k; print(f,k)
# comentários antigos
cm=load(D+'comments.xml'); keep=set()
for c in list(cm.getroot()):
    if old(c) and c.get(q('id')) not in MANTER: cm.getroot().remove(c)
    else: keep.add(c.get(q('id')))
cm.write(D+'comments.xml',xml_declaration=True,encoding='UTF-8',standalone=True)
W14='http://schemas.microsoft.com/office/word/2010/wordml'
pids=set(x for x in re.findall(r'paraId="([0-9A-F]{8})"',open(D+'comments.xml').read()))
doc=load(D+'document.xml')
for tag in ('commentRangeStart','commentRangeEnd'):
    for e in list(doc.getroot().iter(q(tag))):
        if e.get(q('id')) not in keep: e.getparent().remove(e)
for e in list(doc.getroot().iter(q('commentReference'))):
    if e.get(q('id')) not in keep:
        r=e.getparent(); r.getparent().remove(r)
doc.write(D+'document.xml',xml_declaration=True,encoding='UTF-8',standalone=True)
for f,attr in (('commentsExtended.xml','{http://schemas.microsoft.com/office/word/2012/wordml}paraId'),('commentsIds.xml','{http://schemas.microsoft.com/office/word/2016/wordml/cid}paraId')):
    t=load(D+f); dur=set()
    for e in list(t.getroot()):
        if e.get(attr) not in pids: t.getroot().remove(e)
        elif f=='commentsIds.xml': dur.add(e.get('{http://schemas.microsoft.com/office/word/2016/wordml/cid}durableId'))
    t.write(D+f,xml_declaration=True,encoding='UTF-8',standalone=True)
t=load(D+'commentsExtensible.xml')
for e in list(t.getroot()):
    if e.get('{http://schemas.microsoft.com/office/word/2018/wordml/cex}durableId') not in dur: t.getroot().remove(e)
t.write(D+'commentsExtensible.xml',xml_declaration=True,encoding='UTF-8',standalone=True)
print('revisões aceites',tot,'comentários mantidos',len(keep))
