"""São Gregório Nazianzeno, Oração 2 (Apologeticus de fuga sua, PG 35, 407–514): duas passagens sobre I Samuel (Eli e os filhos; Samuel «sagrado desde as fraldas»).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1sm-gregos-nazianzeno.py

PDF «Apologetica.pdf» da pasta Gregory of Nazianzus_PG 35-38 da «Ψηφιακή Πατρολογία» (khazarzar; domínio fora do ar em 12/2026; cópia do Wayback Machine de 2024; cache
nazianzeno-or2.pdf; fica). Varri o texto por Ἡλεί/Ὀφνί/Σαμουήλ/Ἄννα/Σαούλ/Δαβίδ: só duas passagens tratam de I Sm (as menções a Davi e Samuel em listas são de passagem):
- «Γινώσκω δὲ καὶ Ἡλεὶ τὸν ἱερέα…» (Eli castigado pela maldade dos filhos; 1 Sm 2,12-17.22-25; 3,13) → cap. 2 (e 3);
- «Ἱερὸς καὶ ἐκ σπαργάνων ὁ Σαμουήλ…» (Samuel consagrado desde criança; 1 Sm 1,28; 2,18; 3) → cap. 1 e 2.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1samuel_comum as C
import urllib.parse as up

PASTA = 'Gregory of Nazianzus_PG 35-38'
ARQ = 'Apologetica.pdf'
U = C.khazarzar_url(PASTA, ARQ)
WB = 'http://web.archive.org/web/2024id_/http://khazarzar.skeptik.net/pgm/PG_Migne/' + up.quote(PASTA) + '/' + up.quote(ARQ)
C.baixar(WB, 'nazianzeno-or2.pdf', minimo=1000)
T = '\n'.join(C.pdf_linhas('nazianzeno-or2.pdf'))


def corte(ini, fim):
    a = T.index(ini)
    b = T.index(fim, a) + len(fim)
    cols = re.findall(r'35\.(\d{3})', T[:a])
    return (cols[-1] if cols else '?'), T[a:b]


c1, ELI = corte('Γινώσκω δὲ καὶ Ἡλεὶ τὸν ἱερέα', 'τὸ σεβάσμιον.')
c2, SAM = corte('βαβαὶ τῆς προ εδρίας', 'ῥαββὶ ζητοῦμεν,')
BASE = {'Autor': 'São Gregório Nazianzeno (c. 329–390)', 'Obra': 'Oração 2 (Apologeticus de fuga sua)', 'Fonte': U + ' (domínio fora do ar em 12/2026; cópia do Wayback Machine: ' + WB + ')',
        'Oriental': 'sim', 'Língua': 'grc'}
NOTA = 'Transcrição da «Ψηφιακή Πατρολογία» da PG 35 (domínio público); só a passagem citada, cortada por nós (frase inicial e final). A Or. 2 fala do sacerdócio, e Eli e Samuel entram como exemplos.'
C.gravar(2, 'nazianzeno-or2-eli-e-samuel', 'São Gregório Nazianzeno, Oração 2: Eli e os filhos; Samuel desde as fraldas',
         {**BASE, 'Passagem': '1 Sm 2 (Eli castigado pela maldade dos filhos, 2,12-25; 3,13); Samuel consagrado desde criança (2,18)', 'Edição': f'PG 35, ~{c1}–{int(c1)+1} e ~{c2}',
          'Cobre': 'só duas passagens da oração (Eli e os filhos; «Samuel sagrado desde as fraldas»); o resto da Or. 2 não trata de I Samuel'},
         f'**[Or. 2, Eli e os filhos (PG 35, ~{c1})]**\n\n{ELI}\n\n**[Or. 2, Samuel (PG 35, ~{c2})]**\n\n{SAM}', NOTA)
C.gravar(1, 'nazianzeno-or2-eli-e-samuel', 'São Gregório Nazianzeno, Oração 2: Samuel sagrado desde as fraldas',
         {**BASE, 'Passagem': '1 Sm 1,28 (Samuel dedicado ao Senhor desde criança)', 'Edição': f'PG 35, ~{c2}', 'Cobre': 'só a frase sobre Samuel «sagrado desde as fraldas»; aproximado quanto ao capítulo (1 Sm 1–3)'},
         f'**[Or. 2, Samuel (PG 35, ~{c2})]**\n\n{SAM}', NOTA)
C.pista(3, 'gregos-nazianzeno', 'Gregório Nazianzeno, Or. 2: Eli e seus filhos (1 Sm 3,13): ver 002/base/nazianzeno-or2-eli-e-samuel.md.')
C.gravar_extras('gregos-nazianzeno')
C.finalizar()
