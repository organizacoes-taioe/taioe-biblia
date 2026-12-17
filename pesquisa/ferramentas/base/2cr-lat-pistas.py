"""Pistas do grupo lat para 2 Crônicas: paralelos com base pronta em 1–2 Reis, Gênesis etc., e obras que não deu para baixar (Lira, Aurora).

    python3 -I -X utf8 pesquisa/ferramentas/base/2cr-lat-pistas.py

Grava base/_pistas-lat-paralelos.md (paralelos: qual capítulo de outro livro tem base pronta, com os arquivos latinos que já existem lá) e base/_pistas-lat-extras.md (Lira, Aurora, Jerônimo, Beda). Não baixa nada.
Os capítulos citados seguem a NV (= hebraico) em todos os livros. Livros ainda sem pasta de pesquisa (Isaías, Jeremias, Esdras, Daniel, 1 Crônicas…) são marcados «SEM base/».
"""
import glob, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2cronicas_comum as C

R = C.RAIZ
LAT = ('glossa', 'rabano', 'lapide', 'comestor', 'caetano', 'dionisio', 'hugo', 'isidoro', 'angelomo', 'pseudo', 'beda', 'ruperto', 'aurora', 'jeronimo-quaestiones', 'alcuino', 'agostinho-quaestiones', 'medievais')
# (livro, capítulo, o que paralela)
P = {
    1: [('1reis', 3, '1,2-13 (Salomão em Gabaon; o pedido de sabedoria)'), ('1reis', 10, '1,14-17 (carros, cavalos, prata e ouro)'), ('exodo', 31, '1,5 (Beseleel e o altar de bronze)'), ('1cronicas', 29, '1,1-13 (Salomão sucede a Davi; as ofertas)')],
    2: [('1reis', 5, '2,1-17 (Hiram e os materiais; Vg 2,2-18)'), ('1reis', 7, '2,12-13 (Hiram-Abi, artífice)'), ('1reis', 8, '2,5-6 (o céu dos céus não te pode conter)')],
    3: [('1reis', 6, '3,1-14 (construção e dimensões do templo)'), ('genesis', 22, '3,1 (monte Moriá)'), ('2samuel', 24, '3,1 (eira de Ornã)'), ('1cronicas', 22, '3,1 (Davi prepara o templo; eira de Ornã)'), ('1cronicas', 28, '3,1-4 (o modelo do templo)'), ('1reis', 7, '3,15-17 (as colunas Jaquin e Boaz)'), ('exodo', 26, '3,14 (o véu)')],
    4: [('1reis', 7, '4,1-22 (altar, mar de bronze, bacias, candelabros)'), ('exodo', 25, '4,7-8 (candelabros e mesas)')],
    5: [('1reis', 8, '5,2-14 (a arca no templo; a nuvem)')],
    6: [('1reis', 8, '6,1-42 (oração de dedicação de Salomão)'), ('salmos', 132, '6,41-42 (Sl 132,8-10)')],
    7: [('1reis', 8, '7,1-10 (fogo do céu, festa da dedicação)'), ('1reis', 9, '7,11-22 (a visão a Salomão; «se fecharem o céu»)')],
    8: [('1reis', 9, '8,1-18 (cidades de Salomão, Ofir)')],
    9: [('1reis', 10, '9,1-28 (a rainha de Sabá; riquezas)'), ('1reis', 11, '9,29-31 (fim do reinado de Salomão)')],
    10: [('1reis', 12, '10,1-19 (Roboão em Siquém; o cisma)')],
    11: [('1reis', 12, '11,1-4 (Semaías: não lutar contra os irmãos)'), ('1reis', 14, '11,5-23 (cidades fortificadas)')],
    12: [('1reis', 14, '12,1-16 (Sesac invade Jerusalém; morte de Roboão)')],
    13: [('1reis', 15, '13,1-22 (Abias e Jeroboão; a batalha do monte Seméron)')],
    14: [('1reis', 15, '14,1-14 (Asa; reforma e vitória sobre Zara; Vg 13,23–14,15)')],
    15: [('1reis', 15, '15,1-19 (Asa, Azarias filho de Oded, Maaca)')],
    16: [('1reis', 15, '16,1-14 (Baasa, Ben-Adad, o profeta Hanani; 1 Rs 15,16-22)')],
    17: [('1reis', 22, '17,1-19 (Josafá; paralelo parcial em 1 Rs 22,41-51)')],
    18: [('1reis', 22, '18,1-34 (Acab e Josafá em Ramot de Galaad; Miqueias)')],
    19: [('1reis', 22, '19,1-11 (Jeú, os juízes de Josafá)')],
    20: [('1reis', 22, '20,31-37 (fim do reinado de Josafá)'), ('2reis', 3, '20,1-30 (guerra de Moab, Amon e Seir; cf. 2 Rs 3)')],
    21: [('2reis', 8, '21,1-20 (Jorão de Judá, Edom e Lobna; carta de Elias)'), ('2reis', 1, '21,12-15 (Elias; a carta de Elias a Jorão)')],
    22: [('2reis', 8, '22,1-6 (Ocozias)'), ('2reis', 9, '22,7-9 (Jeú mata Ocozias)'), ('2reis', 11, '22,10-12 (Atalia e Joás)')],
    23: [('2reis', 11, '23,1-21 (Joiada e a rainha Atalia)')],
    24: [('2reis', 12, '24,1-27 (Joás e a restauração do templo; morte de Zacarias)')],
    25: [('2reis', 14, '25,1-28 (Amasias, Edom e Israel)')],
    26: [('2reis', 15, '26,1-23 (Ozias e a lepra)'), ('isaias', 6, '26,22-23 (Isaías e o ano da morte de Ozias)')],
    27: [('2reis', 15, '27,1-9 (Joatão)')],
    28: [('2reis', 16, '28,1-27 (Acaz; guerra siro-efraimita)'), ('isaias', 7, '28,5-8 (guerra de Efraim e da Síria)')],
    29: [('2reis', 18, '29,1-36 (Ezequias, purificação do templo; 2 Rs 18,1-8)')],
    30: [('2reis', 18, '30,1-27 (a grande Páscoa de Ezequias)'), ('numeros', 9, '30,2-3 (Páscoa no segundo mês)')],
    31: [('2reis', 18, '31,1-21 (destruição dos ídolos; dízimos)')],
    32: [('2reis', 18, '32,1-23 (Senaquerib; 2 Rs 18,13–19,37)'), ('2reis', 19, '32,20-23 (oração de Ezequias e Isaías; o anjo)'), ('2reis', 20, '32,24-33 (doença de Ezequias, Babilônia)'), ('isaias', 36, '32,9-19 (Rabsaqué)'), ('isaias', 37, '32,20-23 (o anjo no campo assírio)'), ('isaias', 38, '32,24-26 (doença e cura de Ezequias)'), ('isaias', 39, '32,31 (embaixada de Babilônia)')],
    33: [('2reis', 21, '33,1-25 (Manassés e Amon; a oração de Manassés)')],
    34: [('2reis', 22, '34,1-28 (Josias; o livro da Lei achado; a profetisa Hulda)'), ('2reis', 23, '34,29-33 (renovação da aliança)')],
    35: [('2reis', 23, '35,1-27 (Páscoa de Josias; Necao; morte em Meguido)'), ('jeremias', 22, '35,25 (lamentações de Jeremias por Josias)')],
    36: [('2reis', 23, '36,1-4 (Joacaz e Joaquim)'), ('2reis', 24, '36,5-10 (Joaquim e Jeconias)'), ('2reis', 25, '36,11-21 (Sedecias; queda de Jerusalém)'), ('jeremias', 52, '36,11-21 (a queda de Jerusalém)'), ('jeremias', 25, '36,21 (setenta anos)'), ('jeremias', 29, '36,21 (setenta anos; carta aos exilados)'), ('esdras', 1, '36,22-23 (decreto de Ciro; começo de Esdras)')],
}
for cap, itens in P.items():
    for livro, c, desc in itens:
        d = os.path.join(R, livro, f'{c:03d}', 'base')
        arqs = sorted(os.path.basename(f) for f in glob.glob(os.path.join(d, '*.md')) if not os.path.basename(f).startswith('_') and os.path.basename(f).startswith(LAT))
        if os.path.isdir(d):
            ex = f'; já tem {len(arqs)} arquivo(s) latinos/medievais ({", ".join(a[:-3] for a in arqs[:6])}{"…" if len(arqs) > 6 else ""})' if arqs else '; pasta base/ existe (sem arquivos latinos)'
        else:
            ex = '; SEM base/ nesse capítulo (ainda a fazer)'
        C.pista(cap, 'lat-paralelos', f'2 Cr {cap} ≈ {livro} {c}: {desc} — não copiar a base de lá; ver {livro}/{c:03d}/base/{ex}')

NL = ('Nicolau de Lira, Postilla litteralis super Biblia (Paralipomenon, II): fora do Corpus Corporum e sem PDF limpo conferido; procurar no archive.org («Biblia sacra cum glossa ordinaria et postilla Nicolai de Lyra», '
      'edições do séc. XV–XVII, OCR ruim) ou na edição de Roma (1471–72). Também a «Postilla moralis» e as «Additiones» de Paulo de Burgos e Mateus Doring.')
AU = ('Pedro de Riga, Aurora: o «Liber Paralipomenon» em versos não está no Corpus Corporum (só fragmentos, sem 2 Cr); procurar a edição Beichner (1965) ou impressos antigos no archive.org.')
for cap in C.CAPS:
    C.pista(cap, 'lat-extras', NL)
    C.pista(cap, 'lat-extras', AU)
C.pista(1, 'lat-extras', 'Jerônimo, Prefácio aos Paralipômenos (Domnioni et Rogatiano; PL 28) e Carta 53 a Paulino («Paralipomenon liber, instrumenti veteris epitome»): lidos no grupo mod/Padres (pistas já em 1 Cr); '
      'o título «Verba dierum» e a função suplementar do livro valem para 2 Cr.')
for cap in range(2, 8):
    C.pista(cap, 'lat-extras', 'Beda, De templo Salomonis (PL 91; Corpus 8463) e Hugo/Ricardo de S. Vítor (sobre o templo e a arca): leitura alegórica da construção do templo (2 Cr 2–7); só pista, não seguido aqui.')
for cap in (5, 7, 20, 29):
    C.pista(cap, 'lat-extras', 'Cantores, levitas e música do templo (5,12-13; 7,6; 20,21-22; 29,25-30): Cassiodoro, Expositio psalmorum (PL 70) e Agostinho, Enarrationes in psalmos (títulos de Asaf, Hemã, Jedutun) — leitura dos grupos mod e Padres; não seguido aqui.')
C.pista(33, 'lat-extras', 'Oração de Manassés (apócrifa; Vg em apêndice, LXX nas Odes; 33,12-13.18-19): não está na NV. Comentário latino: Dionísio Cartuxo, «Enarratio in Orationem Manassae» (ver pista de lat-dionisio); Rábano e a Glossa não a comentam.')
C.pista(36, 'lat-extras', 'Jerônimo, Comentário a Jeremias e a Daniel (setenta anos, 36,21) e Cirilo/Teodoreto (gregos): ver grupos Padres/gregos; Beda, De temporum ratione (cronologia dos reis; PL 90): só pista.')
C.pista(36, 'lat-extras', '2 Cr 36,22-23 repete-se em Esd 1,1-3: o comentário ao decreto de Ciro costuma estar sob Esdras (Rábano: In Esdram; Glossa: Liber I Esdrae); Caetano e Lápide começam Esdras logo depois.')
C.gravar_extras('lat-paralelos')
C.gravar_extras('lat-extras')
C.finalizar()
