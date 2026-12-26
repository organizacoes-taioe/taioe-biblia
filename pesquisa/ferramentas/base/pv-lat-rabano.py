"""Rábano Mauro (c. 780–856), *Expositio in Proverbia Salomonis* (3 livros; PL 111, 679–792), por capítulo de Provérbios.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/pv-lat-rabano.py

Achado desta rodada: Rábano comentou Provérbios (o catálogo latinos.md só o dava para o Pentateuco e Números). OCR do archive.org (PL 111, 1852:
https://archive.org/details/bim_early-english-books-1641-1700_patrologiae-cursus-completus-_1852_111; cache pl111_djvu.txt), l. ~53763–63390 (depois vem a Expositio super Jeremiam).
Em boa parte compila Beda (*Super Parabolas*): o começo do cap. 1 é palavra por palavra o de Beda. Início de cada capítulo pelo cabeçalho «CAPUT N» do OCR e pelo lema da NV (o que vier antes).
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _proverbios_comum as C
_sp = importlib.util.spec_from_file_location('H', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pv-lat-comum.py'))
H = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(H)
ID = 'bim_early-english-books-1641-1700_patrologiae-cursus-completus-_1852_111'
URL = 'https://archive.org/details/' + ID
GRUPO = 'lat-rabano'
p = C.baixar(f'https://archive.org/download/{ID}/{ID}_djvu.txt', 'pl111_djvu.txt', minimo=100000)
L = C.ler(p).split('\n')
A0 = next(i for i in range(53000, 54500) if 'EXPOSITIO IN PROVERBIA SALOMONIS' in L[i] and 'LIB' not in L[i]) - 2
A1 = next(i for i in range(62000, 64000) if 'EXPOSITIONIS SUPER JEREMIAN' in L[i]) - 6
ini = H.inicios_comb(C, L, A0, A1, minimo=2, padrao=r'^\s*CAPUT\s+([IVXLilNnYy]{1,8})\b')
ini = {c: i for c, i in ini.items() if c <= 31}
for c, pat in ((26, r'^\s*CAPUT\s+XXV[lI1]L?\.?\s*$'), (27, r'^\s*CAPUT\s+XXVII\.?\s*$')):  # OCR «XXVlL» (26) lido como 27: fixado à mão
    ini[c] = next(i for i in range(60900, 61500) if re.match(pat, L[i]))
cor = H.cortes(ini, A0, A1)
print('linhas', A0, A1, sorted(cor))
for cap in C.CAPS:
    if cap not in cor:
        C.ausente(cap, GRUPO, f'Rábano Mauro, Expositio in Proverbia: nenhum trecho atribuído a Pr {cap}.')
        continue
    a, b = cor[cap]
    campos = {'Autor': 'Rábano Mauro (c. 780–856)', 'Obra': 'Expositio in Proverbia Salomonis', 'Passagem': f'Pr {cap} (comentário alegórico em 3 livros)',
              'Edição': 'PL 111, 679–792 (a coluna exata de cada capítulo não vem no OCR)', 'Fonte': URL,
              'Cobre': 'o comentário ao capítulo inteiro; corte aproximado pelo cabeçalho «CAPUT N» e pelo lema da NV', 'Oriental': 'não', 'Língua': 'la'}
    C.gravar(cap, 'rabano-expositio-in-proverbia', 'Rábano Mauro, Expositio in Proverbia Salomonis', campos, H.texto(L, a, b),
             'OCR do archive.org (PL 111 de 1852): conferir antes de citar. Rábano depende muito de Beda (compare com o arquivo beda-super-parabolas-salomonis). ' + C.NUMERACAO)
    print('Pr', cap, a, b, b - a)
C.gravar_extras(GRUPO)
C.finalizar()
H.registrar(C, 'pv-lat-rabano.py', 'Rábano Mauro, Expositio in Proverbia (PL 111, OCR archive.org, l. %d–%d)' % (A0, A1), ['rabano-expositio-in-proverbia'], 'OCR médio; corte por cabeçalho/lema (aproximado)')
