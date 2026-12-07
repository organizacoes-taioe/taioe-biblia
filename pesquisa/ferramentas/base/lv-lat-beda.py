"""Beda (atribuído), Commentarii in Pentateuchum, «Explanatio in tertium librum Mosis» (Levítico; PL 91, 321–~356), por capítulo do Levítico.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/lv-lat-beda.py

Baixa UMA vez o texto 8461 (Commentarii in Pentateuchum) do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.Beda.CoInPe; já no cache do Êxodo) e grava
levitico/<ccc>/base/beda-comentarios-pentateuco-levitico.md. O Levítico ocupa as linhas ~6842–8059 (de «EXPLANATIO IN TERTIUM LIBRUM MOSIS» a «IN QUARTUM»).
Os cabeçalhos são «CAPUT n» / «CAPP. I-III» (numeração da Vulgata) e faltam muitos; 
cada seção entre dois cabeçalhos vai inteira no(s) capítulo(s) do cabeçalho (o «VI» da Vulgata = NV 5,20–6,23); seções curtas, sem 4-gramas.
Autoria duvidosa (mistura Isidoro e Rábano): citar só como «atribuído». Não há comentário contínuo autêntico de Beda ao Levítico.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _levitico_comum as C

GRUPO = 'latinos-beda'
URL = 'https://mlat.uzh.ch/browser/cps_2.Beda.CoInPe'
LP = C.cc_linhas(8461)
a0 = next(i for i, l in enumerate(LP) if 'TERTIUM LIBRUM MOSIS' in l and 'EXPLANATIO' in l)
a1 = next(i for i, l in enumerate(LP) if i > a0 and 'QUARTUM LIBRUM' in l and 'EXPLANATIO' in l)
heads = []
for i in range(a0, a1):
    m = re.match(r'^\s+(?:CAPUT|CAPP\.) (PRIMUM|[IVXL]+)(?:[,\s-]+([IVXL]+))?\.?', LP[i])
    if m:
        lo = 1 if m.group(1) == 'PRIMUM' else C.romano(m.group(1))
        hi = C.romano(m.group(2)) if m.group(2) else lo
        heads.append((i, lo, hi, LP[i].strip()))
print([(h[1], h[2]) for h in heads])
# Cada cabeçalho abre uma seção (até o cabeçalho seguinte) que vale para todos os capítulos dele (CAPP. I-III = Lv 1–3; VIII–IX = 8–9; XVI–XX = 16–20);
# o «VI» da Vulgata = NV 5,20–6,23 (vale 5 e 6). O texto da seção vai inteiro em cada capítulo do intervalo (aproximado), sem 4-gramas: as seções são curtas.
fins = [h[0] for h in heads[1:]] + [a1]
por = {c: [] for c in C.CAPS}
secs = {}
for (i, lo, hi, t), fim in zip(heads, fins):
    caps = [5, 6] if (lo, hi) == (6, 6) else list(range(lo, hi + 1))
    for c in caps:
        por[c].append((i, fim, t, len(caps) > 1))
n_ref = 0
n = 0
for cap in C.CAPS:
    if not por[cap]:
        C.ausente(cap, GRUPO, f'Beda (atribuído), Commentarii in Pentateuchum, Levítico: nenhum trecho sobre Lv {cap}.')
        continue
    partes = [(t, C.cortar(LP, i, fim), multi) for i, fim, t, multi in por[cap]]
    corpo = '\n\n'.join(f'**[Beda (atribuído), Levítico, {t}]**\n\n{x}' for t, x, m in partes)
    ap = any(m for t, x, m in partes)
    campos = {
        'Autor': 'Beda (atribuído em PL 91; autoria duvidosa)',
        'Obra': 'Commentarii in Pentateuchum: Explanatio in tertium librum Mosis (Levítico)',
        'Passagem': f'Lv {cap}; cabeçalho' + ('s' if len(partes) > 1 else '') + ' «' + '», «'.join(t for t, x, m in partes) + '» de Beda',
        'Edição': C.edicao_pl(91, corpo),
        'Fonte': URL,
        'Cobre': 'a seção do comentário que tem o cabeçalho do capítulo' + ('; APROXIMADO: a seção cobre vários capítulos (I-III, VIII-IX, XVI-XX; ou o VI da Vulgata = NV 5,20–6,23) e vai inteira em cada um' if ap else ''),
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Compilação atribuída a Beda na PL 91, de autoria duvidosa (mistura Isidoro e Rábano); NÃO é o Beda autêntico. Cabeçalhos «CAPUT n» na numeração da Vulgata '
            '(o VI = NV 5,20–6,23); as seções «CAPP. I-III», «VIII, IX» e «XVI-XX» tratam de vários capítulos de uma vez e vão inteiras em cada um. Leitura alegórica. '
            'Texto da PL no Corpus Corporum, com colunas «[col. …]».')
    C.gravar(cap, 'beda-comentarios-pentateuco-levitico', 'Beda (atribuído), Commentarii in Pentateuchum: Levítico', campos, corpo, nota)
    n += 1
print(n, 'arquivos')
for cap in C.CAPS:
    print(f'  Lv {cap:2d}:', [(i, f) for i, f, t, m in por[cap]])
C.pista(1, GRUPO, 'Beda autêntico: não há comentário contínuo ao Levítico (só trechos em In Lucam, In Marcum, De tabernaculo/De templo, Homilias; ex. In Lucam II sobre a purificação de Maria, Lv 12). Não conferidos.')
C.pista(12, GRUPO, 'Beda, Homilia I, 18 (PL 94) e In Lucam II, 2,22 (PL 92): a purificação de Maria, os dois pombinhos (Lv 12,6-8). Não conferidos no Corpus.')
C.pista(16, GRUPO, 'Beda, De tabernaculo III (PL 91): o pontífice que entra no santo dos santos (Lv 16); não conferido para o Levítico.')
C.gravar_extras(GRUPO)
C.finalizar()
