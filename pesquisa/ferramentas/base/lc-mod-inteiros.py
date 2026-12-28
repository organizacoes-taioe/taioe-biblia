"""Bossuet (Élévations: a infância e o Batista), Bríndisi (Mariale: Missus est e Magnificat), Teresinha/Dives (pistas).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/lc-mod-inteiros.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _lucas_comum as C
M = importlib.import_module('lc-mod-comum')

L = C.ler(C.baixar('https://archive.org/download/elvationssurle00boss/elvationssurle00boss_djvu.txt', 'bossuet_elevations_djvu.txt')).split('\n')
assert 'SEMAINE' in L[8324] and 'SEMAINE' in L[15167], 'linhas mudaram'
for cap, faixas, rot in ((1, [(8325, 11332)], 'semanas XI–XV (Zacarias, a Anunciação, a Visitação, o nascimento do Batista)'),
                         (2, [(11333, 12119), (12801, 14160), (14501, 15167)], 'semanas XVI, XVIII e XX (o Natal, a Apresentação, a vida oculta)'),
                         (3, [(15168, 17105)], 'semanas XXI–XXV (a pregação de João Batista e o batismo)')):
    C.gravar(cap, 'bossuet-elevacoes', f'Bossuet: Élévations sur les mystères, {rot}',
             {'Autor': 'Jacques-Bénigne Bossuet (1627–1704; não é santo)', 'Obra': 'Élévations sur les mystères, ' + rot, 'Passagem': f'Lc {cap}', 'Edição': 'Paris, 1906 (OCR)',
              'Fonte': 'https://archive.org/details/elvationssurle00boss', 'Cobre': 'as semanas inteiras', 'Oriental': 'não', 'Língua': 'fr'},
             '\n\n'.join('\n'.join(L[a - 1:b]) for a, b in faixas), nota='OCR não corrigido. Limites pelos títulos das semanas.')
B = C.ler(os.path.join(C.RAIZ, 'cache', 'ezequiel', 'brindisi_mariale_djvu.txt')).split('\n')
for cap, faixas, rot in ((1, [(5702, 6846), (9688, 10472), (15568, 18133), (33214, 34545)], 'sobre o «Missus est», a Saudação angélica, o Magnificat e a Visitação'),
                         (2, [(30601, 33213)], 'sobre a Purificação (Lc 2,22-38)')):
    C.gravar(cap, 'brindisi-mariale', f'São Lourenço de Bríndisi: Mariale, {rot}',
             {'Autor': 'São Lourenço de Bríndisi (1559–1619)', 'Obra': 'Mariale', 'Passagem': f'Lc {cap}', 'Edição': 'Opera omnia, vol. I (OCR)', 'Fonte': 'archive.org (cache ezequiel/brindisi_mariale_djvu.txt; ver pesquisa/fontes/ezequiel.md)',
              'Cobre': 'as seções inteiras', 'Oriental': 'não', 'Língua': 'latim'}, '\n\n'.join('\n'.join(B[a - 1:b]) for a, b in faixas), nota='OCR não corrigido; limites pelos títulos correntes: aproximados.')
C.pista(2, 'mod-outros', 'Bossuet, Élévations, semanas XVII (circuncisão, magos) e XIX (fuga para o Egito), sobretudo Mt 2: não cortadas; https://archive.org/details/elvationssurle00boss')
C.pista(1, 'mod-outros', 'Lourenço de Bríndisi, Mariale: cortadas só as seções sobre o Missus est, a Saudação, o Magnificat e a Visitação. Antônio de Pádua, Boaventura (sermões), Pedro Damião e Guerrico: sem os sermões no cache; não cortados.')
C.pista(1, 'mod-outros', 'São Luís Maria de Montfort e Santo Afonso (Glorie di Maria) sobre Lc 1–2: ver montfort-passagens e afonso-ocr-passagens (só onde há sigla).')
C.gravar_extras('mod-outros')
C.finalizar()
M.registrar('lc-mod-inteiros.py', 'Bossuet, Élévations (1–3); Bríndisi, Mariale (1–2)', [1, 2, 3], 'OCR; limites pelos títulos', 5)
