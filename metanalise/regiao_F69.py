"""F69 (Kiê, 2026-11-28): região geográfica de cada estudo = continente do país do autor de
correspondência (articles_final.xlsx col 58 pais_iso3, F15). Aproximação declarada da matriz
energética local; não é o local de produção do concreto.
Saída: metanalise/f69_regiao.csv (estudo, pais_iso3, continente). Correr da raiz do repo."""
import openpyxl, csv
CONT = {
 'Ásia': 'LKA CHN KOR IND QAT MYS VNM PAK PHL IRN ISR SAU LBN BGD TUR JOR ARE JPN THA IDN SGP TWN IRQ KWT OMN',
 'Europa': 'ESP GBR DEU ITA CZE PRT NOR FRA FIN SWE AUT POL BEL LVA CHE GRC DNK SRB SVN HUN NLD LTU LUX IRL EST SVK HRV ROU BGR CYP',
 'América do Norte': 'USA CAN MEX',
 'América do Sul': 'BRA ECU COL ARG CHL PER URY VEN BOL PRY',
 'Oceania': 'AUS NZL',
 'África': 'EGY NGA GHA ZAF MAR DZA TUN KEN ETH',
}
MAP = {iso: c for c, s in CONT.items() for iso in s.split()}
ws = openpyxl.load_workbook('articles_final.xlsx', read_only=True).active
iso = {i: r[57] for i, r in enumerate(ws.iter_rows(min_row=2, values_only=True), start=2)}
est = sorted({int(r['estudo']) for r in csv.DictReader(open('metanalise/dados_metanalise.csv', encoding='utf-8'))})
with open('metanalise/f69_regiao.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f); w.writerow(['estudo', 'pais_iso3', 'continente'])
    for e in est:
        p = iso.get(e); c = MAP.get(p)
        assert c, (e, p)
        w.writerow([e, p, c])
print('ok', len(est))
