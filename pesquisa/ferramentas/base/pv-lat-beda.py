"""São Beda, *Super Parabolas Salomonis allegorica expositio* (PL 91, 937–1040), *De muliere forti* (Pr 31,10-31; PL 91, 1039–1052)
e os *Fragmenta* de interpretação alegórica (PL 91, 1051 ss., achados num códice antigo: Pr 7, 26, 30, 31), por capítulo de Provérbios.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/pv-lat-beda.py

OCR do archive.org (Patrologiae cursus, 1850, vol. 91: https://archive.org/details/bim_early-english-books-1641-1700_1850_91;
cache pl91_1850_djvu.txt). O Corpus Corporum estava fora do ar. Corte: início de cada capítulo pelo lema (C.lema, n=3, 2 trigramas) ou pelo
cabeçalho «CAPUT N» do OCR (o que vier antes). Beda comenta por lemas (— Lemma, etc.). OCR razoável (s longo lido como «ſ», acentos estropiados).
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _proverbios_comum as C
_sp = importlib.util.spec_from_file_location('H', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pv-lat-comum.py'))
H = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(H)
URL = 'https://archive.org/details/bim_early-english-books-1641-1700_1850_91'
GRUPO = 'lat-beda'
p = C.baixar('https://archive.org/download/bim_early-english-books-1641-1700_1850_91/bim_early-english-books-1641-1700_1850_91_djvu.txt', 'pl91_1850_djvu.txt', minimo=100000)
L = C.ler(p).split('\n')
A0 = next(i for i in range(60000, 90000) if 'LIBER PRIMUS' in L[i] and 'SUPER PARABOLAS' in ' '.join(L[i - 5:i]))
A1 = next(i for i in range(A0 + 5000, 90000) if L[i].strip() == 'DE MULIERE FORTI')
F0 = next(i for i in range(A1, 90000) if L[i].strip().startswith('IN PROVERBIA SALOMONIS'))
F1 = next(i for i in range(F0, F0 + 1200) if 'ECCLESIASTICL' in L[i] or 'ECCLESIASTICI' in L[i])
ini = H.inicios_comb(C, L, A0, A1)
cor = H.cortes(ini, A0, A1)
print('linhas', A0, A1, F0, F1, 'caps', sorted(cor))
RE_CAB = r'(SUPER PARABOLAS|SUPER PARABOLAS|PARABOLAS SALOMONIS|SALOMON)'
for cap in C.CAPS:
    if cap not in cor:
        C.ausente(cap, GRUPO, f'Beda, Super Parabolas Salomonis: nenhum trecho atribuído a Pr {cap} (conferir no OCR).')
        continue
    a, b = cor[cap]
    ed = 'PL 91, 937–1040 (a coluna exata de cada capítulo não vem no OCR)'
    campos = {'Autor': 'São Beda, o Venerável (672/673–735)', 'Obra': 'Super Parabolas Salomonis allegorica expositio',
              'Passagem': f'Pr {cap} (comentário alegórico por lemas)', 'Edição': ed,
              'Fonte': URL, 'Cobre': 'o comentário ao capítulo inteiro, por lemas; corte aproximado (conferir os limites na fonte)',
              'Oriental': 'não', 'Língua': 'la'}
    nota = ('OCR do archive.org (PL 91 de 1850): conferir antes de citar; começo do capítulo achado pelo lema da Nova Vulgata e pelo cabeçalho «CAPUT N». '
            'Beda comenta de um capítulo ao seguinte sem pausa: o corte pode errar por alguns parágrafos. ' + C.NUMERACAO)
    if cap == 1:
        nota += ' O texto vai do começo do Livro I.'
    if cap == 31:
        nota += ' A exposição de Pr 31,10-31 vem à parte, no *De muliere forti* (outro arquivo).'
    C.gravar(cap, 'beda-super-parabolas-salomonis', 'São Beda, Super Parabolas Salomonis allegorica expositio', campos, H.texto(L, a, b), nota)
    print('Pr', cap, a, b, b - a)
# De muliere forti
a, b = A1, F0
campos = {'Autor': 'São Beda, o Venerável (672/673–735)', 'Obra': 'De muliere forti (libellus)', 'Passagem': 'Pr 31,10-31 (a mulher forte, por letras do alfabeto hebraico)',
          'Edição': 'PL 91, 1039–1052', 'Fonte': URL,
          'Cobre': 'Pr 31,10-31 inteiro, versículo a versículo (ALEPH, BETH…)', 'Oriental': 'não', 'Língua': 'la'}
C.gravar(31, 'beda-de-muliere-forti', 'São Beda, De muliere forti', campos, H.texto(L, a, b), 'OCR do archive.org (PL 91 de 1850): conferir antes de citar. ' + C.NUMERACAO)
# Fragmenta
seg = {}
for i in range(F0, F1):
    m = re.match(r'^\s*IN\s*[\.]?\s*(?:CAPUT|JDEM CAPUT|IDEM CAPUT)(?:\s+([IVXLZ ]+?))?\s+(?:PROVERBIORUM|ECCLES\w*)?\.?\s*$', L[i])
    if m and 'ECCLES' not in L[i]:
        seg[i] = m.group(1)
marc = [(79753, 7), (79814, 30), (80138, 31), (80241, 26)]
marc = [(i, c) for i, c in marc if i < F1]
for k, (i, c) in enumerate(marc):
    j = marc[k + 1][0] if k + 1 < len(marc) else F1
    # o fim de cada seção é o início da seguinte na ordem do texto
    j = min([x for x, _ in marc if x > i] + [F1])
    campos = {'Autor': 'pseudo-Beda (fragmentos achados num códice antigo, editados por Migne junto a Beda)', 'Obra': 'In Proverbia Salomonis allegoricae interpretationis fragmenta',
              'Passagem': f'Pr {c} (fragmento de interpretação alegórica)', 'Edição': 'PL 91, 1051–1062 (aprox.)', 'Fonte': URL,
              'Cobre': 'só o fragmento sobre este capítulo (não é comentário contínuo)', 'Oriental': 'não', 'Língua': 'la'}
    C.gravar(c, 'beda-fragmenta-in-proverbia', 'pseudo-Beda, In Proverbia Salomonis allegoricae interpretationis fragmenta', campos, H.texto(L, i, j),
             'Fragmentos «in antiquo codice reperta»; autoria de Beda duvidosa. OCR do archive.org. No cap. 30 reúne os três fragmentos sobre Pr 30 (inclui «In idem caput»). ' + C.NUMERACAO)
    print('fragmento Pr', c, i, j)
C.gravar_extras(GRUPO)
C.finalizar()
H.registrar(C, 'pv-lat-beda.py', 'Beda, Super Parabolas Salomonis, De muliere forti e Fragmenta (PL 91, OCR archive.org 1850)', ['beda-super-parabolas-salomonis', 'beda-de-muliere-forti', 'beda-fragmenta-in-proverbia'], 'OCR médio; corte por lema/cabeçalho (aproximado)')
