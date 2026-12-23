"""Pistas do grupo lat para II Macabeus: paralelos com I Macabeus (base pronta em 1macabeus/), outras obras não achadas e os ausentes (Caetano, Beda, Hugo de S. Caro...).

    python3 -I -X utf8 pesquisa/ferramentas/base/2mc-lat-pistas.py

Grava base/_pistas-lat-paralelos.md, base/_pistas-lat-extras.md e base/_ausentes-lat-obras.md. Não baixa nada. Os capítulos de I Macabeus citados seguem a NV; livros sem pasta são marcados «SEM base/».
"""
import glob, os, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2macabeus_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), '2mc-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)
R = C.RAIZ
LAT = ('glossa', 'rabano', 'lapide', 'comestor', 'caetano', 'dionisio', 'beda', 'ambrosio', 'agostinho', 'jeronimo', 'medievais', 'ruperto')
P = {
    4: [('1macabeus', 1, '4,7-38 (Jasão e a helenização, Menelau, o assassinato de Onias; 1 Mc 1,11-15)')],
    5: [('1macabeus', 1, '5,1-27 (a segunda expedição de Antíoco e o saque do templo; 1 Mc 1,16-28)')],
    6: [('1macabeus', 1, '6,1-11 (o rei força os judeus a abandonar a lei; 1 Mc 1,41-64)')],
    8: [('1macabeus', 3, '8,8-36 (Nicanor e Górgias vencidos; 1 Mc 3,38–4,25)'), ('1macabeus', 4, '8,8-36 (Nicanor e Górgias vencidos; 1 Mc 3,38–4,25)')],
    9: [('1macabeus', 6, '9,1-29 (a morte de Antíoco IV; 1 Mc 6,1-16)')],
    10: [('1macabeus', 4, '10,1-8 (a purificação do templo e a festa da Dedicação; 1 Mc 4,36-59)'), ('1macabeus', 5, '10,14-38 (Timóteo e Gorgias; cf. 1 Mc 5,6-8.55-62)')],
    11: [('1macabeus', 4, '11,1-15 (Lísias vencido em Bet-Sur; 1 Mc 4,26-35)')],
    12: [('1macabeus', 5, '12,10-45 (Timóteo, Carnaim, Gorgias; 1 Mc 5)')],
    13: [('1macabeus', 6, '13,1-26 (Antíoco V e Lísias; Bet-Sur; 1 Mc 6,17-63)')],
    14: [('1macabeus', 7, '14,1-30 (Demétrio, Alcimo e Nicanor; 1 Mc 7,1-25)')],
    15: [('1macabeus', 7, '15,1-36 (Nicanor vencido e a festa do dia 13 de Adar; 1 Mc 7,26-50)')],
}
for cap, itens in P.items():
    for livro, c, desc in itens:
        d = os.path.join(R, livro, f'{c:03d}', 'base')
        arqs = sorted(os.path.basename(f) for f in glob.glob(os.path.join(d, '*.md')) if not os.path.basename(f).startswith('_') and os.path.basename(f).startswith(LAT))
        if os.path.isdir(d):
            ex = f'; já tem {len(arqs)} arquivo(s) latinos/medievais ({", ".join(a[:-3] for a in arqs[:6])}{"…" if len(arqs) > 6 else ""})' if arqs else '; pasta base/ existe (sem arquivos latinos)'
        else:
            ex = '; SEM base/ nesse capítulo (ainda a fazer)'
        C.pista(cap, 'lat-paralelos', f'2 Mc {cap} ≈ {livro} {c}: {desc} — passagem paralela do outro livro; não copiar a base de lá, mas ver {livro}/{c:03d}/base/{ex}')

JO = ('Josefo, Antiquitates Iudaicae XII–XIII (e Bellum I, 1–2): a história do mesmo período (Antíoco Epifânio, Judas, Nicanor), que Rábano, Dionísio, Lápide e Comestor citam muito; '
      'Josefo segue sobretudo 1 Mc, e pouco II Mc (ele não conta os sete irmãos; é o 4 Macabeus, atribuído a ele, que os conta). Texto latino (Vetus Latina/Cassiodoro) não baixado.')
J4 = ('4 Macabeus (de Josefo?, «De Machabaeis»/«De rationis imperio»), em grego: reconta Eleazar e os sete irmãos (2 Mc 6,18–7,42) com a tese estoica do domínio da razão sobre as paixões; '
      'está na LXX (apêndice) e entre os apócrifos, e os Padres (Gregório Nazianzeno, Crisóstomo, Ambrósio, Agostinho) o conheciam. Texto grego: ver o grupo gregos; versão latina da Vetus (?): não baixada.')
LI = ('Nicolau de Lira, Postilla litteralis super Biblia (Macabeus): o texto vai junto da Glossa ordinária no arquivo glossa-ordinaria-lyra-ii-machabaeorum (Veneza, 1603, t. 4); '
      'fora do Corpus Corporum. Hugo de São Caro (Hugo de Saint-Cher), Postilla in libros Machabaeorum: na edição de Lyon (1645/1669) os Macabeus estão no tomo V (Ezequiel a Macabeus), que não achei no archive.org (há os tomos 1, 3, 4, 6, 7 e 8; o índice do tomo 1 dá «Machabaeorum II» no tomo V).')
JD = ('Jerônimo, Commentaria in Danielem (PL 25, Corpus 21346): a leitura de Dn 8 e 11 identifica Antíoco Epifânio e conta fatos de 2 Mc 4–9 (Jasão, Menelau, a profanação do templo, '
      'a morte de Antíoco); ver as remissões em _pistas-lat-citacoes (as de «II Machab.» em Jerônimo) e o texto inteiro no cache.')
HU = 'Hugo de S. Vítor, De scripturis et scriptoribus sacris (PL 175, Corpus 11061): lista os Macabeus entre os livros do AT (cânon e ordem), sem comentário.'
for cap in C.CAPS:
    C.pista(cap, 'lat-extras', LI)
    C.ausente(cap, 'lat-obras', 'Sem comentário a II Macabeus: Caetano (In omnes authenticos historiales libros, 1533: encerra os livros históricos com Ester e diz que Judite, Tobias e Macabeus são «apochrypha» e «non exponemus»: '
              'cache/1samuel/caetano_1533_djvu.txt l. 46388–46395); Beda (no Corpus 8454–8470: nenhum sobre Macabeus); Hugo de S. Vítor (só lista o livro; ver _pistas-lat-extras); '
              'Alcuíno, Angelomo, Walafrido, Haimo (nada sobre Macabeus); Glossa ordinária de Migne (PL 113 não inclui os Macabeus; a Glossa de 1603 foi achada, ver base/glossa-ordinaria-lyra-ii-machabaeorum); '
              'Isidoro (só o prólogo e a questão sobre os sete irmãos).')
C.pista(1, 'lat-extras', JO)
C.pista(1, 'lat-extras', JD)
C.pista(1, 'lat-extras', HU)
C.pista(1, 'lat-extras', 'Jerônimo, Prologus galeatus (PL 28; «Machabaeorum primum librum Hebraicum reperi, secundus Graecus est»): II Mc é o livro grego; Rábano (prólogo), Lápide (Prolegomena e Argumentum) e Dionísio (Prooemium) o discutem. '
        'Ver também o «Prologus beati Hieronymi in libros Machabaeorum» na Glossa de 1603 (t. 4, no livro I).')
C.pista(1, 'lat-extras', 'II Mc 1–2: as duas cartas aos judeus do Egito (1,1-9 e 1,10–2,18); Ruperto de Deutz, De victoria Verbi Dei X, IV–XXV, as comenta (base/ruperto-…); Comestor (Praefatio) e Dionísio (Prooemium) dizem que o livro é uma «recapitulação».')
C.pista(2, 'lat-extras', 'II Mc 2,1-8 (Jeremias esconde a arca no monte Nebo): ver Ruperto X, XX–XXV e a Praefatio de Comestor; Jerônimo, Comm. in Hieremiam sobre Jr 3,16 (arca) não foi baixado.')
C.pista(6, 'lat-extras', J4)
C.pista(7, 'lat-extras', J4)
C.pista(7, 'lat-extras', '2 Mc 7: os sete irmãos e a mãe (festa do 1º de agosto, Machabaeorum): além de Rábano, Lápide, Dionísio, Ruperto IX, XXVIII–XXXII e Isidoro (Quaestiones), os sermões de Agostinho (300–301), Leão, Gaudêncio, Ambrósio, Crisóstomo e Gregório Nazianzeno estão com os outros grupos (modernos e gregos).')
C.pista(7, 'lat-extras', '2 Mc 7,28 («ex nihilo fecit illa Deus»): a criação do nada, citada por Agostinho (De Genesi contra Manichaeos, De fide et symbolo), Hilário (De Trinitate), Cipriano e muitos latinos; as remissões de Migne estão em _pistas-lat-citacoes (cap. 7).')
C.pista(12, 'lat-extras', '2 Mc 12,38-46 (a oração pelos mortos): além de Rábano (cap. 12, longo), Lápide e Dionísio (Art. 12, «Sancta ergo et salubris cogitatio»), ver Agostinho, De cura pro mortuis gerenda, e Trento, sessão 25; estão com os outros grupos. Lápide e Dionísio discutem o cânon (o livro não está no cânon hebraico).')
C.pista(14, 'lat-extras', '2 Mc 14,37-46 (Razis, que se matou): Agostinho, Contra Gaudentium I, 31 e Epistola 204 trata dele (está com os outros grupos); Dionísio (Art. 14, perto do fim) e Lápide discutem se foi lícito; Rábano (cap. 14) o lê em sentido espiritual.')
C.pista(15, 'lat-extras', '2 Mc 15,12-16 (Onias e Jeremias oram pelo povo): fundamento da intercessão dos santos; Rábano (cap. 15), Lápide e Dionísio (Art. 15) o comentam; Comestor o resume (base/comestor-…).')
C.pista(3, 'lat-extras', '2 Mc 3 (Heliodoro açoitado por dois jovens e um cavaleiro): Rábano (cap. 3, longo), Lápide (sinopse do cap. 3, Heliodoro e Seleuco); Comestor resume o episódio na Praefatio («misit Heliodorum ad spoliandum commune aerarium»).')
C.pista(9, 'lat-extras', '2 Mc 9 (morte de Antíoco IV): Rábano, cap. 9 (curto), Lápide e Dionísio; paralelo em 1 Mc 6,1-16 e At 12,23 (Herodes comido de vermes).')
C.gravar_extras('lat-paralelos')
C.gravar_extras('lat-extras')
C.gravar_extras('lat-obras')
C.finalizar()
G.registrar(C, '2mc-lat-pistas.py', 'Pistas: paralelos com 1 Mc, 4 Macabeus, Josefo, Jerônimo, Lira, Hugo de S. Caro; ausentes Caetano, Beda, Hugo de S. Vítor, Alcuíno, Isidoro', ['_pistas-lat-paralelos', '_pistas-lat-extras', '_ausentes-lat-obras'],
            'só pistas; livros sem pasta marcados «SEM base/»')
