"""Pistas do grupo lat para Judite: paralelos (com base pronta em outros livros), obras não acessíveis e os ausentes (Caetano, Beda, Hugo de S. Caro, Lira, Aldelmo…).

    python3 -I -X utf8 pesquisa/ferramentas/base/jdt-lat-pistas.py

Grava base/_pistas-lat-paralelos.md, base/_pistas-lat-extras.md e base/_ausentes-lat-obras.md. Não baixa nada. Os capítulos citados dos outros livros seguem a NV; livros sem pasta são marcados «SEM base/».
"""
import glob, os, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _judite_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'jdt-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)
R = C.RAIZ
LAT = ('glossa', 'rabano', 'lapide', 'comestor', 'caetano', 'dionisio', 'beda', 'ambrosio', 'agostinho', 'jeronimo', 'medievais')
P = {
    1: [('2reis', 19, '1,1-16 (Nabucodonosor «rei dos assírios em Nínive»; Senaquerib e o cerco de Jerusalém; 2 Rs 18–19; Is 36–37)'), ('genesis', 10, '1,1 (Nínive, Nembrot e Assur; Gn 10,8-12)')],
    2: [('2reis', 19, '2,1-27 (a campanha assíria e a soberba do rei; 2 Rs 18,19-35; 19,10-13; Is 10,5-19)'), ('genesis', 10, '2,23-25 (Társis, Ismael, Madiã; Gn 10; 25)')],
    3: [('2reis', 18, '3,1-10 (a rendição das cidades e dos reis diante do inimigo; 2 Rs 18,13-16)')],
    4: [('2reis', 19, '4,1-15 (o povo e o sumo sacerdote clamam; Ezequias no templo; 2 Rs 19,1-19)'), ('neemias', 9, '4,9-15 (jejum, cilício e cinza; Ne 9,1-3; Jn 3,5-9; Est 4,1-3)'), ('josue', 7, '4,9-12 (cinza sobre a cabeça; Js 7,6)')],
    5: [('genesis', 11, '5,6-9 (Aquior conta a história dos hebreus: Ur, Harã, Abraão; Gn 11,31–12,5)'), ('exodo', 14, '5,10-14 (o Egito, o mar Vermelho, o maná e a água do rochedo; Ex 14–17)'), ('numeros', 21, '5,15-18 (Amorreus e a terra prometida; Nm 21)')],
    6: [('2reis', 19, '6,1-9 (a ameaça de Holofernes e a resposta; 2 Rs 19,10-13.32-34)'), ('exodo', 14, '6,2.9 (quem é deus senão Nabucodonosor? Ex 5,2; 14,13-14)')],
    7: [('numeros', 20, '7,12-20 (a falta de água e a sede do povo; Nm 20,2-13; Ex 17,1-7)'), ('2reis', 18, '7,24-32 (o cerco e a rendição em cinco dias; 2 Rs 18,13–19,37)')],
    8: [('genesis', 22, '8,25-27 (Deus prova como provou Abraão, Isaac e Jacó; Gn 22; 31; Dt 8,2)'), ('deuteronomio', 8, '8,25-27 (a prova no deserto; Dt 8,2.16; Tb 12,13)'), ('numeros', 14, '8,12-17 (não ponhais prazo a Deus; Nm 14,22; 20,12; Dt 6,16)')],
    9: [('genesis', 34, '9,2-4 (Simeão vinga Dina; Gn 34; 49,5-7)'), ('exodo', 15, '9,7-8.14 (Deus «que esmaga as guerras»; Ex 15,3; Sl 33[32],16-19)')],
    10: [('genesis', 24, '10,1-10 (a bela mulher que sai da cidade pela porta; Gn 24,16; 12,11-15; Est 2,7)')],
    11: [('1samuel', 25, '11,1-23 (a mulher sábia que pacifica o chefe e prediz o futuro; 1 Sm 25,23-35; 2 Sm 14,1-20; 20,16-22)'), ('genesis', 12, '11,16-19 (Abraão e Sara diante do poderoso: Gn 12,10-20)')],
    12: [('genesis', 39, '12,10-20 (o banquete e o desejo do senhor pela serva; Gn 39,7-12; Est 5,1-8)')],
    13: [('juizes', 4, '13,6-10 (a mulher que mata o chefe inimigo, Jael e Sísara; Jz 4,17-22; 5,24-27)'), ('1samuel', 17, '13,10.19 (Davi corta a cabeça de Golias; 1 Sm 17,45-51)'), ('juizes', 9, '13,10.19 (a mulher e a pedra de moinho; Jz 9,53-54)')],
    14: [('2samuel', 20, '14,1-10 (a cabeça pendurada nos muros; 2 Sm 20,21-22; 1 Sm 31,10; 2 Rs 10,6-8)'), ('esdras', 6, '14,5-10 (Aquior vê a cabeça de Holofernes, crê e se circuncida; Gn 17,10-14; Rt 1,16)')],
    15: [('juizes', 7, '15,1-7 (o pânico do acampamento inimigo e a perseguição; Jz 7,19-25; 1 Sm 14,15-23; 2 Rs 7,6-7)'), ('2reis', 19, '15,1-7 (o exército assírio em fuga; 2 Rs 19,35-36)')],
    16: [('exodo', 15, '16,1-17 (cântico de Judite e cântico de Moisés; Ex 15,1-18; Sl 33[32]; 96[95],1)'), ('juizes', 5, '16,1-17 (o cântico de Débora e Barac; Jz 5; Lc 1,46-55)'), ('1samuel', 2, '16,1-17 (a oração de Ana; 1 Sm 2,1-10)'), ('salmos', 33, '16,1-17 (o louvor ao Deus que quebra as guerras; Sl 33; 98; 149)')],
}
for cap, itens in P.items():
    for livro, c, desc in itens:
        d = os.path.join(R, livro, f'{c:03d}', 'base')
        arqs = sorted(os.path.basename(f) for f in glob.glob(os.path.join(d, '*.md')) if not os.path.basename(f).startswith('_') and os.path.basename(f).startswith(LAT))
        if os.path.isdir(d):
            ex = f'; já tem {len(arqs)} arquivo(s) latinos/medievais ({", ".join(a[:-3] for a in arqs[:6])}{"…" if len(arqs) > 6 else ""})' if arqs else '; pasta base/ existe (sem arquivos latinos)'
        else:
            ex = '; SEM base/ nesse capítulo (ainda a fazer)'
        C.pista(cap, 'lat-paralelos', f'Jdt {cap} ≈ {livro} {c}: {desc} — não copiar a base de lá; ver {livro}/{c:03d}/base/{ex}')

NL = ('Nicolau de Lira, Postilla litteralis super Biblia (Judite): fora do Corpus Corporum (o idno 8971–8973 são só os prólogos) e sem PDF limpo conferido; procurar no archive.org («Biblia sacra cum glossa ordinaria et postilla Nicolai de Lyra», '
      'edições do séc. XV–XVII, OCR ruim). Dionísio e Lápide o citam (Dionísio, cap. 10–11, sobre se o adorno e a fala de Judite a Holofernes eram lícitos).')
HU = 'Hugo de S. Caro (Hugo de Saint-Cher), Postilla in Judith: só em edições impressas (Veneza, 1600; Lyon, 1645, t. 3 ou 4); não está no Corpus Corporum nem foi achada digitalizada com texto; procurar no archive.org/Google Books.'
AL = ('Aldelmo de Malmesbury, De virginitate (prosa), cap. sobre Judite entre as virgens e viúvas do AT (PL 89, 103–162; ed. Ehwald, MGH Auct. ant. 15): não achado no Corpus Corporum por varredura dos idnos próximos de Beda/Hildefonso; '
      'procurar no archive.org (MGH) ou na Wikisource latina.')
WA = 'Walafrido Estrabão: a Glossa ordinária (atribuída a ele) está em glossa-ordinaria-liber-judith.md; não há comentário próprio a Judite.'
AM = 'Ambrósio (De viduis, De officiis), Agostinho e Jerônimo (cartas à viúva) apontam Judite como modelo de viúva casta; não conferido: procurar nos textos deles pelo nome «Judith» (ver também _pistas-lat-citacoes, só com remissão numerada).'
JE = ('Jerônimo, Praefatio in librum Judith (PL 29; «Apud Hebraeos liber Judith inter Hagiographa legitur… Chaldaeo sermone conscriptus», traduzido numa noite «magis sensum e sensu quam ex verbo verbum»): '
      'não baixado; Glossa (cap. 1), Lápide (Argumentum) e Dionísio (Proemium) o discutem.')
for cap in C.CAPS:
    C.pista(cap, 'lat-extras', NL)
    C.pista(cap, 'lat-extras', HU)
    C.pista(cap, 'lat-extras', AL)
    C.ausente(cap, 'lat-obras', 'Sem comentário a Judite: Caetano (In omnes authenticos historiales libros, 1533: comenta Josué a Ester e Jó e diz expressamente que Judite, Tobias e Macabeus são apócrifos «extra canonicos» e «non exponemus illa»: '
              'OCR conferido, cache/1samuel/caetano_1533_djvu.txt l. 46388–46395); Beda (no Corpus 8454–8470: Tobias, Esdras, Samuel, Cântico etc., nenhum sobre Judite); Hugo de S. Vítor, Angelomo (só Regum); '
              'Alcuíno e Isidoro (nada sobre Judite nas Quaestiones); Walafrido (só a Glossa).')
C.pista(1, 'lat-extras', JE)
C.pista(1, 'lat-extras', WA)
C.pista(1, 'lat-extras', 'Rábano Mauro dedica o comentário à imperatriz Judite, esposa de Luís, o Piedoso (epístola dedicatória no arquivo do cap. 1); a data (c. 834) e a leitura política (a rainha-viúva piedosa) valem para a introdução do livro.')
C.pista(8, 'lat-extras', AM)
C.pista(9, 'lat-extras', 'Jdt 9: a oração de Judite (Vg 9,1-19) é o texto mais comentado; Dionísio a discute em ~300 linhas (a licitude do ardil: se Judite pecou em sua oração e em suas palavras; discute Lira) e Lápide (Simeão e Dina).')
C.pista(10, 'lat-extras', 'Jdt 10–11: a licitude do adorno e das palavras ambíguas de Judite a Holofernes (mentira?): Dionísio (Art. 10–11: «ornatus ille excusetur a culpa») e Lápide; Agostinho, Contra mendacium; Jerônimo.')
C.pista(13, 'lat-extras', 'Jdt 13,18 NV (Vg 13,23-24): «Benedicta es tu, filia, a Domino Deo excelso prae omnibus mulieribus super terram» é fórmula aplicada a Maria na liturgia e nos comentários marianos; ver a Glossa, Rábano e Dionísio.')
C.pista(15, 'lat-extras', 'Jdt 15,10-11 (Vg): «Tu gloria Jerusalem…», aplicado a Maria na liturgia (Comum de N. Senhora; Missa de 8 de dezembro); Dionísio (fim do Art. 16) a aplica à «virgo benedicta».')
C.gravar_extras('lat-paralelos')
C.gravar_extras('lat-extras')
C.gravar_extras('lat-obras')
C.finalizar()
G.registrar(C, 'jdt-lat-pistas.py', 'Pistas: paralelos (Jz 4–5, 1 Sm 17, Ex 15, 2 Rs 19, Gn 34…), Lira, Hugo de S. Caro, Aldelmo, Jerônimo; ausentes Caetano, Beda, Hugo, Alcuíno, Isidoro', ['_pistas-lat-paralelos', '_pistas-lat-extras', '_ausentes-lat-obras'],
            'só pistas; livros sem pasta marcados «SEM base/»')
