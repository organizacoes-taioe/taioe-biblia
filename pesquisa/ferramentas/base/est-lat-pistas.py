"""Pistas do grupo lat para Ester: paralelos (com base pronta em outros livros), obras não acessíveis e os ausentes (Caetano, Beda, Hugo de S. Caro, Lira, Aldelmo…).

    python3 -I -X utf8 pesquisa/ferramentas/base/est-lat-pistas.py

Grava base/_pistas-lat-paralelos.md, base/_pistas-lat-extras.md e base/_ausentes-lat-obras.md. Não baixa nada. Os capítulos citados dos outros livros seguem a NV; livros sem pasta são marcados «SEM base/».
"""
import glob, os, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _ester_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'est-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)
R = C.RAIZ
LAT = ('glossa', 'rabano', 'lapide', 'comestor', 'caetano', 'dionisio', 'beda', 'ambrosio', 'agostinho', 'jeronimo', 'medievais')
P = {
    1: [('judite', 16, '1,1a-1k (o sonho de Mardoqueu, os dois dragões, a fonte; cf. Dn 7; Ap 12)'), ('daniel', 2, '1,1 (Assuero, Susa, o império persa de 127 províncias; Dn 6,2; Esd 4,6)')],
    2: [('genesis', 41, '2,8-20 (a jovem escolhida no harém e a ascensão do estrangeiro na corte; Gn 41; Dn 1,3-21)'), ('1samuel', 9, '2,5-6 (genealogia de Cis, benjaminita; 1 Sm 9,1-2)')],
    3: [('1samuel', 15, '3,1 (Amã «agagita»: Agag, rei de Amalec; 1 Sm 15,8-33)'), ('exodo', 17, '3,1-6 (Amalec e Israel; Ex 17,8-16; Dt 25,17-19)'), ('deuteronomio', 25, '3,1-6 (a memória de Amalec; Dt 25,17-19)'), ('daniel', 3, '3,2-5 (a genuflexão diante do poderoso; Dn 3,1-18)')],
    4: [('judite', 4, '4,1-3 (cilício e cinza; Jdt 4,9-15; Jn 3,5-9)'), ('neemias', 9, '4,1-3.16 (jejum, cilício e cinza; Ne 9,1-3)'), ('genesis', 44, '4,13-14 (Judá intercede; Gn 44,18-34; Mt 10,32-33)')],
    5: [('1reis', 3, '5,1-8 (a rainha diante do rei; 1 Rs 1–2; 10,1-13)'), ('juizes', 4, '5,1-2 (Jael; Jz 4,17-22)')],
    6: [('daniel', 2, '6,1-11 (a insônia do rei e a honra a Mardoqueu; Dn 2,1; 6,19)'), ('genesis', 41, '6,7-11 (José honrado e levado a cavalo; Gn 41,42-43)')],
    7: [('genesis', 40, '7,9-10 (o carrasco enforcado como pagou; Gn 40,19-22; Sl 7,15-17)'), ('daniel', 6, '7,9-10 (os acusadores lançados na cova; Dn 6,25)')],
    8: [('genesis', 41, '8,1-2 (o anel e a dignidade de José; Gn 41,42)'), ('daniel', 6, '8,5-8 (a lei irrevogável dos medos e persas; Dn 6,9.13)')],
    9: [('1samuel', 15, '9,1-16 (os judeus contra os descendentes de Amalec; 1 Sm 15,2-3)'), ('exodo', 17, '9,1-16 (a guerra contra Amalec; Ex 17,14-16)'), ('judite', 16, '9,17-32 (o dia de festa e alegria; Jdt 16,31)')],
    10: [('daniel', 2, '10,3a-3k (a explicação do sonho: a fonte pequena que vira rio; Dn 2,35.44-45)'), ('apocalipse', 12, '10,3a-3k (os dois dragões; Ap 12,3-17)')],
}
for cap, itens in P.items():
    for livro, c, desc in itens:
        d = os.path.join(R, livro, f'{c:03d}', 'base')
        arqs = sorted(os.path.basename(f) for f in glob.glob(os.path.join(d, '*.md')) if not os.path.basename(f).startswith('_') and os.path.basename(f).startswith(LAT))
        if os.path.isdir(d):
            ex = f'; já tem {len(arqs)} arquivo(s) latinos/medievais ({", ".join(a[:-3] for a in arqs[:6])}{"…" if len(arqs) > 6 else ""})' if arqs else '; pasta base/ existe (sem arquivos latinos)'
        else:
            ex = '; SEM base/ nesse capítulo (ainda a fazer)'
        C.pista(cap, 'lat-paralelos', f'Est {cap} ≈ {livro} {c}: {desc} — não copiar a base de lá; ver {livro}/{c:03d}/base/{ex}')

NL = ('Nicolau de Lira, Postilla litteralis super Biblia (Ester): fora do Corpus Corporum e sem PDF limpo conferido; procurar no archive.org («Biblia sacra cum glossa ordinaria et postilla Nicolai de Lyra», '
      'edições do séc. XV–XVII, OCR ruim). Dionísio e Lápide o citam.')
HU = 'Hugo de S. Caro (Hugo de Saint-Cher), Postilla in Esther: só em edições impressas (Veneza, 1600; Lyon, 1645, t. 3); não está no Corpus Corporum nem foi achada digitalizada com texto; procurar no archive.org/Google Books.'
WA = 'Walafrido Estrabão: a Glossa ordinária (atribuída a ele) está em glossa-ordinaria-liber-esther.md (só a parte hebraica); não há comentário próprio a Ester.'
AM = 'Beda (Libri quattuor in principium Genesis, De templo) e Rábano citam Ester como figura da Igreja; não conferido em Beda: sem comentário a Ester no Corpus Corporum (8454–8470: Tobias, Esdras, Samuel, Cântico etc.).'
JE = ('Jerônimo, Praefatio in librum Esther (PL 28; «Librum Esther variis editionibus constat esse vitiatum… de archivis Hebraeorum… verbum e verbo»; os acréscimos postos no fim «quae in Hebraeo non habentur»): '
      'não baixado; Glossa, Lápide e Dionísio o discutem; Comestor e Ruperto o evocam.')
for cap in C.CAPS:
    C.pista(cap, 'lat-extras', NL)
    C.pista(cap, 'lat-extras', HU)
    C.ausente(cap, 'lat-obras', 'Sem comentário a Ester (acessível): Hugo de S. Vítor (Adnotatiunculae não cobrem Ester; não conferido), Angelomo (só Regum), Alcuíno, Isidoro (nada sobre Ester nas Quaestiones), Walafrido (só a Glossa), '
              'Beda (nenhum comentário a Ester no Corpus Corporum 8454–8470: Tobias, Esdras, Samuel, Cântico etc.).')
C.pista(1, 'lat-extras', JE)
C.pista(1, 'lat-extras', WA)
C.pista(1, 'lat-extras', 'Rábano Mauro dedica a obra à imperatriz Ester (c. 834): epístola dedicatória («Praefatio ad Judith Augustam») no arquivo do cap. 1; a rainha Ester como modelo de rainha piedosa.')
C.pista(1, 'lat-extras', 'Ruperto de Deutz, De victoria Verbi Dei VIII, lê Mardoqueu e Amã como dois dragões, a partir do sonho do acréscimo A (1,1a-1k); Lápide (Vg 11–12) e Dionísio (Art. 11–12) comentam o sonho e a conspiração dos eunucos.')
C.pista(3, 'lat-extras', 'Est 3,13a-13h (Vg 13,1-7): o edito de Amã, comentado por Lápide e Dionísio nos arquivos «-vg13» deste capítulo.')
C.pista(4, 'lat-extras', 'Est 4,17a-17kk (Vg 13,8–14,19): as orações de Mardoqueu e de Ester; comentadas por Lápide e Dionísio nos arquivos «-vg13» e «-vg14» deste capítulo (a oração de Ester, Vg 14, serve à liturgia mariana e penitencial).')
C.pista(5, 'lat-extras', 'Est 5,1a-1f.2a-2b (Vg 15,4-19): Ester diante do rei, desfalece e o rei se compadece; a Virgem Maria como Ester (Lápide: «Esther hic repraesentat B. Virginem»; Dionísio): arquivos «-vg15».')
C.pista(8, 'lat-extras', 'Est 8,12a-12cc (Vg 16): o edito de Artaxerxes a favor dos judeus; comentado por Lápide e Dionísio no arquivo «-vg16».')
C.pista(10, 'lat-extras', 'Est 10,3a-3k (Vg 10,4–11,1): a explicação do sonho; Lápide e Dionísio a comentam no Vg 10; Ruperto (VIII, 4 e 26: a pequena fonte que vira rio).')
C.gravar_extras('lat-paralelos')
C.gravar_extras('lat-extras')
C.gravar_extras('lat-obras')
C.finalizar()
G.registrar(C, 'est-lat-pistas.py', 'Pistas: paralelos (1 Sm 15, Ex 17, Gn 41, Dn 6…), Lira, Hugo de S. Caro, Jerônimo; ausentes Beda, Hugo de S. Vítor, Alcuíno, Isidoro', ['_pistas-lat-paralelos', '_pistas-lat-extras', '_ausentes-lat-obras'],
            'só pistas; livros sem pasta marcados «SEM base/»')
