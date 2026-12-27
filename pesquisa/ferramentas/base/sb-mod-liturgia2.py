"""Liturgia que o sb-mod-igreja.py não vê: comuns, Missas dos defuntos, santoral, rituais e votivas (Lecionário, tabelas de
Felix Just) e o Missal antigo (intróitos do Divinum Officium; o resto de memória, marcado «conferir»).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/sb-mod-liturgia2.py

Precisa de cache/sabedoria/modernos/liturgia/: {2002USL-*,1998USL-Solemnities}.htm (catholic-resources.org/Lectionary/) e
do_Tempora_{Pasc7-0,Nat1-0}.txt (github.com/DivinumOfficium/divinum-officium, web/www/missa/Latin/).
"""
import collections, glob, html, importlib.util, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import _sabedoria_comum as C
_sp = importlib.util.spec_from_file_location('M', os.path.join(AQUI, 'sb-mod-comum.py'))
M = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(M)
D = os.path.join(C.CACHE, 'modernos', 'liturgia')
reg = collections.defaultdict(list)
for f in sorted(glob.glob(os.path.join(D, '*.htm'))):
    nome = os.path.basename(f)[:-4]
    for r in re.findall(r'(?is)<tr[^>]*>(.*?)</tr>', C.ler(f)):
        s = ' | '.join(x for x in (' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', x)).split()) for x in re.findall(r'(?is)<t[dh][^>]*>(.*?)</t[dh]>', r)) if x)
        for c in {int(x) for x in re.findall(r'\bWis(?:dom)?\s*(\d+):', s)}:
            reg[c].append(f'**{nome}** (catholic-resources.org/Lectionary/{nome}.htm): {s[:450]}')
for arq, rot in (('do_Tempora_Pasc7-0.txt', 'Missal antigo, domingo de Pentecostes, intróito'), ('do_Tempora_Nat1-0.txt', 'Missal antigo, domingo na oitava do Natal, intróito')):
    t = C.ler(os.path.join(D, arq))
    m = re.search(r'\[Introitus\]\n!Sap (\d+):([\d-]+)\.?\n(v\.[^\n]*)', t)
    reg[int(m.group(1))].append(f'**{rot}** (Divinum Officium, {arq[3:-4].replace("_", "/")}): Sap {m.group(1)},{m.group(2)}. {m.group(3)[3:]}')
MEM = {18: ['Missa atual, 2.º domingo depois do Natal, antífona de entrada «Dum medium silentium» (Sb 18,14-15). De memória: conferir.'],
       1: ['Missa atual, Pentecostes, antífona de entrada «Spiritus Domini replevit orbem terrarum» (Sb 1,7). De memória: conferir.'],
       3: ['Missal antigo, ofertório «Iustorum animae in manu Dei sunt» (Todos os Santos e comum de mártires; Sb 3,1-3); epístola «Iustorum animae» (Sb 3,1-8) no comum de vários mártires. De memória: conferir.'],
       5: ['Missal antigo, epístola «Stabunt iusti in magna constantia» (Sb 5,1-5): SS. Filipe e Tiago e mártires no tempo pascal; Sb 5,16-20 («Iusti autem in perpetuum vivent») no comum de vários mártires. De memória: conferir.'],
       10: ['Missal antigo, epístola «Iustum deduxit Dominus per vias rectas» (Sb 10,10-14) num comum de confessor/mártir; «Reddidit Deus mercedem laborum sanctorum suorum» (Sb 10,17-20) no comum de vários mártires. De memória: conferir.'],
       9: ['Liturgia das Horas, Laudes do sábado da 3.ª semana: cântico Sb 9,1-6.9-11 (ver a audiência de João Paulo II de 29-1-2003).'],
       16: ['Ofício de Corpus Christi (atribuído a Santo Tomás): antífona do Magnificat e versículo «Panem de caelo praestitisti eis / Omne delectamentum in se habentem» (Sb 16,20). De memória: conferir.']}
for c, l in MEM.items():
    reg[c] += [f'**(memória)** {x}' for x in l]
for c in sorted(reg):
    C.gravar(c, 'liturgia-comuns', f'Liturgia: Sabedoria {c} nos comuns, defuntos, santos, rituais e Missal antigo',
             {'Autor': 'Liturgia da Igreja', 'Obra': 'Lecionário (comuns, defuntos, santoral, rituais), Missal antigo, Ofício', 'Passagem': f'Sb {c}; {len(reg[c])} indicação(ões)', 'Edição': 'tabelas de Felix Just, S.J.; Divinum Officium',
              'Fonte': 'https://catholic-resources.org/Lectionary/ ; https://github.com/DivinumOfficium/divinum-officium', 'Cobre': 'indicações de uso (não o texto inteiro); o marcado «memória» é a conferir', 'Oriental': 'não', 'Língua': 'en / la'},
             '\n\n'.join(dict.fromkeys(reg[c])), uso='só base litúrgica')
C.finalizar()
M.registrar('sb-mod-liturgia2', 'Liturgia: comuns, defuntos, santoral, Missal antigo', sorted(reg), 'lecionário conferido nas tabelas; Missal antigo só os 2 intróitos conferidos, o resto de memória (conferir)')
print({c: len(reg[c]) for c in sorted(reg)})
