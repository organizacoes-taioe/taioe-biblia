"""Provérbios, grupo gregos: Evágrio Pôntico (condenado em 553): SÓ PISTA, não vai ao site.
  - Scholia in Proverbia (ed. Géhin, SC 340; texto digital «N cap, v.x lema»): cortado pelos números «cap, v» do próprio texto.
  - Expositio in Proverbia Salomonis (Σχόλια εἰς τὰς παροιμίας, PG 17, 156–? / Tischendorf; mesmo material, em outra tradição): pela LXX (DP).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pv-gregos-evagrio.py"""
import os, sys, re, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _proverbios_comum as C
_s = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pv-gregos-comum.py'))
G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)
USO = 'só pista (Evágrio Pôntico, condenado em 553; não vai ao site)'
AUT = 'Evágrio Pôntico (345–399; condenado em 553)'
problemas, caps_tot = [], []
t, u = G.texto('Evagrius Ponticus_PG 40', 'Scholia in Proverbia.pdf', 'evag-Scholia-in-Proverbia.pdf')
if t:
    ls = '\n'.join(G.limpo(t))
    ms = list(re.finditer(r'(?:(?<=\s)|^)(\d{1,3})\s+(\d{1,2}),\s*(\d{1,2})(?:\.\d+)?(?=\s)', ls))
    marc, ult_n, ult_c = [], 0, 1
    for m in ms:
        n, c = int(m.group(1)), int(m.group(2))
        if n <= ult_n or c > 31 or n > ult_n + 40 or (c <= 24 and ult_n >= 299):  # a LXX põe 30,1-14 e 24,23-34 etc. fora de ordem; os capítulos da edição já são os hebraicos
            continue
        marc.append((m.start(), c)); ult_n, ult_c = n, c
    por = {}
    for i, (pos, c) in enumerate(marc):
        a = 0 if i == 0 else pos
        b = marc[i + 1][0] if i + 1 < len(marc) else len(ls)
        por.setdefault(c, []).append(ls[a:b].strip())
    G.conferir_caps(por, 'evag-scholia')
    caps = G.gravar_por_cap('evagrio-scholia-prov', 'Evágrio Pôntico, Scholia in Proverbia (só pista)', por,
        lambda c: G.campos(AUT, 'Scholia in Proverbia (Σχόλια εἰς τὰς Παροιμίας)', f'Pr {c} (pelos números «cap, v» da edição)', 'ed. Géhin, SC 340 (1987); texto digital da PG 17', u, 'escólios ao capítulo'),
        nota='Só pista: Evágrio foi condenado em 553. Os escólios entram na tradição sob o nome de Orígenes (PG 17); cortado pelos números «cap, v» da edição (LXX).', uso=USO)
    print('scholia', caps); caps_tot += caps
else:
    problemas.append('Scholia não obtido')
t, u = G.texto('Evagrius Ponticus_PG 40', 'Expositio in Proverbia Salomonis.pdf', 'evag-Expositio-in-Proverbia-Salomonis.pdf')
if t:
    blocos = G.partir(t, 1400)
    cap_b, S = G.dp_lxx(blocos)
    por = G.agrupar(blocos, cap_b)
    G.conferir_caps(por, 'evag-expositio')
    caps = G.gravar_por_cap('evagrio-expositio-prov', 'Evágrio (ed. Tischendorf?), Expositio in Proverbia Salomonis (só pista)', por,
        lambda c: G.campos(AUT, 'Expositio in Proverbia Salomonis (Σχόλια εἰς τὰς παροιμίας)', f'Pr {c} (pela LXX)', 'texto digital da PG (tradição de Orígenes/Evágrio)', u, 'escólios ao capítulo'),
        nota='Só pista: o texto traz escólios de Evágrio e de Orígenes misturados; corte aproximado pelos 4-gramas da LXX (blocos de ~1400 caracteres).', uso=USO)
    print('expositio', caps); caps_tot += caps
else:
    problemas.append('Expositio não obtido')
C.gravar_extras('gregos-evagrio'); C.finalizar()
G.registrar('pv-gregos-evagrio', 'Evágrio, Scholia e Expositio in Proverbia (só pista)', caps_tot, len(caps_tot), '; '.join(problemas))
