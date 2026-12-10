"""Pedro de Riga, Aurora (Bíblia versificada, c. 1170), «Recapitulatio utriusque Testamenti» (fragmentos, ed. Migne), versos sobre I Samuel, por capítulo.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1sm-lat-aurora.py

Texto 11794 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.PeDeRiA.FrExAu; só fragmentos; a seção «Ex libris Regum» (VI) só tem III Reg.; o Livro de Samuel inteiro da Aurora NÃO está no Corpus).
Na «Recapitulatio» (XVIII, letras O–P) há 24 versos sobre I Samuel, cortados por assunto: Ana (1), o desprezo de Heli e a arca (2, 4), Saul e a lança contra o citarista (18), a unção do menor dos filhos de Jessé (16), Davi mata Golias (17).
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1samuel_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), '1sm-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)

URL = 'https://mlat.uzh.ch/browser/cps_2.PeDeRiA.FrExAu'
GRUPO = 'lat-aurora'
L = C.cc_linhas(11794)
rec = next(i for i, l in enumerate(L) if re.match(r'^\s+XVIII\.--RECAPITULATIO', l))
def pos(txt, de=rec):
    return next(i for i in range(de, len(L)) if txt in L[i])
ana = pos('Anna prius sterilis')
heli = pos('Spretus Heli nascens')
gentes = pos('Ad gentes legis transire')
saul = pos('Nititur arte Saul rex')
sic = pos('Sic et Judaeus in Christum')
isai = pos('De parvis Isai minimum')
jure = pos('Jure David verum David')
geth = pos('Getheum David exstinguit')
sineP = pos('Sine P.', geth)
cortes = {1: [(ana, heli)], 2: [(heli, gentes)], 4: [(gentes, saul)], 18: [(saul, isai)], 16: [(isai, jure)], 17: [(geth, sineP)]}
for cap in C.CAPS:
    if cap not in cortes:
        C.ausente(cap, GRUPO, f'Pedro de Riga, Aurora (fragmentos do Corpus): nenhum verso sobre 1 Sm {cap}.')
        continue
    corpo = re.sub(r'\n{2,}', '\n', '\n'.join(C.cortar(L, a, b) for a, b in cortes[cap]))
    campos = {
        'Autor': 'Pedro de Riga (†1209)',
        'Obra': 'Aurora (Bíblia versificada), fragmentos, «Recapitulatio utriusque Testamenti»',
        'Passagem': f'1 Sm {cap}' + {1: ' (Ana estéril e Samuel)', 2: ' (Heli rejeitado, Samuel; sinal da Antiga Lei)', 4: ' (a arca tomada, os filhos de Heli)', 18: ' (Saul e a lança contra o citarista; 18,10 / 19,9)',
                                      16: ' (a unção do menor dos filhos de Jessé)', 17: ' (Davi mata o filisteu de Get)'}[cap],
        'Edição': 'Migne, Aurora (fragmentos): ' + C.edicao_pl(0, corpo).replace('PL 0, ', 'col. ') + ' do volume dos fragmentos (conferir o volume na fonte)',
        'Fonte': URL,
        'Cobre': 'só os versos da «Recapitulatio» sobre este ponto do capítulo',
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(cap, 'pedro-de-riga-aurora-recapitulatio', 'Pedro de Riga, Aurora, Recapitulatio (versos sobre I Samuel)', campos, corpo,
             'Versos dísticos (elegíacos) que resumem a leitura alegórica. O Corpus só tem fragmentos da Aurora; os versos completos de 1 Sm estão na edição de Beichner (1965), não no domínio público online.')
    print('1 Sm', cap, corpo.count('\n') + 1, 'linhas')
C.pista(1, GRUPO, 'Pedro de Riga, Aurora, o «Liber primus Regum» inteiro em versos: não está no Corpus Corporum (só fragmentos); procurar a edição Beichner (1965) ou impressos antigos da Aurora no archive.org')
C.gravar_extras(GRUPO)
C.finalizar()
