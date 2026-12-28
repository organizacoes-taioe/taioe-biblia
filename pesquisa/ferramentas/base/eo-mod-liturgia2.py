"""Liturgia que o eo-mod-igreja.py não vê: comuns, defuntos, santoral, rituais e votivas (Lecionário, tabelas de Felix Just)
e os comuns do Ofício antigo (Divinum Officium, horas/Latin/Commune).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/eo-mod-liturgia2.py

Precisa de cache/sabedoria/modernos/liturgia/{2002USL-*,1998USL-Solemnities}.htm e cache/eclesiastico/modernos/liturgia/do_C*.txt
(github.com/DivinumOfficium/divinum-officium, web/www/horas/Latin/Commune/).
"""
import collections, glob, html, importlib.util, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import _eclesiastico_comum as C
_sp = importlib.util.spec_from_file_location('M', os.path.join(AQUI, 'eo-mod-comum.py'))
M = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(M)
reg = collections.defaultdict(list)
for f in sorted(glob.glob(os.path.join(C.RAIZ, 'cache', 'sabedoria', 'modernos', 'liturgia', '*.htm'))):
    nome = os.path.basename(f)[:-4]
    for r in re.findall(r'(?is)<tr[^>]*>(.*?)</tr>', C.ler(f)):
        s = ' | '.join(x for x in (' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', x)).split()) for x in re.findall(r'(?is)<t[dh][^>]*>(.*?)</t[dh]>', r)) if x)
        for c in {int(x) for x in re.findall(r'\bSir(?:ach)?\.?\s*(\d+):', s)}:
            reg[c].append(f'**{nome}** (catholic-resources.org/Lectionary/{nome}.htm): {s[:450]}')
NOMES = {'C1': 'Apóstolos', 'C2': 'um mártir (pontífice)', 'C2a': 'um mártir não pontífice', 'C3': 'vários mártires', 'C4': 'confessor pontífice', 'C4a': 'doutores', 'C5': 'confessor não pontífice', 'C6': 'virgens', 'C7': 'santas não virgens',
         'C8': 'dedicação de igreja', 'C9': 'defuntos', 'C10': 'Nossa Senhora no sábado', 'C11': 'festas de Nossa Senhora', 'C12': 'Ofício parvo de Nossa Senhora'}
for f in sorted(glob.glob(os.path.join(C.CACHE, 'modernos', 'liturgia', 'do_C*.txt'))):
    n = os.path.basename(f)[3:-4]
    sec, vistos = '', set()
    L = C.ler(f).split('\n')
    for i, l in enumerate(L):
        if l.startswith('['):
            sec = l.strip()
        m = re.match(r'!(?:Eccli|Sir)\.? (\d+):\s*(.*)', l)
        if m and (m.group(1), m.group(2)) not in vistos:
            vistos.add((m.group(1), m.group(2)))
            inc = next((x for x in L[i + 1:i + 3] if x.strip() and not x.startswith(('!', '['))), '')
            inc = re.sub(r'^(v\.|[RV]\.[a-z]*\.?|\d+)\s*', '', inc)[:160]
            reg[int(m.group(1))].append(f'**Ofício antigo (Divinum Officium), comum de {NOMES.get(n.rstrip("bc") if n not in NOMES else n, n)}** ({n} {sec}): Eccli {m.group(1)},{m.group(2).strip()} «{inc}»')
for c in sorted(reg):
    C.gravar(c, 'liturgia-comuns', f'Liturgia: Eclesiástico {c} nos comuns, santos, defuntos, rituais e no Ofício antigo',
             {'Autor': 'Liturgia da Igreja', 'Obra': 'Lecionário (comuns, defuntos, santoral, rituais, votivas); comuns do Ofício antigo', 'Passagem': f'Eclo {c}; {len(reg[c])} indicação(ões)', 'Edição': 'tabelas de Felix Just, S.J.; Divinum Officium',
              'Fonte': 'https://catholic-resources.org/Lectionary/ ; https://github.com/DivinumOfficium/divinum-officium/tree/master/web/www/horas/Latin/Commune', 'Cobre': 'indicações de uso (não o texto inteiro)', 'Oriental': 'não', 'Língua': 'en / la'},
             '\n\n'.join(dict.fromkeys(reg[c])), uso='só base litúrgica')
C.finalizar()
M.registrar('eo-mod-liturgia2', 'Liturgia: comuns, defuntos, santoral, Ofício antigo', sorted(reg), 'lecionário nas tabelas; comuns do Ofício antigo (Divinum Officium); o Missal antigo próprio (epístolas e graduais) não foi visto')
print({c: len(reg[c]) for c in sorted(reg)})
