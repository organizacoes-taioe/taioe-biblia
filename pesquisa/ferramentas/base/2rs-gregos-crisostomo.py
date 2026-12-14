"""São João Crisóstomo (e atribuídos) sobre Elias e Eliseu em II Reis (a subida de Elias, 2 Rs 1–2): as três homilias sobre Elias (PG 50, 51, 56) e os sermões In ascensionem (PG 50, 52), por capítulo (NV).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 2rs-gregos-crisostomo.py

PDFs da pasta John Chrysostom_PG 47-64 da «Ψηφιακή Πατρολογία» (khazarzar fora do ar em 12/2026; cópia do Wayback Machine de 2024). As três homilias sobre Elias (In Eliam prophetam, In Heliam et viduam,
In sanctos Petrum et Heliam) tratam de 1 Rs 17–19 (ver 1rs-gregos-crisostomo.py) e aqui só entram as janelas que tocam a subida de Elias e Eliseu (motor G.extrair, regras REGRAS_2RS; já lidas de cache/1reis/cris-*.pdf.txt).
Os sermões «In ascensionem» (Sermo 1–5, In ascensionem domini nostri Jesu Christi, In Christi ascensionem; PG 50, 52) comparam a Ascensão de Cristo com a de Elias: janelas idem. Nenhuma obra de Crisóstomo
é comentário de II Reis (o índice da pasta, de 398 PDFs, não traz homilia sobre Eliseu, Naamã, Ezequias, Josias ou Jehu; In illud Vidi Dominum, sobre Ozias, está em 2rs-gregos-padres.py).
"""
import os, re, sys, urllib.parse as up
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2reis_gregos as G, _2reis_comum as C

PASTA = 'John Chrysostom_PG 47-64'
WBB = 'http://web.archive.org/web/2024id_/http://khazarzar.skeptik.net/pgm/PG_Migne/' + up.quote(PASTA) + '/'
NOTA = ('Trechos de máquina: a janela em volta de cada ocorrência (entre «[…]» quando o corte é no meio da frase). Texto da «Ψηφιακή Πατρολογία» (Univ. do Egeu) da PG (domínio público); as marcas «50.727» são '
        'colunas; hifens e espaços no meio de palavras são da digitação. Homilia, não comentário versículo a versículo; algumas atribuídas ou espúrias (conferir).')
HOMS = [('cris-elias.pdf.txt', 'In Eliam prophetam (PG 56, espúria)', 'In Eliam prophetam.pdf'), ('cris-elias-vidua.pdf.txt', 'In Heliam et viduam (PG 51)', 'In Heliam et viduam.pdf'),
        ('cris-petrus-elias.pdf.txt', 'In sanctos Petrum et Heliam (PG 50, atribuída)', 'In sanctos Petrum et Heliam.pdf')]
ASC = [('In Christi ascensionem', 'cris-asc0.pdf'), ('In ascensionem Sermo 1', 'cris-asc1.pdf'), ('In ascensionem Sermo 2', 'cris-asc2.pdf'), ('In ascensionem Sermo 3', 'cris-asc3.pdf'),
       ('In ascensionem Sermo 4', 'cris-asc4.pdf'), ('In ascensionem Sermo 5', 'cris-asc5.pdf'), ('In ascensionem domini nostri Jesu Christi', 'cris-asc6.pdf')]
fontes = []
for arq, tit, pdf in HOMS:
    p = os.path.join(C.CACHES_OUTROS[0], arq)
    if os.path.exists(p):
        fontes.append((C.ler(p), tit, C.khazarzar_url(PASTA, pdf), WBB + up.quote(pdf)))
for nome, arq in ASC:
    pdf = nome + '.pdf'
    if not os.path.exists(C.caminho(arq) + '.txt'):
        try:
            C.baixar(WBB + up.quote(pdf), arq, minimo=500)
        except Exception as e:
            print('falhou', nome, e)
            continue
    fontes.append((C.ler(C.caminho(arq) + '.txt') if os.path.exists(C.caminho(arq) + '.txt') else '\n'.join(C.pdf_linhas(arq)), nome, C.khazarzar_url(PASTA, pdf), WBB + up.quote(pdf)))
print(len(fontes), 'obras')
ARQ = {}
for t, tit, url, wb in fontes:
    por = G.extrair(t)
    print(f'{tit[:50]:50s}', {c: len(v) for c, v in sorted(por.items())})
    for cap in sorted(por):
        if cap in C.CAPS:
            ARQ.setdefault(cap, []).append((tit, url, wb, G.blocos_de(t, tit, por, cap)))
n = 0
for cap, obras in sorted(ARQ.items()):
    corpo, titulos, urls = [], [], []
    for tit, url, wb, blocos in obras:
        titulos.append(tit); urls.append(url + f' (cópia do Wayback: {wb})'); corpo += blocos
    campos = {'Autor': 'São João Crisóstomo (c. 349–407; obras atribuídas: conferir)', 'Obra': '; '.join(titulos), 'Passagem': f'2 Rs {cap} (trechos que citam ou recordam o episódio; por palavra-chave ou citação da LXX)',
              'Edição': 'PG 50, 51, 52 e 56 (marcas «NN.xxx» no texto = coluna)', 'Fonte': ' | '.join(urls),
              'Cobre': f'só {len(corpo)} trecho(s) das homilias sobre Elias e dos sermões sobre a Ascensão que tocam este capítulo (janelas; não é comentário contínuo)', 'Oriental': 'sim', 'Língua': 'grc'}
    C.gravar(cap, 'crisostomo-elias-e-ascensao', 'São João Crisóstomo: Elias e a Ascensão, passagens sobre II Reis', campos, '\n\n'.join(corpo), NOTA)
    n += 1
    print(f'2 Rs {cap}: {len(corpo)} trechos')
for cap in C.CAPS:
    if cap not in ARQ:
        C.ausente(cap, 'gregos-crisostomo', 'Crisóstomo: nenhuma homilia sobre Elias ou a Ascensão (nem outra obra varrida) toca este capítulo; Crisóstomo não deixou comentário nem homilia sobre II Reis.')
C.pista(5, 'gregos-crisostomo', 'Crisóstomo, Hom. in Matth. e In Ioh. (Naamã e o batismo; Lc 4,27), Hom. in Gen.: não varridos (volumes grandes da PG 57–59, 54, 53).')
C.pista(19, 'gregos-crisostomo', 'Crisóstomo, Hom. in Ps. 9–11 e In Is. 36–37 (comentário a Isaías atribuído; PG 56): Ezequias e Senaquerib; não varridos.')
C.pista(2, 'gregos-crisostomo', 'Crisóstomo, De sacerdotio III e In Eliam: Elias e Eliseu, o manto (melote); não varridos além das obras listadas.')
C.gravar_extras('gregos-crisostomo')
C.finalizar()
for _, arq in ASC:
    C.apagar(arq)
