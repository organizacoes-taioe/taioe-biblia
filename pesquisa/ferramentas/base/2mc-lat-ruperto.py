"""Ruperto de Deutz (c. 1075–1129), De victoria Verbi Dei (PL 169, 1215–1502), os trechos sobre II Macabeus, por capítulo.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2mc-lat-ruperto.py

Texto 10885 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.RupTui.DeViVeD; cache em pesquisa/cache/ester e 1macabeus). Não é comentário corrido a II Macabeus: os livros IX e X da obra tratam do
reino dos gregos (Daniel 8 e 11) e dos Macabeus; o livro X, capp. IV–XXV, comenta o prólogo de II Mc (as cartas dos judeus de Jerusalém aos do Egito), a pedido do abade Cuno. Trechos inteiros, cortados pelos
títulos de capítulo (a escolha do capítulo de II Mc é do script, pelo assunto; conferir):
- cap. 1: livro X, capp. IV–XIX (o prólogo: as cartas aos judeus do Egito, a salutação, o fogo do altar e Neemias; 2 Mc 1,1-36);
- cap. 2: livro X, capp. XX–XXV (Jeremias, o tabernáculo e a arca, a oração de Moisés, o tesouro de Abraão; 2 Mc 2,1-18);
- cap. 4: livro IX, capp. XVII–XIX (Onias, Jasão, Menelau: 2 Mc 4; o quinto «cabeça do dragão»);
- cap. 5: livro IX, cap. XXIII (Antíoco em Jerusalém; 2 Mc 5,1-21 e 1 Mc 1,17-28); cap. 6: livro IX, cap. XXIV (os judeus forçados ao rito pagão; 2 Mc 6,1-11 e 1 Mc 1,41-64);
- cap. 7: livro IX, capp. XXVIII–XXXII (a mãe e os sete irmãos Macabeus; 2 Mc 7 e Hb 11,35);
- cap. 10: livro X, cap. III (a alegria pelo templo purificado e renovado; 2 Mc 10,1-8 e 1 Mc 4,36-59).
Vão como pista: IX XVI e XXV–XXVII (Antíoco e a «ira de Deus», que lembram 1 Mc 1 e 2 Mc 7), X I–II (Hb 11 aplicado a Judas e Matatias: 1 Mc), X XXVI (a aliança com os romanos: 1 Mc 8).
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2macabeus_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), '2mc-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)
IDNO = 10885
URL = C.cc_url(IDNO)
GRUPO = 'lat-ruperto'
L = C.cc_linhas(IDNO)


def achar(padrao, de=0):
    return next(i for i in range(de, len(L)) if re.search(padrao, L[i]))


l9 = achar(r'^\s+LIBER NONUS')
l10 = achar(r'^\s+LIBER DECIMUS', l9)
l11 = achar(r'^\s+LIBER UNDECIMUS', l10)
p9 = {n: achar(r'CAPUT ' + n + r'\.? ', l9) for n in ('XVI', 'XVII', 'XX', 'XXIII', 'XXIV', 'XXV', 'XXVIII')}
p10 = {n: achar(r'^\s*(\d+ )?CAPUT ' + n + r'\.? ', l10) for n in ('III', 'IV', 'XX', 'XXVI')}
TRECHOS = {
    1: (p10['IV'], p10['XX'], 'livro X, capp. IV–XIX (o prólogo de II Mc: as cartas aos judeus do Egito, a salutação, o fogo do altar e Neemias; 2 Mc 1)'),
    2: (p10['XX'], p10['XXVI'], 'livro X, capp. XX–XXV (Jeremias, o tabernáculo e a arca, a oração de Moisés, o tesouro de Abraão; 2 Mc 2,1-18)'),
    4: (p9['XVII'], achar(r'CAPUT XX\. Quid sit quod Dominus per Zachariam', l9), 'livro IX, capp. XVII–XIX (Onias, Jasão e Menelau; o quinto «cabeça do dragão»; 2 Mc 4)'),
    5: (p9['XXIII'], p9['XXIV'], 'livro IX, cap. XXIII (Antíoco em Jerusalém; 2 Mc 5 e 1 Mc 1,17-28)'),
    6: (p9['XXIV'], p9['XXV'], 'livro IX, cap. XXIV (os judeus forçados ao rito pagão, aditamento de Antíoco; 2 Mc 6,1-11 e 1 Mc 1,41-64)'),
    7: (p9['XXVIII'], l10, 'livro IX, capp. XXVIII–XXXII (a mãe e os sete irmãos Macabeus; a carne porcina; 2 Mc 7)'),
    10: (p10['III'], p10['IV'], 'livro X, cap. III (a alegria pelo templo purificado e renovado; 2 Mc 10,1-8 e 1 Mc 4,36-59)'),
}
for cap in C.CAPS:
    if cap not in TRECHOS:
        continue
    a, b, desc = TRECHOS[cap]
    corpo = C.cortar(L, a, b)
    campos = {
        'Autor': 'Ruperto de Deutz (c. 1075–1129)',
        'Obra': 'De victoria Verbi Dei',
        'Passagem': f'2 Mc {cap} (Vulgata): {desc}',
        'Edição': C.edicao_pl(169, corpo),
        'Fonte': URL,
        'Cobre': 'só os capítulos de Ruperto indicados acima, inteiros; não é comentário corrido a II Macabeus (corte pelos títulos de capítulo, exato quanto ao trecho; a escolha do trecho para este capítulo é do script, pelo assunto: conferir)',
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(cap, 'ruperto-de-victoria-verbi-dei-ii-machabaeorum', 'Ruperto de Deutz, De victoria Verbi Dei (trechos sobre II Macabeus)', campos, corpo,
             'Obra teológico-histórica (c. 1124, a pedido do abade Cuno de Siegburg): os Macabeus como vitória do Verbo de Deus contra o dragão de sete cabeças (Apocalipse), '
             'com a leitura de Daniel 8 e 11 e de Hebreus 11; o livro X explica o prólogo de II Mc a pedido de Cuno. ' + C.NUMERACAO)
    print('2 Mc', cap, b - a)
C.pista(1, GRUPO, f'Ruperto, De victoria Verbi Dei IX, XVI (Antíoco pelo «cornu parvulum», Nicanor e os Macabeus) e IX, XXV–XXVII (a ira de Deus; no XXVII entram Judas e os sete irmãos): leitura do reino de Antíoco, de 1 Mc 1 e 2 Mc 5–7; ver base/ruperto-…-i-machabaeorum em 1macabeus/001 — {URL}')
C.pista(7, GRUPO, f'Ruperto, De victoria Verbi Dei IX, XXVII (a ira pequena de Deus que se aplaca; os sete irmãos Macabeus) fecha o trecho que antecede os capp. XXVIII–XXXII: {URL}')
C.pista(6, GRUPO, f'Ruperto, De victoria Verbi Dei X, I–II (Hb 11,33-38 aplicado a Judas, Matatias e aos que morreram no deserto no sábado): é sobretudo I Macabeus (1 Mc 2); o v. 35 («outros foram torturados») fala também de 2 Mc 6–7 — {URL}')
C.pista(8, GRUPO, f'Ruperto, De victoria Verbi Dei X, XXVI (os Macabeus não deviam ter feito aliança com os romanos; é 1 Mc 8, mas cf. a embaixada de 2 Mc 4,11 e 11,34-38) — {URL}')
C.gravar_extras(GRUPO)
C.finalizar()
G.registrar(C, '2mc-lat-ruperto.py', 'Ruperto de Deutz, De victoria Verbi Dei (PL 169, Corpus 10885): trechos IX 17–19, 23, 24, 28–32 e X 3, 4–25', ['ruperto-de-victoria-verbi-dei-ii-machabaeorum'],
            'só 7 capítulos (1, 2, 4, 5, 6, 7, 10); não é comentário corrido; corte pelos títulos de capítulo; a escolha do capítulo de II Mc é do script, pelo assunto')
