"""Teresa (Caminho, 27–42: o Pai-Nosso), Bossuet (Méditations: o Sermão da Montanha) e pistas do De consensu de Agostinho.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/mt-mod-inteiros.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _mateus_comum as C
M = importlib.import_module('mt-mod-comum')
CA = os.path.join(C.RAIZ, 'cache')

L = C.ler(os.path.join(CA, 'numeros20-modernos', 'teresa', "'Avila,_Camino_de_Per.txt")).split('\n')
a = [i for i, l in enumerate(L) if re.match(r'^\s*CAPÍTULO 27\.', l)][-1]
corpo = '\n'.join(L[a:]).strip()
C.gravar(6, 'teresa-caminho-pai-nosso', 'Santa Teresa de Jesus: Caminho de perfeição, caps. 27–42 (o Pai-Nosso petição por petição)',
         {'Autor': 'Santa Teresa de Jesus (1515–1582)', 'Obra': 'Camino de perfección, caps. 27–42', 'Passagem': 'Mt 6,9-13', 'Edição': 'texto espanhol digital',
          'Fonte': 'https://documentacatholicaomnia.eu/03d/ (Santa Teresa, ES)', 'Cobre': 'os capítulos sobre o Pai-Nosso, inteiros (até o fim do arquivo)', 'Oriental': 'não', 'Língua': 'es'}, corpo)

p = C.baixar('https://archive.org/download/mditationssurl12boss/mditationssurl12boss_djvu.txt', 'bossuet_meditations_djvu.txt')
L = C.ler(p).split('\n')
ix = [i for i in range(270, 3858) if re.match(r'^\s*(PREMIER|[IVXL][IVXLePYK0-9T]*[eP°K]?)\s+JOUR\b', L[i])]
assert len(ix) == 44, len(ix)
for cap, d1, d2, rot in ((5, 1, 17, 'dias 1–17'), (6, 18, 33, 'dias 18–33'), (7, 34, 44, 'dias 34–44')):
    fim = ix[d2] if d2 < 44 else 3858
    ini = 270 if d1 == 1 else ix[d1 - 1]
    C.gravar(cap, 'bossuet-meditacoes-sermao-da-montanha', f'Bossuet: Méditations sur l’Évangile, o Sermão da Montanha (Mt {cap})',
             {'Autor': 'Jacques-Bénigne Bossuet (1627–1704; não é santo)', 'Obra': f'Méditations sur l’Évangile, Sermon de Notre Seigneur sur la montagne, {rot}', 'Passagem': f'Mt {cap}',
              'Edição': 'Paris, 1839 (OCR)', 'Fonte': 'https://archive.org/details/mditationssurl12boss', 'Cobre': rot + ' inteiros', 'Oriental': 'não', 'Língua': 'fr'},
             '\n'.join(L[ini:fim]), nota='OCR não corrigido.')
for cap in (21, 22, 23, 24, 25):
    C.pista(cap, 'mod-outros', f'Bossuet, Méditations sur l’Évangile, «La dernière semaine du Sauveur» (comenta Mt {cap}): https://archive.org/details/mditationssurl12boss (no cache: mateus/bossuet_meditations_djvu.txt, a partir da linha 3858)')

# De consensu Evangelistarum: pista por capítulo da obra
L = C.cc_linhas(7304)
heads, liv = [], ''
for i, l in enumerate(L):
    m = re.search(r'\bLIBER (PRIMUS|SECUNDUS|TERTIUS|QUARTUS)\b', l)
    if m:
        liv = {'PRIMUS': 'I', 'SECUNDUS': 'II', 'TERTIUS': 'III', 'QUARTUS': 'IV'}[m.group(1)]
    m = re.search(r'\bCAPUT (PRIMUM|[IVXL]+)\b', l)
    if m:
        heads.append((i, liv, 'I' if m.group(1) == 'PRIMUM' else m.group(1)))
n = 0
por = {}
for k, (i, liv, cap_o) in enumerate(heads):
    if liv == 'I':
        continue
    j = heads[k + 1][0] if k + 1 < len(heads) else len(L)
    pts = C.cap_vg(' '.join(L[i:j]), palavras=None)
    if not pts:
        continue
    melhor = max(pts, key=pts.get)
    if pts[melhor] >= 6:
        tit = re.sub(r'\s+', ' ', ' '.join(L[i:i + 6]))[:110]
        col = C.ultima_col(L, i)
        por.setdefault(melhor, []).append(f'{liv}, {cap_o} (col. {col})')
for cap, xs in por.items():
    C.pista(cap, 'mod-consensu', f'Agostinho, De consensu Evangelistarum (PL 34; cc 7304), concordância da perícope (capítulo da obra medido pelo texto citado): ' + '; '.join(xs))
    n += len(xs)
C.pista(6, 'mod-outros', 'Antônio de Pádua (Sermones dominicales) e Boaventura (sobre Mateus e o Pai-Nosso): textos não estão no cache; não cortados.')
C.pista(1, 'mod-outros', 'Lourenço de Bríndisi (sermões sobre os Evangelhos, Opera omnia): no cache só o Mariale (ezequiel/brindisi_mariale_djvu.txt), não cortado.')
C.gravar_extras('mod-outros'); C._extras = {k: v for k, v in C._extras.items() if k[2] == 'mod-consensu'}
C.gravar_extras('mod-consensu')
C.finalizar()
M.registrar('mt-mod-inteiros.py', f'Teresa (6), Bossuet Méditations (5–7), De consensu ({n} pistas)', [5, 6, 7], 'Bossuet: OCR; dias repartidos por capítulo pelo título', 4)
print(len(heads), n)
