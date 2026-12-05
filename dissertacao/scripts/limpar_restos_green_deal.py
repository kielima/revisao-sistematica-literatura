"""Antes de aceitar as revisões: os dois parágrafos do Green Deal repetidos na secção de ACV foram apagados
a 23/11, mas ficaram de fora da revisão os parênteses e a pontuação das citações («()» e «,;,»).
Marca esses restos como apagados com a mesma data, para a aceitação limpar os parágrafos por inteiro."""
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from docx_tracked_lib import *
D=sys.argv[1]+'/word/'
doc=load(D+'document.xml'); b=doc.getroot().find(q('body')); n=0
for p in b.iter(q('p')):
    d=deltext(p)
    if 'A União Europeia estruturou sua estratégia climática' in d or 'Dentro do Green Deal, o setor da construção' in d:
        vt=ptext(p).replace(' ','')
        if vt not in ('()',',;,'): continue
        for r in vis_runs(p):
            if r.getparent() is not p and r.getparent().tag!=q('ins'): continue
            for t in r.findall(q('t')): t.tag=q('delText')
            e=etree.Element(q('del')); e.set(q('id'),str(90000+n)); e.set(q('author'),'Claude'); e.set(q('date'),'2026-11-23T00:45:00Z')
            r.addprevious(e); e.append(r); n+=1
doc.write(D+'document.xml',xml_declaration=True,encoding='UTF-8',standalone=True)
print('runs marcados',n)
