"""Pistas do grupo lat para I Macabeus: paralelos (com base pronta em outros livros), obras não acessíveis e os ausentes (Caetano, Beda, Hugo de S. Caro, Lira, Aldelmo…).

    python3 -I -X utf8 pesquisa/ferramentas/base/1mc-lat-pistas.py

Grava base/_pistas-lat-paralelos.md, base/_pistas-lat-extras.md e base/_ausentes-lat-obras.md. Não baixa nada. Os capítulos citados dos outros livros seguem a NV; livros sem pasta são marcados «SEM base/».
"""
import glob, os, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1macabeus_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), '1mc-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)
R = C.RAIZ
LAT = ('glossa', 'rabano', 'lapide', 'comestor', 'caetano', 'dionisio', 'beda', 'ambrosio', 'agostinho', 'jeronimo', 'medievais')
P = {
    1: [('daniel', 8, '1,1-9 (Alexandre e a divisão do reino em quatro; Dn 8,5-8.21-22; 11,3-4)'), ('daniel', 11, '1,10-64 (Antíoco Epifânio, o templo profanado, a abominação da desolação; Dn 11,21-35; 9,27; 12,11)')],
    2: [('numeros', 25, '2,24-26 (o zelo de Matatias é o de Fineias; Nm 25,6-13)'), ('1reis', 19, '2,58 (Elias, pelo zelo, foi levado ao céu; 1 Rs 19,10.14)'), ('genesis', 22, '2,52 (Abraão achado fiel na prova; Gn 22; Eclo 44,20)')],
    3: [('juizes', 7, '3,18-19 (a vitória não depende do número; Jz 7,2-7; 1 Sm 14,6)'), ('1samuel', 17, '3,3-4 (Judas como leão e o campeão que vem de longe; 1 Sm 17)')],
    4: [('2cronicas', 29, '4,36-58 (purificação e dedicação do templo; 2 Cr 29,15-36; 1 Rs 8)'), ('exodo', 14, '4,9 (lembrar como foram salvos no mar Vermelho; Ex 14)')],
    5: [('genesis', 25, '5,3-5 (Edom e Esaú; Gn 25; 36)')],
    6: [('2reis', 19, '6,1-16 (Antíoco ferido pela notícia da derrota; 2 Rs 19,7)')],
    7: [('2reis', 19, '7,41-42 (o anjo do Senhor feriu o campo assírio; 2 Rs 19,35)'), ('1samuel', 17, '7,47 (a cabeça e a mão do inimigo cortadas; 1 Sm 17,51-54)')],
    8: [('deuteronomio', 7, '8,17-20 (aliança com um povo estrangeiro; Dt 7,2-4)')],
    9: [('2samuel', 1, '9,21 («Como caiu o poderoso»; 2 Sm 1,19.25.27)'), ('genesis', 49, '9,18-22 (a morte de Judas, o «leãozinho»; Gn 49,9-10)')],
    13: [('2reis', 23, '13,25-30 (o mausoléu de Simão em Modin)')],
    14: [('1reis', 5, '14,12 (cada um sob a sua videira e figueira; 1 Rs 5,5 [4,25]; Mq 4,4; Zc 3,10)'), ('2samuel', 7, '14,41 (Simão chefe e sumo sacerdote «até que surja um profeta fiel»; 2 Sm 7; Dt 18,15)')],
    16: [('2reis', 15, '16,23-24 (o resto dos atos de João Hircano; crônicas dos reis; 2 Rs 15,36)')],
}
for cap, itens in P.items():
    for livro, c, desc in itens:
        d = os.path.join(R, livro, f'{c:03d}', 'base')
        arqs = sorted(os.path.basename(f) for f in glob.glob(os.path.join(d, '*.md')) if not os.path.basename(f).startswith('_') and os.path.basename(f).startswith(LAT))
        if os.path.isdir(d):
            ex = f'; já tem {len(arqs)} arquivo(s) latinos/medievais ({", ".join(a[:-3] for a in arqs[:6])}{"…" if len(arqs) > 6 else ""})' if arqs else '; pasta base/ existe (sem arquivos latinos)'
        else:
            ex = '; SEM base/ nesse capítulo (ainda a fazer)'
        C.pista(cap, 'lat-paralelos', f'1 Mc {cap} ≈ {livro} {c}: {desc} — não copiar a base de lá; ver {livro}/{c:03d}/base/{ex}')

NL = ('Nicolau de Lira, Postilla litteralis super Biblia (Macabeus): fora do Corpus Corporum (o idno 8971–8973 são só os prólogos) e sem PDF limpo conferido; procurar no archive.org («Biblia sacra cum glossa ordinaria et postilla Nicolai de Lyra», '
      'edições do séc. XV–XVII, OCR ruim). Dionísio e Lápide o citam.')
HU = 'Hugo de S. Caro (Hugo de Saint-Cher), Postilla in libros Machabaeorum: só em edições impressas (Veneza, 1600; Lyon, 1645, t. 3); não está no Corpus Corporum nem foi achada digitalizada com texto; procurar no archive.org/Google Books.'
GL = ('Glossa ordinária (PL 113): o Corpus Corporum (idnos 8945–8970, «Anselmus Laudunensis et schola») NÃO tem «Liber Machabaeorum»; a Glossa de Migne vai de Gênesis a Jó, Salmos, Provérbios, Eclesiastes, Sabedoria, Eclesiástico, Isaías, Esdras, Neemias, Tobias, Judite e Ester, sem Macabeus. '
      'A Glossa aos Macabeus, se existir, só nas edições antigas (Biblia sacra cum glossa ordinaria, Antuérpia, 1617, t. 3) no archive.org.')
HS = ('Hugo de S. Vítor, De scripturis et scriptoribus sacris (PL 175, Corpus 11061): lista os Macabeus entre os livros do AT (cânon e ordem), sem comentário; as Adnotationes elucidatoriae dele não cobrem os Macabeus. '
      'Texto no cache (cc_11061.txt): procurar «Machab».')
JD = ('Jerônimo, Commentaria in Danielem (PL 25, Corpus 21346): o comentário a Dn 8 e 11 identifica Antíoco Epifânio e conta os fatos de 1 Mc 1–6 (a profanação do templo, a ordem de Antíoco, Matatias e os Macabeus, Dn 11,32-35); '
      'ver as remissões em _pistas-lat-citacoes (4 só nesta obra) e o texto inteiro no cache.')
JO = ('Josefo, Antiquitates Iudaicae XII–XIII (e Bellum I, 1–2): a história do mesmo período, que os latinos (Rábano, Dionísio, Lápide, Comestor) citam muito; texto latino da Vetus Latina/Cassiodoro, não baixado (a pesquisa de cada capítulo pode buscá-lo no archive.org).')
WA = 'Walafrido Estrabão: a Glossa ordinária (atribuída a ele) não tem Macabeus no Corpus; sem comentário próprio.'
for cap in C.CAPS:
    C.pista(cap, 'lat-extras', NL)
    C.pista(cap, 'lat-extras', HU)
    C.ausente(cap, 'lat-obras', 'Sem comentário a I Macabeus: Caetano (In omnes authenticos historiales libros, 1533: encerra os livros históricos com Ester e diz que Judite, Tobias e Macabeus são «apochrypha» e «non exponemus»: '
              'OCR conferido, cache/1samuel/caetano_1533_djvu.txt l. 46388–46395); Beda (no Corpus 8454–8470: nenhum sobre Macabeus); Hugo de S. Vítor (só lista o livro; ver _pistas-lat-extras); '
              'Alcuíno, Angelomo, Walafrido, Haimo (nada sobre Macabeus); Glossa ordinária (PL 113 não inclui os Macabeus; Corpus 8945–8970 sem «Liber Machabaeorum»); Isidoro (só o prólogo e II Mc 7).')
C.pista(1, 'lat-extras', GL)
C.pista(1, 'lat-extras', HS)
C.pista(1, 'lat-extras', WA)
C.pista(1, 'lat-extras', JD)
C.pista(1, 'lat-extras', JO)
C.pista(1, 'lat-extras', 'Jerônimo, Prologus galeatus (PL 28; «Machabaeorum primum librum Hebraicum reperi, secundus Graecus est»): o único texto antigo sobre o original hebraico perdido; Rábano (prólogo), Lápide (Prolegomena) e Dionísio (Prologus) o discutem.')
C.pista(2, 'lat-extras', 'I Mc 2: o zelo de Matatias e de Fineias (Nm 25) e a questão de lutar no sábado (2,29-41): Dionísio (Art. 2) e Lápide discutem se era lícito defender-se no sábado; Rábano (cap. 2) lê Matatias como figura de Cristo.')
C.pista(8, 'lat-extras', 'I Mc 8: a aliança com os romanos; Ruperto de Deutz, De victoria Verbi Dei X, 26 (base/ruperto-…): os Macabeus não deviam tê-la feito; ver também Lápide e Dionísio (Art. 8).')
C.pista(13, 'lat-extras', 'I Mc 13,25-30 (o monumento de Simão em Modin com sete pirâmides): Lápide e Rábano (cap. 13) comentam as pirâmides como figura dos sete irmãos e da Igreja.')
C.gravar_extras('lat-paralelos')
C.gravar_extras('lat-extras')
C.gravar_extras('lat-obras')
C.finalizar()
G.registrar(C, '1mc-lat-pistas.py', 'Pistas: paralelos (Dn 8 e 11, Nm 25, 2 Sm 1, 2 Rs 19), Lira, Hugo de S. Caro, Glossa, Josefo, Jerônimo; ausentes Caetano, Beda, Hugo, Alcuíno, Isidoro', ['_pistas-lat-paralelos', '_pistas-lat-extras', '_ausentes-lat-obras'],
            'só pistas; livros sem pasta marcados «SEM base/»')
