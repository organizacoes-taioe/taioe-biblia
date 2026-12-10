"""Pedro de Riga, Aurora (Bíblia em versos, c. 1170), «VII.--EX LIBRO RUTH» (Fragmenta ex Aurora, col. 24–25), por capítulo de Rute.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/rt-lat-aurora.py

Texto 11794 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.PeDeRiA.FrExAu; só fragmentos, ed. Migne; o volume da PL NÃO está no texto do Corpus: conferir). Os 80 versos
de Rute versificam Isidoro (In Ruth) com a alegoria da Igreja das nações e do Batista. Corte por assunto: Rt 1 (versos até «Intrat cum Noemi Ruth terram»), Rt 2 (Booz e os ceifeiros,
dois grupos de versos), Rt 4 (o parente que cede, os dez anciãos, Obed); nada sobre Rt 3. Aproximado: as linhas do Corpus alternam verso e linha em branco.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _rute_comum as C

URL = 'https://mlat.uzh.ch/browser/cps_2.PeDeRiA.FrExAu'
GRUPO = 'lat-aurora'
L = C.cc_linhas(11794)
a = next(i for i, l in enumerate(L) if re.match(r'^\s+VII\.--EX LIBRO RUTH', l))
b = next(i for i, l in enumerate(L) if i > a and re.match(r'^\s+VIII\.--EX LIBRO JUDITH', l))
def pos(txt):
    return next(i for i in range(a, b) if txt in L[i])
i2 = pos('Cum nova coeperunt hordea')   # Rt 1,22 → 2,1
i4 = pos('Est ibi dispositum propter sua fata')  # o parente (Rt 4)
i2b = pos('Iste Booth: Dominus vobiscum')
i4b = pos('Laude favente decem')
faixas = {1: [(a, i2)], 2: [(i2, i4), (i2b, i4b)], 4: [(i4, i2b), (i4b, b)]}
for cap, fs in faixas.items():
    corpo = '\n\n[…]\n\n'.join(C.cortar(L, x, y) for x, y in fs)
    corpo = re.sub(r'\n{3,}', '\n\n', corpo)
    campos = {
        'Autor': 'Pedro de Riga (†1209)',
        'Obra': 'Aurora (Bíblia versificada), fragmentos, «Ex libro Ruth»',
        'Passagem': f'Rt {cap}',
        'Edição': 'Migne (PL; volume a conferir), col. 24–25 dos «Fragmenta ex Aurora»',
        'Fonte': URL,
        'Cobre': 'os versos sobre este capítulo (corte por assunto, aproximado; os versos de Rt 2 e Rt 4 se alternam no poema)',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = 'Poema (dísticos elegíacos), não comentário: recontagem versificada de Rute com a alegoria de Isidoro (Ruth = a Igreja das nações; o parente que se descalça = o Batista; os dez anciãos = o iota de Jesus).'
    C.gravar(cap, 'pedro-de-riga-aurora-ruth', 'Pedro de Riga, Aurora, «Ex libro Ruth»', campos, corpo, nota)
    print(f'Rt {cap}: {corpo.count(chr(10))} linhas')
C.ausente(3, GRUPO, 'Pedro de Riga, Aurora, «Ex libro Ruth»: sem versos sobre Rt 3 (a eira e os seis medidas); o poema salta de Rt 2 para o parente (Rt 4).')
C.gravar_extras(GRUPO)
C.finalizar()
