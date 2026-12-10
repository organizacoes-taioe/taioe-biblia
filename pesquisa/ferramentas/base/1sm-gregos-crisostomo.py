"""São João Crisóstomo: De Anna sermones 1–5 (PG 54, 631–676; 1 Sm 1–2) e De Davide et Saule homiliae 1–3 (PG 54, 676–708; 1 Sm 24 e 26, com 17–18 na Hom. 1).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1sm-gregos-crisostomo.py

PDFs «De Anna i.pdf» (os 5 sermões) e «De Davide et Saule.pdf» da pasta John Chrysostom_PG 47-64 da «Ψηφιακή Πατρολογία» (khazarzar; domínio fora do ar em
12/2026, baixados da cópia do Wayback Machine de 2024; cache cris-anna.pdf, cris-davide-saul.pdf). O PDF traz as colunas «54.NNN» no texto.
Sermões e homilias separados por «ΛΟΓΟΣ/ΟΜΙΛΙΑ …ʹ»; as partes das homilias, por «αʹ.», «βʹ.»…
MAPA (lido do conteúdo e conferido pela LXX, C.pontuar): Anna 1–2 → 1 Sm 1; Anna 3 → 1 Sm 1–2 (Ana, o desmame de Samuel; a LXX dá 1 Sm 2 também); Anna 4–5 → 1 Sm 1–2 só em parte (o tema é a assiduidade
à igreja; Ana serve de exemplo de oração; os 4-gramas da LXX batem com 1 Sm 2). Davide e Saule 1: §β → 1 Sm 17–18 (os benefícios de Davi a Saul), §γ → 18, §δ–ε → 24 (a gruta; também 26 em §δ);
Hom. 2 → 24; Hom. 3 → 24 e 26.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1samuel_comum as C
import urllib.parse as up

PASTA = 'John Chrysostom_PG 47-64'
WB = 'http://web.archive.org/web/2024id_/http://khazarzar.skeptik.net/pgm/PG_Migne/' + up.quote(PASTA) + '/'


def pecas(nome, arq):
    U = C.khazarzar_url(PASTA, arq)
    C.baixar(WB + up.quote(arq), nome, minimo=1000)
    L = C.pdf_linhas(nome)
    idx = [i for i, l in enumerate(L) if re.match(r'^(\d+\.\d+ )?(ΛΟΓΟΣ|ΟΜΙΛΙΑ)\s', l)]
    idx.append(len(L))
    return U, ['\n'.join(L[a:b]) for a, b in zip(idx, idx[1:])]


def secoes(txt):
    return re.split(r'\n(?=[α-ωϛ]+ʹ\. )', txt)


NOTA = ('Transcrição da «Ψηφιακή Πατρολογία» (Univ. do Egeu) da PG 54 (domínio público); as marcas «54.NNN» são as colunas da PG; hifens e espaços no meio de palavras são da digitação. '
        'Crisóstomo prega aqui para a assembleia de Antioquia; o texto é uma homilia, não um comentário versículo a versículo.')
BASE = {'Autor': 'São João Crisóstomo (c. 349–407)', 'Edição': 'PG 54', 'Oriental': 'sim', 'Língua': 'grc'}

# ---- De Anna
UA, A = pecas('cris-anna.pdf', 'De Anna i.pdf')
assert len(A) == 5, len(A)
MAPA_A = {1: [1], 2: [1], 3: [1, 2], 4: [1, 2], 5: [1, 2]}
ASSUNTO = {1: 'o jejum, a providência e o amor dos pais; no fim, Ana', 2: 'a fé e a sabedoria de Ana', 3: 'Ana e o desmame de Samuel',
           4: 'contra os que abandonam as assembleias e vão aos teatros (Ana como exemplo)', 5: 'contra os que só vêm à igreja nas festas (Ana como exemplo)'}
for cap in (1, 2):
    ns = [n for n, cs in MAPA_A.items() if cap in cs]
    corpo = '\n\n'.join(f'**[Crisóstomo, De Anna, sermão {n}: {ASSUNTO[n]}]**\n\n{A[n - 1]}' for n in ns)
    C.gravar(cap, 'crisostomo-de-anna', 'São João Crisóstomo, De Anna sermones 1–5',
             {**BASE, 'Obra': 'De Anna sermones 1–5 (Εἰς τὴν Ἄνναν)', 'Passagem': f'1 Sm {cap}; sermões ' + ', '.join(map(str, ns)), 'Edição': 'PG 54, 631–676',
              'Fonte': UA + ' (domínio fora do ar em 12/2026; cópia do Wayback Machine: ' + WB + up.quote('De Anna i.pdf') + ')',
              'Cobre': ('os sermões inteiros; ' + ('1–3 tratam de Ana (1 Sm 1); 4 e 5 só a usam como exemplo' if cap == 1 else
                        'o sermão 3 e, em parte, 4–5 (o cântico de Ana, 1 Sm 2,1-10, e o desmame de Samuel); capítulo aproximado'))}, corpo, NOTA)
    print('Anna', cap, ns)

# ---- De Davide et Saule
UD, D = pecas('cris-davide-saul.pdf', 'De Davide et Saule.pdf')
assert len(D) == 3, len(D)
S1 = secoes(D[0])  # [0] = cabeçalho/argumento, depois αʹ…εʹ
print('Hom.1 seções', len(S1))


def sec(h, letras):
    # as seções vêm por ordem: [0]=título; αʹ=1 … εʹ=5
    ordem = 'αβγδε'
    return '\n'.join(S1[ordem.index(x) + 1] for x in letras)


PLAN = {
    17: [('Hom. 1, §β (os benefícios de Davi a Saul: Golias)', sec(1, 'β'), 'Hom. 1, §β')],
    18: [('Hom. 1, §β–γ (Davi e Saul depois de Golias; as perseguições de Saul)', sec(1, 'βγ'), 'Hom. 1, §β–γ')],
    24: [('Hom. 1, §δ–ε (a gruta; Davi poupa Saul)', sec(1, 'δε'), 'Hom. 1, §δ–ε'), ('Hom. 2 inteira', D[1], 'Hom. 2'), ('Hom. 3 inteira', D[2], 'Hom. 3')],
    26: [('Hom. 1, §δ (a clemência de Davi)', sec(1, 'δ'), 'Hom. 1, §δ'), ('Hom. 3 inteira', D[2], 'Hom. 3')],
}
for cap, itens in PLAN.items():
    corpo = '\n\n'.join(f'**[Crisóstomo, De Davide et Saule, {t}]**\n\n{x}' for t, x, _ in itens)
    C.gravar(cap, 'crisostomo-de-davide-et-saule', 'São João Crisóstomo, De Davide et Saule homiliae 1–3',
             {**BASE, 'Obra': 'De Davide et Saule homiliae 1–3', 'Passagem': f'1 Sm {cap}; ' + '; '.join(r for _, _, r in itens), 'Edição': 'PG 54, 676–708',
              'Fonte': UD + ' (domínio fora do ar em 12/2026; cópia do Wayback Machine: ' + WB + up.quote('De Davide et Saule.pdf') + ')',
              'Cobre': 'as partes das homilias que tratam deste capítulo (corte por seção «αʹ…»; aproximado: as homilias 2 e 3 tratam de 1 Sm 24 e 26 em conjunto, com digressões contra os teatros)'},
             corpo, NOTA)
    print('Davide', cap, [r for _, _, r in itens])
C.gravar_extras('gregos-crisostomo')
C.finalizar()
