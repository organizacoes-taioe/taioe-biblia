"""Santo Hilário de Poitiers, Tractatus mysteriorum I, §§ 27–42 («De Moyse»; CSEL 65, Feder 1916), por capítulo do Êxodo. Grupo `latinos-hilario`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ex-lat-hilario.py

Mesmo OCR do archive.org (CSEL65_djvu.txt) de js-lat-hilario.py (copiado do cache de Josué, ou baixado). A seção «DE MOYSE» do livro I
(§§ 27–42, antes do «LIBER SECUNDUS») compara Moisés a Cristo: o nascimento e a filha do Faraó (§§ 27–29 → Êx 1 e 2), a sarça (§ 30 → 3), a vara em
serpente (§ 31 → 4 e 7), as águas de Mara com o madeiro e Elim (§§ 32–38 → 15) e o maná (§§ 39–42 → 16). Corte por assunto, APROXIMADO.
OCR RUIM («Moysc», «dcus»); o aparato crítico vem misturado. Conferir no volume (archive.org/details/CSEL65) antes de citar.
"""
import os, re, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _exodo_comum as C

URL = 'https://archive.org/details/CSEL65'
G = 'latinos-hilario'
src = os.path.join(C.RAIZ, 'cache', 'josue', 'csel65_djvu.txt')
if not os.path.exists(C.caminho('csel65_djvu.txt')) and os.path.exists(src):
    os.makedirs(C.CACHE, exist_ok=True)
    shutil.copy(src, C.caminho('csel65_djvu.txt'))
p = C.baixar('https://archive.org/download/CSEL65/CSEL65_djvu.txt', 'csel65_djvu.txt', minimo=100000)
L = C.ler(p).split('\n')


def achar(pat, desde=0, ate=None):
    return next(i for i in range(desde, ate or len(L)) if re.search(pat, L[i]))


a27 = achar(r'^27\. Editio rerum in Mo')
ini = a27 - 2
a28 = achar(r'^28\. Mo', a27)
a30 = achar(r'^30\. Rubus', a28)
a31 = achar(r'^31\. Ponitur deinde', a30)
a32 = achar(r'^32\. Magnum', a31)
a33 = achar(r'33\. In des', a32)
a39 = achar(r'^39\. Atqu', a33)
fim = achar(r'^LIB\w+ S\w+ND', a39)
assert ini < a28 < a30 < a31 < a32 < a33 < a39 < fim
SEG = {'§§ 27–29': (ini, a30), '§ 30': (a30, a31), '§ 31': (a31, a32), '§§ 32–38': (a32, a39), '§§ 39–42': (a39, fim)}
POR = {1: ['§§ 27–29'], 2: ['§§ 27–29'], 3: ['§ 30'], 4: ['§ 31'], 7: ['§ 31'], 15: ['§§ 32–38'], 16: ['§§ 39–42']}
COBRE = {1: 'o nascimento de Moisés quando se matavam os meninos (Êx 1,22–2,10), com a filha do Faraó, tipo da Igreja',
         2: 'Moisés salvo pela filha do Faraó, o egípcio morto (Êx 2)', 3: 'a sarça que arde sem se consumir (Êx 3)',
         4: 'o sinal da vara mudada em serpente (Êx 4,2-9)', 7: 'a vara que vence os magos (Êx 7,8-13; aproximado)',
         15: 'Mara: a água amarga, o madeiro, os doze poços e as setenta palmeiras de Elim (Êx 15,22-27)', 16: 'o maná, o sexto dia e o gômor guardado (Êx 16)'}
for cap in C.CAPS:
    if cap not in POR:
        C.ausente(cap, G, f'Hilário, Tractatus mysteriorum I, 27–42 (De Moyse): nada sobre Êx {cap}.')
        continue
    corpo = '\n\n'.join(f'**[Hilário, Tractatus mysteriorum I, {s}; OCR do CSEL 65]**\n\n' + '\n'.join(L[SEG[s][0]:SEG[s][1]]).strip() for s in POR[cap])
    campos = {
        'Autor': 'Santo Hilário de Poitiers (c. 315–367)', 'Obra': 'Tractatus mysteriorum, livro I, «De Moyse» (§§ 27–42)',
        'Passagem': f'Êx {cap}; Tract. myst. I, ' + ', '.join(POR[cap]), 'Edição': 'CSEL 65 (A. Feder, Viena, 1916), pp. 24–31 (aprox.; OCR do archive.org)',
        'Fonte': URL, 'Cobre': COBRE[cap] + ' (aproximado)', 'Oriental': 'não', 'Língua': 'la',
    }
    nota = ('Corte por assunto, APROXIMADO. OCR RUIM (letras trocadas; o aparato crítico de Feder em corpo miúdo vem misturado). Obra fora da PL e do Corpus Corporum. '
            'Conferir no volume impresso antes de citar.')
    C.gravar(cap, 'hilario-tractatus-mysteriorum-de-moyse', 'Santo Hilário, Tractatus mysteriorum I, «De Moyse»', campos, corpo, nota)
print('arquivos:', sorted(POR))
C.pista(1, G, 'Hilário, Tractatus super psalmos (PL 9; CSEL 22) cita o Êxodo em vários salmos (Sl 113–114, 117 etc.): não varrido; Tractatus in Psalmum 1xx por palavra-chave a fazer, se o coordenador quiser.')
C.gravar_extras(G)
C.finalizar()
