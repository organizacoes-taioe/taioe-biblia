"""Ruperto de Deutz (c. 1075–1129), De victoria Verbi Dei, Livro VIII (a história de Ester e Amã; PL 169, ~1379–1415), por capítulo de Ester.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/est-lat-ruperto.py

Texto 10885 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.RupTui.DeVicVD). O «LIBER OCTAVUS» (l. 9627–10783) tem 32 «CAPUT» próprios, que não seguem o livro de Ester versículo a versículo: Ruperto lê Mardoqueu e Amã como dois dragões (o sonho
de Mardoqueu, acréscimo A; Ester, a «pequena fonte» que vira rio, acréscimo F) na luta do Verbo de Deus contra o dragão. Os caputs 1–26 tratam do livro (a Vulgata de Jerônimo, com os acréscimos); 27–32 voltam aos reinos de Daniel (Persas, Medos, Macedônios) e ficam fora.
Cada «CAPUT» é gravado inteiro no capítulo nosso que o tema indica (mapa abaixo, feito pelos títulos dos caputs: conferir); o capítulo recebe todos os seus caputs, na ordem de Ruperto.
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _ester_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'est-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)
IDNO = 10885
URL = C.cc_url(IDNO)
GRUPO = 'lat-ruperto'
L = C.cc_linhas(IDNO)
b0 = next(i for i, l in enumerate(L) if re.match(r'^\s+LIBER OCTAVUS', l))
c0 = next(i for i in range(b0, b0 + 1500) if re.match(r'^\s+LIBER NONUS', L[i]))
caputs = [i for i in range(b0, c0) if re.match(r'^\s*(?:\d+\s+)?CAPUT ', L[i])]
assert len(caputs) == 32, len(caputs)
bounds = caputs + [c0]
seg = {k: (a, b) for k, (a, b) in enumerate(zip(bounds, bounds[1:]), 1)}
seg[1] = (b0, seg[1][1])
titulo = {k: re.sub(r'^\s*(?:\d+\s+)?CAPUT \w+\.?\s*', '', L[seg[k][0] if k > 1 else caputs[0]]).strip() for k in seg}
# caput de Ruperto -> capítulo nosso (pelos títulos)
# mapa por capítulo nosso:
POR_CAP = {
    1: [1, 2],            # o sonho de Mardoqueu e os dois dragões (acréscimo A)
    2: [5, 14, 15],       # Mardoqueu no cativeiro, as virtudes de Ester (temperança)
    3: [6, 7, 8, 9, 11, 12, 13],   # Amã exaltado e adorado; Mardoqueu não o adora; as sortes; o edito
    4: [10, 16, 17, 22],  # o acesso difícil ao rei; justiça e fortaleza de Ester
    5: [18, 19, 20, 21],  # a prudência de Ester diante do rei; Amã apanhado no banquete
    6: [23],              # o Verbo de Deus abate cabeças do dragão
    7: [3, 24],           # Amã no patíbulo preparado a Mardoqueu
    8: [25],              # a casa de Amã é dada
    10: [4, 26, 27],      # a pequena fonte que vira rio (acréscimo F); o cativeiro
}
tem = {k for v in POR_CAP.values() for k in v}
print('caputs sem destino:', sorted(set(range(1, 33)) - tem))
for cap in C.CAPS:
    ks = POR_CAP.get(cap)
    if not ks:
        C.ausente(cap, GRUPO, 'Ruperto de Deutz (De victoria Verbi Dei, VIII): nenhum «CAPUT» do Livro VIII lido como comentário a este capítulo.')
        continue
    ks = sorted(ks)
    partes = []
    for k in ks:
        a, b = seg[k]
        partes.append(C.cortar(L, a, b))
    corpo = '\n\n'.join(partes)
    campos = {
        'Autor': 'Ruperto de Deutz (c. 1075–1129)',
        'Obra': 'De victoria Verbi Dei, Livro VIII',
        'Passagem': f'Est {cap}: Livro VIII, caput' + ('s ' if len(ks) > 1 else ' ') + ', '.join(map(str, ks)) + ' (leitura alegórica de Ester e Mardoqueu contra Amã, dois dragões; escolha por tema, conferir)',
        'Edição': C.edicao_pl(169, corpo),
        'Fonte': URL,
        'Cobre': 'só os caputs do Livro VIII que tratam do tema deste capítulo: (' + '; '.join(f'{k}: {titulo[k]}' for k in ks) + ')',
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(cap, 'ruperto-de-victoria-verbi-dei-viii', 'Ruperto de Deutz, De victoria Verbi Dei, Livro VIII (Ester)', campos, corpo,
             'Não é comentário versículo a versículo: o Livro VIII reconta Ester (Vulgata de Jerônimo, com os acréscimos: o sonho de Mardoqueu em 1,1a-k, a pequena fonte em 10,3a-k) '
             'como vitória do Verbo de Deus sobre o dragão. Os 32 caputs são de Ruperto; a distribuição por capítulo nosso é pelo tema do título do caput. ' + C.NUMERACAO)
    print('Est', cap, ks, len(corpo.split('\n')))
C.pista(10, GRUPO, 'Ruperto, De victoria Verbi Dei, VIII, caputs 28–32 (l. 10609–10783): voltam aos reinos de Daniel (Persas e Medos, Macedônios), sem tratar de Ester; não gravados.')
C.gravar_extras(GRUPO)
C.finalizar()
G.registrar(C, 'est-lat-ruperto.py', 'Ruperto de Deutz, De victoria Verbi Dei VIII (PL 169, Corpus 10885, l. 9627–10783)', ['ruperto-de-victoria-verbi-dei-viii'],
            'caputs de Ruperto distribuídos por tema (aproximado), não versículo a versículo; caputs 28–32 fora (Daniel)')
