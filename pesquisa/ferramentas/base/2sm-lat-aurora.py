"""Pedro de Riga, Aurora (Bíblia versificada, c. 1170), «Recapitulatio utriusque Testamenti» (fragmentos, ed. Migne), versos sobre II Samuel.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2sm-lat-aurora.py

Texto 11794 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.PeDeRiA.FrExAu; só fragmentos; o Livro de Samuel inteiro da Aurora NÃO está no Corpus).
Na «Recapitulatio» (XVIII, letra P) só há 4 dísticos sobre II Samuel: Betsabeia nua que agrada ao rei, Urias (2 Sm 11). Nada mais (o «Sine P.» seguinte já é Salomão).
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2samuel_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), '2sm-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)

URL = 'https://mlat.uzh.ch/browser/cps_2.PeDeRiA.FrExAu'
GRUPO = 'lat-aurora'
L = C.cc_linhas(11794)
rec = next(i for i, l in enumerate(L) if re.match(r'^\s+XVIII\.--RECAPITULATIO', l))
def pos(txt, de=rec):
    return next(i for i in range(de, len(L)) if txt in L[i])
bers = pos('Bersabee nuda regi placuit')
geth = pos('Getheum David exstinguit')
cortes = {11: [(bers, geth)]}
for cap in C.CAPS:
    if cap not in cortes:
        C.ausente(cap, GRUPO, f'Pedro de Riga, Aurora (fragmentos do Corpus): nenhum verso sobre 2 Sm {cap}.')
        continue
    corpo = re.sub(r'\n{2,}', '\n', '\n'.join(C.cortar(L, a, b) for a, b in cortes[cap]))
    campos = {
        'Autor': 'Pedro de Riga (†1209)',
        'Obra': 'Aurora (Bíblia versificada), fragmentos, «Recapitulatio utriusque Testamenti»',
        'Passagem': '2 Sm 11 (Betsabeia e Urias, 11,2-17; ligados a Cristo e à Lei)',
        'Edição': 'Migne, Aurora (fragmentos): ' + C.edicao_pl(0, corpo).replace('PL 0, ', 'col. ') + ' do volume dos fragmentos (conferir o volume na fonte)',
        'Fonte': URL,
        'Cobre': 'só os versos da «Recapitulatio» sobre este ponto do capítulo',
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(cap, 'pedro-de-riga-aurora-recapitulatio', 'Pedro de Riga, Aurora, Recapitulatio (versos sobre II Samuel)', campos, corpo,
             'Versos dísticos (elegíacos) que resumem a leitura alegórica. O Corpus só tem fragmentos da Aurora; os versos completos de 2 Sm estão na edição de Beichner (1965), não no domínio público online.')
    print('2 Sm', cap, corpo.count('\n') + 1, 'linhas')
C.pista(11, GRUPO, 'Pedro de Riga, Aurora, o «Liber secundus Regum» inteiro em versos: não está no Corpus Corporum (só fragmentos); procurar a edição Beichner (1965) ou impressos antigos da Aurora no archive.org')
C.gravar_extras(GRUPO)
C.finalizar()
