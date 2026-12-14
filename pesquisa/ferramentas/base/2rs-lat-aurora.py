"""Pedro de Riga, Aurora (Bíblia versificada, c. 1170), «Recapitulatio utriusque Testamenti» (fragmentos, ed. Migne), versos sobre 2 Reis.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2rs-lat-aurora.py

Texto 11794 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.PeDeRiA.FrExAu; só fragmentos; o «Liber IV Regum» inteiro da Aurora NÃO está no Corpus).
Na «Recapitulatio» (XVIII), seções «Sine Q.» (Elias e Eliseu) e «Sine R.» há dísticos sobre 2 Rs: o carro de fogo (2,11), o calvo e os ursos (2,23-24), o bastão de Giezi (4,29-31), Naamã (5), Ozias leproso (15,5), Ezequias (20), Josias e a Páscoa (23) e Sedecias cego (25,7).
Corte por posição dos versos (aproximado, ±2 versos).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2reis_comum as C

URL = 'https://mlat.uzh.ch/browser/cps_2.PeDeRiA.FrExAu'
GRUPO = 'lat-aurora'
L = C.cc_linhas(11794)
rec = next(i for i, l in enumerate(L) if re.match(r'^\s+XVIII\.--RECAPITULATIO', l))
def pos(txt, de=rec):
    return next(i for i in range(de, len(L)) if txt in L[i])
sq = pos('Sine Q.')
p_carro = pos('Igneus Heliam rapit', sq)
p_viuva = pos('Hospes inops mulier', sq)
p_calvo = pos('Ascendat calvus', p_viuva)
p_baculo = pos('Das famulo baculum', p_calvo)
sr = pos('Sine R.', p_baculo)
p_naaman = pos('Totus fit Naaman', sr)
p_ozias = pos('Peccans Ozias', p_naaman)
p_ezeq = pos('His Ezechias', p_ozias)
p_josias = pos('Josias sanctum pascha', p_ezeq)
p_sedec = pos('Fit Sedechias caecus', p_josias)
p_esaias = pos('Sanctus Esaias', p_sedec)
cortes = {2: [(p_carro, p_viuva), (p_calvo, p_baculo)], 4: [(p_baculo, sr)], 5: [(p_naaman, p_ozias)], 15: [(p_ozias, p_ezeq)], 20: [(p_ezeq, p_josias)], 23: [(p_josias, p_sedec)], 25: [(p_sedec, p_esaias)]}
desc = {2: 'os versos sobre o carro de fogo de Elias e o calvo e os ursos (2,11 e 2,23-24)', 4: 'os versos sobre o bastão de Eliseu e o filho da sunamita (4,29-31)', 5: 'os versos sobre Naamã lavado no Jordão',
        15: 'os versos sobre Ozias (Azarias) leproso', 20: 'os versos sobre Ezequias e os quinze anos a mais', 23: 'os versos sobre Josias e a Páscoa', 25: 'os versos sobre Sedecias cego e levado ao inimigo'}
for cap in C.CAPS:
    if cap not in cortes:
        C.ausente(cap, GRUPO, f'Pedro de Riga, Aurora (fragmentos do Corpus): nenhum verso sobre 2 Rs {cap}.')
        continue
    corpo = re.sub(r'\n{2,}', '\n', '\n[…]\n'.join('\n'.join(C.cortar(L, a, b)) if not isinstance(C.cortar(L, a, b), str) else C.cortar(L, a, b) for a, b in cortes[cap]))
    campos = {
        'Autor': 'Pedro de Riga (†1209)',
        'Obra': 'Aurora (Bíblia versificada), fragmentos, «Recapitulatio utriusque Testamenti»',
        'Passagem': f'2 Rs {cap} ({desc[cap]})',
        'Edição': 'Migne, Aurora (fragmentos): ' + C.edicao_pl(0, corpo).replace('PL 0, ', 'col. ') + ' do volume dos fragmentos (conferir o volume na fonte)',
        'Fonte': URL,
        'Cobre': 'só ' + desc[cap] + ' da «Recapitulatio»; aproximado (±2 versos)',
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(cap, 'pedro-de-riga-aurora-recapitulatio', 'Pedro de Riga, Aurora, Recapitulatio (versos sobre 2 Reis)', campos, corpo,
             'Versos dísticos (elegíacos) que resumem a leitura alegórica. O Corpus só tem fragmentos da Aurora; os versos completos de 2 Rs estão na edição de Beichner (1965), não no domínio público online.')
    print('2 Rs', cap, corpo.count('\n') + 1, 'linhas')
C.pista(1, GRUPO, 'Pedro de Riga, Aurora, o «Liber IV Regum» inteiro em versos: não está no Corpus Corporum (só fragmentos); procurar a edição Beichner (1965) ou impressos antigos da Aurora no archive.org')
C.gravar_extras(GRUPO)
C.finalizar()
