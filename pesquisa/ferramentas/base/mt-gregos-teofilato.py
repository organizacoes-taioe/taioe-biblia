"""Teofilato, Enarratio in Evangelium Matthaei: texto grego da edição Humphrey (Londres 1854), OCR do archive.org,
só as linhas gregas (a tradução latina e as notas saem). Uso: python3 -I -X utf8 pesquisa/ferramentas/base/mt-gregos-teofilato.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _mateus_comum as C
G = importlib.import_module('mt-gregos-comum')

L = C.ler(os.path.join(C.CACHE, 'theophylact-humphrey.txt')).split('\n')
NUM = {606: 1, 1677: 2, 3311: 4, 3918: 5, 5183: 6, 5955: 7, 6453: 8, 7104: 9, 7862: 10, 9588: 12, 10848: 13, 12243: 14, 13064: 15,
       13942: 16, 14744: 17, 15697: 18, 17521: 20, 18165: 21, 19345: 22, 20317: 23, 21300: 24, 22452: 25, 23340: 26, 25066: 27, 26535: 28}
ini = {c: l - 1 for l, c in NUM.items()}


# cabeçalhos que o OCR estragou, achados à mão (linha do arquivo): cap. 3 («κεφ. γ.»), 11 (pelo lema de 11,1) e 19
ini.update({3: 2633, 11: 8746, 19: 16599})
fim = next((i for i in range(26600, len(L)) if re.match(r'\s*(INDEX|INDICES)\b', L[i])), len(L))
ordem = sorted(ini, key=ini.get)
assert ordem == sorted(ordem), ordem


def grego(seg):
    out = []
    for l in seg:
        g = len(re.findall(r'[α-ωἀ-ῼά-ώ]', l.lower()))
        la = len(re.findall(r'[a-zA-Z]', l))
        if g > 3 and g > 2 * la:
            out.append(l.strip())
        elif False:
            out.append('')
    return '\n'.join(out).strip()


prob = []
for n, c in enumerate(ordem):
    corpo = grego(L[ini[c]:ini[ordem[n + 1]] if n + 1 < len(ordem) else fim])
    d = G.dominante(c, corpo)
    if d is None:
        prob.append(f'{c} sem medida ({len(corpo)} car.)')
    elif d is not True:
        prob.append(f'{c}: mede mais {d[0]} ({d[1]}×{d[2]})')
    C.gravar(c, 'teofilato-enarratio-in-matthaeum', 'Teofilato de Ocrida, Enarratio in Evangelium Matthaei',
             G.campos('Teofilato, arcebispo de Ocrida (c. 1050–c. 1126)', 'Ἑρμηνεία εἰς τὸ κατὰ Ματθαῖον Εὐαγγέλιον', f'Mt {c}',
                      'ed. W. G. Humphrey, Londres, 1854 (= PG 123)', 'https://archive.org/details/theophylaktouher00hump', 'o capítulo inteiro, só o grego'),
             corpo, 'OCR grego não revisto (acentos errados com frequência); a tradução latina e as notas foram tiradas por script (pode faltar linha curta ou sobrar nota).')
C.finalizar()
G.registrar('mt-gregos-teofilato.py', 'Teofilato, Enarratio in Matthaeum', ordem, len(ordem), '; '.join(prob))
print(prob, {c: ini[c] for c in ordem}, fim)
