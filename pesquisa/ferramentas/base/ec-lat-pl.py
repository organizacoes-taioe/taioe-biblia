"""Comentários latinos do Eclesiastes em texto limpo do Corpus Corporum (cache), cortados por capítulo:
Jerônimo (PL 23), Alcuíno (PL 100), Ruperto de Deutz (PL 168), Hugo de São Vítor (PL 175, Ecl 1–4) e Honório (PL 172).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ec-lat-pl.py

Corte: por marca fixa (cabeçalho de capítulo ou o versículo 1), conferido no começo e no fim. 6,12 (Vulgata 7,1) volta ao cap. 6.
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _eclesiastes_comum as C
_sp = importlib.util.spec_from_file_location('H', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ec-lat-comum.py'))
H = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(H)
PESQ = os.path.join(C.RAIZ, 'cache')
VER = sys.argv[1:]  # --ver imprime começo e fim de cada trecho
OR = 'não'


def linhas(idno, pasta):
    return C.cc_limpo(C.ler(os.path.join(PESQ, pasta, f'cc_{idno}.txt'))).split('\n')


def acha(L, rx, de=0):
    r = re.compile(rx)
    return next(i for i in range(de, len(L)) if r.search(L[i]))


def url(idno, pasta):
    return re.search(r'permalink: (\S+)', C.ler(os.path.join(PESQ, pasta, f'cc_{idno}.txt'))).group(1)


def mostra(nome, cap, t):
    ls = [l for l in t.split('\n') if l.strip() and not l.startswith('[col.')]
    print(f'  {nome} {cap}: {len(t)} | {" ".join(ls[:2])[:130]}\n        ... {" ".join(ls[-3:])[-130:]}')


def grava(nome, L, ini, fim, autor, obra, sigla_vol, u, cobre=None, nota='', passagem=None):
    """ini: {cap: linha}; cada capítulo vai até o início do seguinte; o último até fim."""
    cs = sorted(ini)
    for k, cap in enumerate(cs):
        a, b = ini[cap], ini[cs[k + 1]] if k + 1 < len(cs) else fim
        t = C.cortar(L, a, b)
        sig, vol = sigla_vol
        campos = {'Autor': autor, 'Obra': obra, 'Passagem': (passagem or {}).get(cap, f'Ecl {cap}'),
                  'Edição': C.edicao_pl(vol, t, sig), 'Fonte': u,
                  'Cobre': (cobre or {}).get(cap, 'o comentário ao capítulo inteiro'), 'Oriental': OR, 'Língua': 'la'}
        n = 'Texto do Corpus Corporum (PL). ' + nota + ' ' + C.NUMERACAO
        C.gravar(cap, nome, f'{autor.split(" (")[0]}, {obra}', campos, t, n)
        if '--ver' in VER:
            mostra(nome, cap, t)
    H.registrar(C, 'ec-lat-pl.py ' + nome, f'{autor.split(" (")[0]}, {obra}', [nome])
    print(nome, cs)


# --- Jerônimo
L = linhas(7151, '1cronicas')
i12 = acha(L, r'vanitas est\. Et memento Creatoris')
a, b = L[i12].split('Et memento', 1)
L[i12:i12 + 1] = [a.rstrip(), 'Et memento' + b]
ini = {1: 0}
for cap, rx in {2: r'^\[33\]Dixi ego', 3: r'^\[61\]Omnibus tempus', 4: r'^\[98\]\. Et conversus', 5: r'^\[117\]Noli festinare',
                6: r'^\[130\]Est malum', 7: r'^\[135\]Bonum est nomen', 8: r'^\(Cap VIII\) Quis', 9: r'^\[188\]Omne hoc',
                10: r'^\[224\]Muscae', 11: r'^\[259\]Mitte panem', 12: r'^Et memento'}.items():
    ini[cap] = acha(L, rx)
grava('jeronimo-commentarius-in-ecclesiasten', L, ini, len(L), 'São Jerônimo (c. 347–420)', 'Commentarius in Ecclesiasten',
      ('PL', 23), url(7151, '1cronicas'), nota='Comentário corrido, por lemas, do hebraico e da Septuaginta; o cap. 1 traz o prefácio a Paula e Eustóquio.')

# --- Alcuíno
L = linhas(8678, '1macabeus')
ini = {1: 0}
rom = {'II': 2, 'III': 3, 'IV': 4, 'V': 5, 'VI': 6, 'VII': 7, 'VIII': 8, 'IX': 9, 'X': 10, 'XI': 11, 'XII': 12}
for i, l in enumerate(L):
    m = re.match(r'^\s*CAPUT ([IVX]+)\.\s*$', l)
    if m and m.group(1) in rom:
        ini.setdefault(rom[m.group(1)], i)
ini[7] = acha(L, r'^VERS\. 2\.-- Melius est enim nomen', ini[7])  # 6,12 fica no cap. 6
fim = acha(L, r'ORATIO SALOMONIS', ini[12])
grava('alcuino-commentaria-super-ecclesiasten', L, ini, fim, 'Alcuíno de York (c. 735–804)', 'Commentaria super Ecclesiasten',
      ('PL', 100), url(8678, '1macabeus'), cobre={6: 'Ecl 6 inteiro, inclusive 6,12 (Vulgata 7,1, sob o título «CAPUT VII»)'},
      nota='Muito dependente de Jerônimo; o cap. 1 traz o prólogo aos alunos; o fim traz os versos ao leitor (a oração de Salomão apensa na PL ficou de fora).')

# --- Ruperto
L = linhas(10880, '1macabeus')
caps = {}
for i, l in enumerate(L):
    m = re.match(r'^CAP\. ([IVX]+),', l)
    if m:
        caps.setdefault(C.romano(m.group(1)), i)
ini = {}
for cap, i in caps.items():
    if cap == 1:
        ini[1] = 0
        continue
    liv = [j for j in range(max(x for c, x in caps.items() if c < cap), i) if re.match(r'^\s*CAPUT [IVX]+\.\s*$', L[j])]  # abertura de um livro
    ini[cap] = liv[0] if liv else i
ini[7] = acha(L, r'^VERS\. 2, 3\.-- Melius est nomen', ini[7])
fim = acha(L, r'^Mollis est animus', ini[12])
grava('ruperto-in-ecclesiasten', L, ini, fim, 'Ruperto de Deutz (c. 1075–1129)', 'Commentarius in librum Ecclesiastes',
      ('PL', 168), url(10880, '1macabeus'), cobre={6: 'Ecl 6 inteiro, inclusive 6,12 (Vulgata 7,1, sob «CAP. VII»)'},
      nota='Em cinco livros; o cap. 1 abre com a carta a Gregório; a carta final de envio (depois do cap. 12) ficou de fora.')

# --- Honório
L = linhas(10995, 'numeros20-latinos')
e = acha(L, r'^\s*IN ECCLESIASTEN\.\s*$')
ini = {1: e}
for i in range(e + 5, len(L)):
    m = re.match(r'^\s*CAPUT ([IVX]+)\.\s*$', L[i])
    if m:
        ini.setdefault(C.romano(m.group(1)), i)
fim = acha(L, r'^\s*PERORATIO\.', ini[12])
grava('honorio-quaestiones-in-ecclesiasten', L, ini, fim, 'Honório de Autun (c. 1080 – c. 1154)', 'Quaestiones in Ecclesiasten',
      ('PL', 172), url(10995, 'numeros20-latinos'), cobre={c: 'perguntas e respostas sobre alguns versículos do capítulo' for c in C.CAPS})

# --- Hugo de São Vítor (Ecl 1–4)
L = linhas(11065, 'numeros20-latinos')
h8 = acha(L, r'^\s*HOMILIA VIII\.')
h13 = acha(L, r'^\s*HOMILIA XIII\.')
ini = {1: 0, 2: h8, 3: h13, 4: acha(L, r'^Verti me ad alia\[126\]')}
while not L[ini[4] - 1].startswith('[col.') and L[ini[4] - 1].strip():
    ini[4] -= 1
grava('hugo-sao-vitor-homiliae-in-ecclesiasten', L, ini, len(L), 'Hugo de São Vítor (c. 1096–1141)', 'Homiliae XIX in Ecclesiasten',
      ('PL', 175), url(11065, 'numeros20-latinos'),
      cobre={1: 'homilias I–VII (Ecl 1)', 2: 'homilias VIII–XII (Ecl 2)', 3: 'homilias XIII–XVIII (Ecl 3)',
             4: 'o fim da homilia XVIII e a homilia XIX (começo de Ecl 4; a obra para aí)'},
      nota='As homilias param no começo do cap. 4.')
for c in range(5, 13):
    C.ausente(c, 'lat-hugo-sv', f'Hugo de São Vítor, Homiliae in Ecclesiasten: param no começo de Ecl 4; nada sobre Ecl {c}.')
C.gravar_extras('lat-hugo-sv')
C.finalizar()
