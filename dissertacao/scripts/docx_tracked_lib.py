from lxml import etree
W='http://schemas.openxmlformats.org/wordprocessingml/2006/main'
NS={'w':W}
def q(t): return '{%s}%s'%(W,t)
def load(p):
    return etree.parse(p, etree.XMLParser(huge_tree=True, remove_blank_text=False))
def vis_runs(p):
    """runs whose text is visible (not deleted), in order"""
    out=[]
    for r in p.iter(q('r')):
        anc=[a.tag for a in r.iterancestors()]
        if q('del') in anc or q('moveFrom') in anc: continue
        # ensure r belongs to this paragraph (not nested p in textbox)
        if r.getparent() is None: continue
        pp=next(a for a in r.iterancestors() if a.tag==q('p'))
        if pp is not p: continue
        out.append(r)
    return out
def rtext(r):
    s=''
    for c in r:
        if c.tag==q('t'): s+=c.text or ''
        elif c.tag==q('tab'): s+='\t'
    return s
def ptext(p): return ''.join(rtext(r) for r in vis_runs(p))
def deltext(p):
    s=''
    for d in p.iter(q('delText')): s+=d.text or ''
    return s
