"""Pedro Comestor, Historia scholastica, «Historia libri Judicum» (PL 198, 1271–1296), por capítulo de Juízes.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/jz-lat-comestor.py

Acréscimo ao pedido (obra achada ao varrer o Corpus Corporum): a Historia scholastica de Pedro Comestor (séc. XII; texto 11575, https://mlat.uzh.ch/browser/cps_2.PetCom.HisSch;
2 MB; cache pesquisa/cache/juizes/cc_11575.txt) reconta a Bíblia de forma corrida, com glosas dos Padres (Jerônimo, Josefo, Agostinho, Beda). A seção «HISTORIA LIBRI JUDICUM»
vai da linha «HISTORIA LIBRI JUDICUM» à «HISTORIA LIBRI RUTH» e tem 22 «CAP.» (o IX não tem título no Corpus: está dentro do VIII, Gedeão e Abimelec; o XX «Incidentia» é história profana
sincrônica e é descartado). Corte: cada «CAP.» tem uma faixa de capítulos de Juízes (tabela FAIXAS, lida nos títulos) e a programação dinâmica de _juizes_lat.cortar_por_lema (4-gramas da
Nova Vulgata + palavras-chave KW_LAT) decide as fronteiras DENTRO da faixa; o capítulo nunca recua. Aproximado (±6 linhas), mais ainda no CAP. VIII (Jz 6–9, 250 linhas).
Grava juizes/<ccc>/base/comestor-historia-libri-iudicum.md.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _juizes_comum as C
import _juizes_lat as G

IDNO = 11575
L = C.cc_linhas(IDNO)
a0 = next(i for i, l in enumerate(L) if re.match(r'^\s*HISTORIA LIBRI JUDICUM', l))
a1 = next(i for i, l in enumerate(L) if i > a0 and re.match(r'^\s*HISTORIA LIBRI RUTH', l))
caps_r = [(i, l.strip()) for i, l in enumerate(L[:a1]) if i > a0 and re.match(r'^\s*CAP\. [IVXL]+\.', l)]
assert len(caps_r) == 21, len(caps_r)
# faixa de capítulos de Juízes de cada «CAP.» de Comestor (I a XXII, menos o IX)
FAIXAS = {'I': (1, 1), 'II': (1, 1), 'III': (1, 2), 'IV': (2, 2), 'V': (3, 3), 'VI': (3, 3), 'VII': (4, 5), 'VIII': (6, 9), 'X': (10, 10), 'XI': (10, 10),
          'XII': (10, 11), 'XIII': (12, 12), 'XIV': (12, 12), 'XV': (12, 12), 'XVI': (13, 13), 'XVII': (14, 14), 'XVIII': (15, 15), 'XIX': (16, 16),
          'XX': (16, 21), 'XXI': (17, 18), 'XXII': (19, 21)}
lim = []
for i, t in caps_r:
    rom = re.match(r'CAP\. ([IVXL]+)\.', t).group(1)
    lim.append((i - 3, *FAIXAS[rom]))
cadeia, blocos, n_ref = G.cortar_por_lema(L, a0, a1, N=21, limites=lim, usar_kw=True)
inc = next(i for i, t in caps_r if re.match(r'CAP\. XX\.', t))
inc_fim = next(i for i, t in caps_r if re.match(r'CAP\. XXI\.', t))
por = {c: None for c in C.CAPS}
for (a, b), c in zip(blocos, cadeia):
    if inc - 3 <= a < inc_fim:
        continue          # «Incidentia» (história profana) fica de fora
    por[c] = (a, b) if por[c] is None else (por[c][0], b)
cabs = [(i, t) for i, t in caps_r]
narq = 0
for cap in C.CAPS:
    if not por[cap]:
        C.ausente(cap, 'comestor', f'Pedro Comestor, Historia libri Judicum: nenhum trecho sobre Jz {cap}.')
        continue
    a, b = por[cap]
    if a < inc < b:
        b = inc
    corpo = C.cortar(L, a, b)
    rots = [t for i, t in cabs if a - 3 <= i < b]
    col = C.ultima_col(L, a)
    campos = {
        'Autor': 'Pedro Comestor (c. 1100–1178), mestre em Paris (escritor, não canonizado)',
        'Obra': 'Historia scholastica, Historia libri Judicum',
        'Passagem': f'Jz {cap}; ' + (rots[0].split('.')[0] + '.' + rots[0].split('.')[1] + (' a ' + rots[-1].split('.')[1].strip() if len(rots) > 1 else '') if rots else 'continuação de capítulo de Comestor'),
        'Edição': C.edicao_pl(198, corpo) + ' (Migne, Patrologia Latina 198; texto revisto do Corpus Corporum)',
        'Fonte': 'https://mlat.uzh.ch/php_modules/download.php?idno=11575&type=file-txt (Corpus Corporum, idno 11575)',
        'Cobre': 'o relato de Comestor sobre este capítulo (resumo corrido do texto bíblico com glosas históricas; aproximado ±6 linhas nas fronteiras)',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Corte aproximado por 4-gramas da Nova Vulgata e palavras-chave; o trecho pode abrir com o fim do relato do capítulo anterior. Não é comentário versículo a versículo: '
            'é uma recontagem escolar da história, com informações de Josefo, Jerônimo e Beda. Texto da PL no Corpus Corporum, com colunas «[col. …]».')
    C.gravar(cap, 'comestor-historia-libri-iudicum', 'Pedro Comestor, Historia scholastica: Historia libri Judicum', campos, corpo, nota)
    narq += 1
    print(f'Jz {cap:2d}: linhas {a}-{b} {len(corpo)//1024 or 1} KB', rots[:1], rots[-1:])
print(narq, 'arquivos')
C.gravar_extras('comestor')
C.finalizar()
