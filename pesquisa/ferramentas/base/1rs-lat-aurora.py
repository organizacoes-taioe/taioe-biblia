"""Pedro de Riga, Aurora (Bíblia versificada, c. 1170), «Recapitulatio utriusque Testamenti» (fragmentos, ed. Migne), versos sobre 1 Reis.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1rs-lat-aurora.py

Texto 11794 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.PeDeRiA.FrExAu; só fragmentos; o «Liber III Regum» inteiro da Aurora NÃO está no Corpus).
Na «Recapitulatio» (XVIII), seção «Sine P.» (Salomão) e começo do «Sine Q.» (Elias) há dísticos sobre 1 Rs: a sabedoria (5,13), o templo sem martelo (6), o trono de marfim (10,18), a divisão do reino (12) e Elias e a viúva de Sarepta (17).
Corte por posição dos versos (aproximado, ±2 versos).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1reis_comum as C

URL = 'https://mlat.uzh.ch/browser/cps_2.PeDeRiA.FrExAu'
GRUPO = 'lat-aurora'
L = C.cc_linhas(11794)
rec = next(i for i, l in enumerate(L) if re.match(r'^\s+XVIII\.--RECAPITULATIO', l))
def pos(txt, de=rec):
    return next(i for i in range(de, len(L)) if txt in L[i])
sp = pos('Sine P.')
p0 = pos('Trans hominem Salomon', sp)
p_templo = pos('Dignam laude domum', p0)
p_nat = pos('Naturas hominum', p0)
p_trono = pos('Fit thronus ex ebore', p0)
p_div = pos('Sub Roboam, sub Jeroboam', p0)
sq = pos('Sine Q.', p0)
q_widow = pos('Hospes inops mulier', sq)
q_calv = pos('Ascendat calvus', q_widow)
cortes = {3: [(p0, p_templo)], 5: [(p_nat, p_trono)], 6: [(p_templo, p_nat)], 8: [(p_templo, p_nat)], 10: [(p_trono, p_div)], 12: [(p_div, sq)], 17: [(q_widow, q_calv)]}
desc = {3: 'o primeiro dístico, sobre Salomão (sabedoria e riquezas)', 5: 'os versos sobre o saber de Salomão (naturezas, estrelas, ventos, gemas)', 6: 'os versos sobre o templo (sem martelo, as pedras vivas)',
        8: 'os versos sobre a dedicação do templo («dedicat ille Deo»)', 10: 'os versos sobre o trono de marfim', 12: 'os versos sobre a divisão do reino (Roboão e Jeroboão)', 17: 'os versos sobre Elias e a viúva (o óleo e a farinha)'}
for cap in C.CAPS:
    if cap not in cortes:
        C.ausente(cap, GRUPO, f'Pedro de Riga, Aurora (fragmentos do Corpus): nenhum verso sobre 1 Rs {cap}.')
        continue
    corpo = re.sub(r'\n{2,}', '\n', '\n'.join(C.cortar(L, a, b) for a, b in cortes[cap]))
    campos = {
        'Autor': 'Pedro de Riga (†1209)',
        'Obra': 'Aurora (Bíblia versificada), fragmentos, «Recapitulatio utriusque Testamenti»',
        'Passagem': f'1 Rs {cap} ({desc[cap]})',
        'Edição': 'Migne, Aurora (fragmentos): ' + C.edicao_pl(0, corpo).replace('PL 0, ', 'col. ') + ' do volume dos fragmentos (conferir o volume na fonte)',
        'Fonte': URL,
        'Cobre': 'só ' + desc[cap] + ' da «Recapitulatio»; aproximado (±2 versos)',
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(cap, 'pedro-de-riga-aurora-recapitulatio', 'Pedro de Riga, Aurora, Recapitulatio (versos sobre 1 Reis)', campos, corpo,
             'Versos dísticos (elegíacos) que resumem a leitura alegórica. O Corpus só tem fragmentos da Aurora; os versos completos de 1 Rs estão na edição de Beichner (1965), não no domínio público online.')
    print('1 Rs', cap, corpo.count('\n') + 1, 'linhas')
C.pista(1, GRUPO, 'Pedro de Riga, Aurora, o «Liber III Regum» inteiro em versos: não está no Corpus Corporum (só fragmentos); procurar a edição Beichner (1965) ou impressos antigos da Aurora no archive.org')
C.gravar_extras(GRUPO)
C.finalizar()
