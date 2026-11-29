"""Santo Ambrósio: passagens sobre Josué (PL 15–16, texto do Corpus Corporum), cortadas por capítulo de Josué.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/js-lat-ambrosio.py

Ambrósio não tem comentário a Josué: o que há são passagens (parágrafos numerados) em outras obras, achadas por palavra-chave («Josue», «Jesu Nave»,
«Hiericho», «Rahab/Rhaab», «Gabaon», «Achar» e pelas notas de Migne «(Josue N, V)»). Cada corte é o **parágrafo** onde a palavra aparece, com o
bloco de notas de Migne que o segue; o corte é por palavra-chave, ou seja, APROXIMADO (às vezes o parágrafo trata de outros assuntos além de Josué).
Textos (idno do Corpus Corporum → obra, PL): 6965 Expositio Evangelii secundum Lucam (PL 15, 1527–1850); 21369 De fide (PL 16, 527–698);
6974 De officiis ministrorum (PL 16, 25–194); 21380 De virginibus (PL 16, 187–232); 6967 De Spiritu Sancto (PL 16, 703–816).
Cada texto baixa uma vez para pesquisa/cache/josue/cc_<idno>.txt. Grava josue/<ccc>/base/ambrosio-passagens-sobre-josue.md.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _josue_comum as C

OBRAS = {
    6965: ('Expositio Evangelii secundum Lucam', 15, 'https://mlat.uzh.ch/browser/cps_2.AmbMed.ExEvSeL'),
    21369: ('De fide', 16, None),
    6974: ('De officiis ministrorum', 16, None),
    21380: ('De virginibus', 16, None),
    6967: ('De Spiritu Sancto', 16, None),
    6963: ('Commentarius in Cantica canticorum', 15, None),
    6980: ('Exhortatio virginitatis', 16, None),
}
TXT = {k: C.cc_linhas(k) for k in OBRAS}
NOTA_RE = re.compile(r'^\s*(_{5,}|\d+: \()')


def chunk(L, i):
    """Bloco (separado por linhas em branco) que contém a linha i, com o bloco de notas de Migne que o segue."""
    a = i
    while a > 0 and L[a - 1].strip():
        a -= 1
    b = i
    while b + 1 < len(L) and L[b + 1].strip():
        b += 1
    j = b + 1
    while j < len(L) and not L[j].strip():
        j += 1
    if j < len(L) and NOTA_RE.match(L[j]):
        k = j
        while k + 1 < len(L) and L[k + 1].strip():
            k += 1
        b = k
    return a, b


def achar(idno, padrao, depois=0):
    """Primeira linha (a partir de `depois`) que casa com o padrão."""
    for i in range(depois, len(TXT[idno])):
        if re.search(padrao, TXT[idno][i]):
            return i
    raise SystemExit(f'{idno}: «{padrao}» não achado')


# (idno, linha-âncora, [capítulos de Josué], descrição curta do assunto)
# as âncoras foram achadas por palavra-chave (ver hits) e conferidas lendo o parágrafo.
PASSAGENS = [
    (6965, 3488, [2], 'Raab, a «meretriz» figura da Igreja (Js 2,1)'),
    (6965, 6788, [1], '«terram repromissionis in Jesu Nave»'),
    (6965, 6809, [5], 'o chefe do exército do Senhor (Js 5,14)'),
    (6965, 9830, [2, 6], 'o bom samaritano: Jericó como figura do mundo; os espiões e Raab (Js 2) e a queda de Jericó (Js 6,1.20)'),
    (6965, 13159, [2], 'Raab e os espiões (Js 2,1 ss.)'),
    (6965, 15281, [10], 'o sol e a lua parados (Js 10,12)'),
    (21369, 50, [5, 6], 'Josué vence com as sete trombetas sacerdotais e reconhece o chefe do exército celeste'),
    (21369, 4865, [5], '«tira o calçado»: Moisés e Josué não são o esposo (Js 5,15)'),
    (21369, 8110, [9, 10], 'Josué, os cinco reis e os gabaonitas (Js 10,22 ss.; Js 9)'),
    (21369, 9774, [5, 6], 'Josué reconheceu o chefe do exército celeste; as sete trombetas (Js 5,14; 6)'),
    (21369, 9796, [2], 'Raab compreendeu o mistério celeste (Js 2; Sl 86,4)'),
    (6974, 2162, [9], 'Josué não destruiu os gabaonitas, que o enganaram, mas os submeteu (Js 9,20 ss.)'),
    (6974, 3106, [10], 'a fortaleza de Josué contra os cinco reis; o sol parado diante de Gabaon (Js 10)'),
    (6974, 5628, [3, 10], 'Josué discípulo de Moisés; as águas do Jordão (Js 3,15 ss.) e o sol parado (Js 10,12-13)'),
    (6974, 6089, [6, 7, 10], 'Jericó e a avareza: Acã (Js 6–7); «Josué que deteve o sol não pôde deter a avareza» (Js 10,12)'),
    (6974, 7516, [9], 'a fraude no contrato: Josué e os gabaonitas (Js 9,3-15)'),
    (21380, 870, [5], 'Josué reconheceu o chefe do exército celeste (Js 5,14)'),
    (21380, 1441, [2], 'Raab foi meretriz, mas depois de crer encontrou a salvação (Js 2,9 ss.)'),
    (6967, 175, [5], '«És dos nossos ou dos adversários?» (Js 5,13-14)'),
]
# fim explícito (linha) onde o parágrafo continua depois do bloco de notas de Migne
FIM = {(6965, 6809): 6824, (6965, 9830): 9856, (6965, 13159): 13175, (6965, 15281): 15296,
       (6974, 5628): 5665, (6974, 6089): 6113, (21369, 8110): 8119}


def rotulo(idno, a):
    nome, vol, _ = OBRAS[idno]
    col = C.ultima_col(TXT[idno], a)
    return f'Ambrósio, {nome}, PL {vol}, col. {col}' if col else f'Ambrósio, {nome}, PL {vol}'


por_cap = {c: [] for c in C.CAPS}
for idno, ancora, caps, desc in PASSAGENS:
    L = TXT[idno]
    a, b = chunk(L, ancora)
    if (idno, ancora) in FIM:
        b = FIM[(idno, ancora)]
    if idno == 6974 and ancora == 7516:
        # o contrato dos gabaonitas ocupa vários blocos até a nota «(Josue IX, 15 et seq.)»
        b = chunk(L, achar(6974, r'Josue IX, 15', ancora))[1]
    # junta ao bloco o precedente quando ele só tem a marca de coluna ou o número do parágrafo
    seg = C.cortar(L, a, b + 1)
    for c in caps:
        por_cap[c].append((idno, a, rotulo(idno, a), desc, seg))

n_arq = 0
for cap in C.CAPS:
    ps = sorted(por_cap[cap], key=lambda x: (x[0], x[1]))
    if not ps:
        continue
    corpo = '\n\n'.join(f'**[{r}: {d}]**\n\n{s}' for _, _, r, d, s in ps)
    vols = sorted({OBRAS[p[0]][1] for p in ps})
    obras = '; '.join(sorted({OBRAS[p[0]][0] for p in ps}))
    campos = {
        'Autor': 'Santo Ambrósio de Milão (c. 340–397)',
        'Obra': f'passagens sobre Josué em: {obras}',
        'Passagem': f'Js {cap}; ' + '; '.join(p[2].replace('Ambrósio, ', '') for p in ps),
        'Edição': ' e '.join(f'PL {v}' for v in vols) + ' (Migne, Patrologia Latina; texto revisto do Corpus Corporum; as colunas estão no rótulo de cada trecho)',
        'Fonte': 'https://mlat.uzh.ch/ (Corpus Corporum, PL): idno ' + ', '.join(str(i) for i in sorted({p[0] for p in ps}))
                 + ' (texto: https://mlat.uzh.ch/php_modules/download.php?idno=<idno>&type=file-txt)',
        'Cobre': 'só os parágrafos de outras obras em que Ambrósio comenta ou cita este capítulo (corte por palavra-chave)',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Corte APROXIMADO, por palavra-chave: cada trecho é o parágrafo inteiro em que Ambrósio cita Josué, com as notas de Migne; o parágrafo pode tratar também de outras coisas. '
            'Ambrósio não tem comentário contínuo a Josué.')
    C.gravar(cap, 'ambrosio-passagens-sobre-josue', 'Santo Ambrósio, passagens sobre Josué', campos, corpo, nota)
    n_arq += 1
    print(f'Js {cap:2d}: {len(ps)} trecho(s) {len(corpo)//1024} KB')
# pistas: citações que não deu para cortar ou que tocam o capítulo de passagem
C.pista(5, 'ambrosio', 'Ambrósio, In Cantica canticorum (PL 15, 1947B, nota «Josue V, 16»): a ordem «solve calceamentum» (Js 5,15); texto idno 6963')
C.pista(18, 'ambrosio', 'Ambrósio, Exhortatio virginitatis (PL 16, 347C, nota «Josue XVIII, 10»): a sorte lançada em Silo (Js 18,10); texto idno 6980')
C.pista(14, 'ambrosio', 'Ambrósio, De officiis ministrorum I (PL 16, col. 0161A): «Josue, Caleb et aliorum exploratorum exemplis», sobre honesto e útil: é Nm 13–14; Js 14,6-12 de passagem; idno 6974')
C.pista(1, 'ambrosio', 'Ambrósio, De officiis I (PL 16, col. 0129B-C, §98): «Jesus Nave... ad Legis scientiam Moysi copula» (discípulo de Moisés, Js 1,1; Ex 33,11); idno 6974')
C.gravar_extras('ambrosio')
print(n_arq, 'arquivos')
C.finalizar()
