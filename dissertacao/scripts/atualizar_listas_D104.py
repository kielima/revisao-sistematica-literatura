"""D-104 (21/12/2026): atualiza o sumário e as listas de figuras, gráficos e tabelas da v21.
Páginas e entradas calculadas pelo LibreOffice (update dos índices, fontes Liberation com métrica
de Arial/Times); o resultado de cada campo TOC é refeito no XML original, no formato do Word
(hyperlink + PAGEREF para o marcador _Toc do título ou da legenda). Nada fora dos 4 campos muda,
além de marcadores _Toc novos nas legendas e títulos que ainda não tinham.
Uso: atualizar_listas_D104.py <docx_desempacotado_original> <docx_do_libreoffice_desempacotado>
"""
import sys, re, copy, random
from lxml import etree
W = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
q = lambda t: '{%s}%s' % (W, t)
ORIG, LO = sys.argv[1].rstrip('/') + '/word/document.xml', sys.argv[2].rstrip('/') + '/word/document.xml'
doc = etree.parse(ORIG); root = doc.getroot(); body = root.find(q('body'))
lo = etree.parse(LO).getroot()

def campos(r):
    ps = list(r.find(q('body')).iter(q('p'))); out = []
    for i, p in enumerate(ps):
        it = [e for e in p.iter(q('instrText')) if re.match(r'\s*TOC', e.text or '')]
        if not it: continue
        depth = 0; j = i; started = False
        while True:
            for e in ps[j].iter(q('fldChar')):
                t = e.get(q('fldCharType'))
                if t == 'begin': depth += 1; started = True
                elif t == 'end': depth -= 1
            if started and depth == 0: break
            j += 1
        out.append((it[0].text.strip(), ps[i:j + 1]))
    return out

def texto(p, skip_instr=True):
    s = ''
    for e in p.iter():
        if e.tag == q('t'): s += e.text or ''
        elif e.tag == q('tab'): s += '\t'
    return s
norm = lambda s: re.sub(r'\s+', ' ', s.replace('\t', ' ')).strip()

# entradas do LibreOffice
LOE = {}
for instr, ps in campos(lo):
    ents = []
    for p in ps:
        t = texto(p).lstrip('\t')
        if not t.strip(): continue
        st = p.find(q('pPr') + '/' + q('pStyle')); st = st.get(q('val')) if st is not None else None
        corpo, pag = t.rsplit('\t', 1)
        ents.append((st, corpo, pag.strip()))
    LOE[instr] = ents

# marcadores _Toc existentes, por texto do parágrafo (fora dos campos TOC)
dentro = set()
for _, ps in campos(root):
    for p in ps: dentro.add(p)
bm = {}; alvo = {}
for p in body.iter(q('p')):
    if p in dentro: continue
    k = norm(texto(p))
    if not k: continue
    alvo.setdefault(k, p)
    for b in p.iter(q('bookmarkStart')):
        if (b.get(q('name')) or '').startswith('_Toc'): bm.setdefault(k, b.get(q('name')))
ids = [int(x) for x in root.xpath('//w:bookmarkStart/@w:id', namespaces={'w': W})]
nid = [max(ids + [0]) + 1]
usados = set(root.xpath('//w:bookmarkStart/@w:name', namespaces={'w': W}))
novos = []
def marcador(k):
    if k in bm: return bm[k]
    p = alvo.get(k)
    if p is None: return None
    while True:
        nm = '_Toc%09d' % random.randint(100000000, 999999999)
        if nm not in usados: usados.add(nm); break
    s = etree.Element(q('bookmarkStart')); s.set(q('id'), str(nid[0])); s.set(q('name'), nm)
    e = etree.Element(q('bookmarkEnd')); e.set(q('id'), str(nid[0])); nid[0] += 1
    ppr = p.find(q('pPr'))
    (ppr.addnext(s) if ppr is not None else p.insert(0, s)); p.append(e)
    bm[k] = nm; novos.append(k); return nm

def r(text=None, tab=False, style='Hyperlink', fld=None, instr=None):
    e = etree.Element(q('r')); rp = etree.SubElement(e, q('rPr'))
    if style: etree.SubElement(rp, q('rStyle')).set(q('val'), style)
    etree.SubElement(rp, q('noProof'))
    if style is None: etree.SubElement(rp, q('webHidden'))
    if tab: etree.SubElement(e, q('tab'))
    if text is not None:
        t = etree.SubElement(e, q('t')); t.text = text; t.set('{http://www.w3.org/XML/1998/namespace}space', 'preserve')
    if fld: etree.SubElement(e, q('fldChar')).set(q('fldCharType'), fld)
    if instr:
        it = etree.SubElement(e, q('instrText')); it.text = instr; it.set('{http://www.w3.org/XML/1998/namespace}space', 'preserve')
    return e

def conteudo(corpo, pag, toc):
    partes = corpo.split('\t')
    if toc and len(partes) >= 2: num, tit = partes[0], '\t'.join(partes[1:]); chave = norm(tit)
    else: num, tit = None, corpo; chave = norm(corpo)
    nm = marcador(chave)
    runs = []
    if num is not None:
        runs += [r(num), r(tab=True, style=None), r(tit)]
    else: runs.append(r(tit))
    runs.append(r(tab=True, style=None))
    if nm:
        runs += [r(fld='begin', style=None), r(instr=' PAGEREF %s \\h ' % nm, style=None), r(fld='separate', style=None), r(pag, style=None), r(fld='end', style=None)]
        h = etree.Element(q('hyperlink')); h.set(q('anchor'), nm); h.set(q('history'), '1')
        for x in runs: h.append(x)
        return [h], True
    runs.append(r(pag, style=None))
    return runs, False

rel = []
for instr, ps in campos(root):
    ents = LOE[instr]; toc = instr.startswith('TOC \\z')
    primeira, ultima = ps[0], ps[-1]
    tmpl = {}
    for p in ps:
        st = p.find(q('pPr') + '/' + q('pStyle'))
        if st is not None: tmpl.setdefault(st.get(q('val')), p.find(q('pPr')))
    # cabeçalho do campo (begin, instr, separate) da primeira linha
    cab = []
    for ch in list(primeira):
        if ch.tag == q('r') and (ch.find(q('fldChar')) is not None or ch.find(q('instrText')) is not None):
            cab.append(ch)
            f = ch.find(q('fldChar'))
            if f is not None and f.get(q('fldCharType')) == 'separate': break
    fim_ok = not norm(texto(ultima))
    novos_p = []; sem = 0
    for k, (st, corpo, pag) in enumerate(ents):
        p = etree.Element(q('p'))
        base = tmpl.get(st) if st in tmpl else next(iter(tmpl.values()))
        p.append(copy.deepcopy(base))
        if k == 0:
            for c in cab: p.append(copy.deepcopy(c))
        cs, ok = conteudo(corpo, pag, toc); sem += (not ok)
        for c in cs: p.append(c)
        novos_p.append(p)
    assert fim_ok, instr
    pai = primeira.getparent(); pos = pai.index(primeira)
    for p in ps[:-1]: p.getparent().remove(p)
    for k, p in enumerate(novos_p): pai.insert(pos + k, p)
    rel.append((instr, len(ps) - 1, len(ents), sem))
doc.write(ORIG, xml_declaration=True, encoding='UTF-8', standalone=True)
for x in rel: print('%-28s antes %3d entradas, agora %3d, sem marcador %d' % x)
print('marcadores _Toc novos:', len(novos))
