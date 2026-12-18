"""Pistas do grupo lat para Esdras: paralelos (com base pronta em outros livros), Esdras A / III Esdrae e obras que não deu para baixar (Lira, Aurora).

    python3 -I -X utf8 pesquisa/ferramentas/base/esd-lat-pistas.py

Grava base/_pistas-lat-paralelos.md (qual capítulo de outro livro tem base pronta, com os arquivos latinos que já existem lá) e base/_pistas-lat-extras.md. Não baixa nada.
Os capítulos citados seguem a NV (= hebraico) em todos os livros. Livros ainda sem pasta de pesquisa (Neemias, Isaías, Jeremias, Ageu, Zacarias, Daniel, Malaquias…) são marcados «SEM base/».
"""
import glob, os, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _esdras_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'esd-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)

R = C.RAIZ
LAT = ('glossa', 'rabano', 'lapide', 'comestor', 'caetano', 'dionisio', 'hugo', 'isidoro', 'angelomo', 'pseudo', 'beda', 'ruperto', 'aurora', 'jeronimo-quaestiones', 'alcuino', 'agostinho-quaestiones', 'medievais')
# (livro, capítulo, o que paralela)
P = {
    1: [('2cronicas', 36, '1,1-3 = 2 Cr 36,22-23 (o decreto de Ciro; o comentário latino a 2 Cr 36,22 abre o de Esdras em Caetano, Dionísio e Pseudo-Jerônimo)'),
        ('isaias', 44, '1,1-2 (Ciro, «meu pastor», Is 44,28; 45,1-13; Jerônimo, Comentário a Isaías)'), ('isaias', 45, '1,1-4 (Ciro «ungido»)'),
        ('jeremias', 25, '1,1 (setenta anos, Jr 25,11-12)'), ('jeremias', 29, '1,1 (setenta anos; Jr 29,10)'), ('daniel', 9, '1,1 (Dn 9,2; os setenta anos)'),
        ('2reis', 25, '1,7-11 (os vasos do templo levados em 2 Rs 24–25; 2 Cr 36,7.10)'), ('exodo', 12, '1,6 (despojar os egípcios; Ex 12,35-36)')],
    2: [('neemias', 7, '2,1-70 = Ne 7,6-72 (lista dos que voltaram; diferenças de número)'), ('1cronicas', 9, '2,36-63 (sacerdotes, levitas, porteiros, servos do templo; 1 Cr 9; 24)'),
        ('1cronicas', 24, '2,36-39 (as 24 classes sacerdotais; Jedaías, Imer, Fassur, Harim)'), ('numeros', 3, '2,40 (levitas; Nm 3,5-13; 8)'), ('numeros', 8, '2,40 (levitas)'),
        ('exodo', 28, '2,63 (Urim e Tummim; Ex 28,30)'), ('numeros', 27, '2,63 (Urim e Tummim; Nm 27,21)'), ('josue', 9, '2,43-58 (os netineus, descendentes dos gabaonitas; Js 9,27)')],
    3: [('levitico', 23, '3,4 (a festa das tendas; Lv 23,34-43)'), ('numeros', 29, '3,4-6 (os sacrifícios da festa; Nm 29,12-38)'), ('numeros', 28, '3,5-6 (holocausto contínuo; Nm 28)'),
        ('1reis', 5, '3,7 (cedros do Líbano; Hiram; 1 Rs 5)'), ('2cronicas', 2, '3,7 (cedro de Líbano pelo mar até Jope; 2 Cr 2,15)'), ('1cronicas', 16, '3,10-11 (Davi e Asaf, «quoniam bonus»; 1 Cr 16,34.41)'),
        ('salmos', 136, '3,11 (Sl 136 [Vg 135], «quoniam in aeternum misericordia eius»)'), ('2cronicas', 5, '3,10-13 (cantores, trombetas, címbalos na dedicação; 2 Cr 5,12-13)'),
        ('ageu', 2, '3,12 (os anciãos que viram o primeiro templo choram; Ag 2,3)'), ('1reis', 6, '3,8-13 (os alicerces do templo; 1 Rs 6)')],
    4: [('1esdras', 2, '4,6-24 ≈ 1 Esdr 2,15-25 (III Esdrae: a carta a Artaxerxes; Esdras A traz o episódio em ordem diferente)'), ('2reis', 17, '4,2.10 (Asaradão e Asenafar; os samaritanos; 2 Rs 17,24-41)'),
        ('2reis', 19, '4,2 (Asaradão, filho de Senaquerib; 2 Rs 19,37)'), ('neemias', 4, '4,1-5.23 (a oposição aos construtores; Ne 4; 6)'), ('neemias', 6, '4,12-16 (o muro; as cartas; Ne 6)'),
        ('daniel', 6, '4,24 (Dario, o medo; ordem dos reis persas)'), ('ester', 1, '4,6 (Assuero = Xerxes; Ester 1)')],
    5: [('ageu', 1, '5,1-2 (Ageu e Zacarias exortam a reconstruir; Ag 1,1-15)'), ('ageu', 2, '5,1-2 (Ag 2,1-9.15-23)'), ('zacarias', 1, '5,1 (Zc 1–8; o profeta Zacarias, filho de Ado/Baraquias)'),
        ('zacarias', 4, '5,2 (Zorobabel e Josué; Zc 4,6-10)'), ('1esdras', 6, '5,3–6,18 ≈ 1 Esdr 6,1–7,15 (III Esdrae)'), ('2cronicas', 36, '5,12 (a causa do exílio; 2 Cr 36,15-21)')],
    6: [('ageu', 1, '6,14 (os anciãos prosperam pela profecia de Ageu e Zacarias; Ag 1,14)'), ('zacarias', 4, '6,14-15 (templo terminado, Zc 4,9)'), ('1esdras', 6, '6,1-22 ≈ 1 Esdr 6,22–7,15'),
        ('exodo', 12, '6,19-22 (a Páscoa e os Ázimos; Ex 12)'), ('2cronicas', 30, '6,19-22 (a grande Páscoa de Ezequias; 2 Cr 30)'), ('2cronicas', 35, '6,19-20 (a Páscoa de Josias; 2 Cr 35,1-19)'),
        ('1reis', 8, '6,16-18 (dedicação do primeiro templo; 1 Rs 8; 2 Cr 7)'), ('numeros', 8, '6,18 (levitas e sacerdotes divididos em turnos; Nm 8)')],
    7: [('neemias', 8, '7,1-10 (Esdras escriba lê a Lei; Ne 8)'), ('1esdras', 8, '7,1–8,36 ≈ 1 Esdr 8,1-64 (III Esdrae)'), ('2cronicas', 17, '7,10 (ensinar a Lei e estabelecer juízes; 2 Cr 17,7-9; 19,5-11)'),
        ('deuteronomio', 17, '7,25-26 (juízes e a lei; Dt 17,8-13)'), ('daniel', 2, '7,12 («rei dos reis»; Dn 2,37)'), ('jeremias', 8, '7,6 (a pena dos escribas; Jr 8,8)')],
    8: [('1esdras', 8, '8,1-36 ≈ 1 Esdr 8,28-64 (a lista dos que subiram com Esdras)'), ('neemias', 7, '8,2-14 (famílias; cf. Esd 2)'), ('2cronicas', 20, '8,21-23 (jejum para pedir proteção; 2 Cr 20,3-4)'),
        ('numeros', 3, '8,15-20 (levitas e netineus; Nm 3–4; 8)'), ('exodo', 25, '8,26-27 (vasos de ouro e bronze; Ex 25)')],
    9: [('deuteronomio', 7, '9,1-2.12 (não casar com os povos da terra; Dt 7,1-6)'), ('exodo', 34, '9,12 (Ex 34,11-16)'), ('deuteronomio', 23, '9,1 (amonitas e moabitas; Dt 23,4-9)'),
        ('neemias', 13, '9,1-2 (casamentos mistos; Ne 13,23-30)'), ('malaquias', 2, '9,1-2 (a infidelidade; Ml 2,10-16)'), ('daniel', 9, '9,6-15 (oração penitencial de Esdras; cf. Dn 9,4-19; Ne 9)'),
        ('neemias', 9, '9,6-15 (confissão dos pecados; Ne 9)'), ('1esdras', 8, '9,1–10,44 ≈ 1 Esdr 8,66–9,36 (III Esdrae)'), ('1reis', 11, '9,1-2 (as mulheres estrangeiras de Salomão; 1 Rs 11,1-8)')],
    10: [('neemias', 13, '10,1-44 (divórcio das mulheres estrangeiras; Ne 13,23-30)'), ('malaquias', 2, '10,3 (Ml 2,16)'), ('1esdras', 9, '10,1-44 ≈ 1 Esdr 8,88–9,36 (III Esdrae)'),
         ('neemias', 10, '10,3.5 (aliança; Ne 10,1-40)'), ('josue', 7, '10,9 (a confissão de Acã; Js 7,19)')],
}
for cap, itens in P.items():
    for livro, c, desc in itens:
        d = os.path.join(R, livro, f'{c:03d}', 'base')
        arqs = sorted(os.path.basename(f) for f in glob.glob(os.path.join(d, '*.md')) if not os.path.basename(f).startswith('_') and os.path.basename(f).startswith(LAT))
        if os.path.isdir(d):
            ex = f'; já tem {len(arqs)} arquivo(s) latinos/medievais ({", ".join(a[:-3] for a in arqs[:6])}{"…" if len(arqs) > 6 else ""})' if arqs else '; pasta base/ existe (sem arquivos latinos)'
        else:
            ex = '; SEM base/ nesse capítulo (ainda a fazer)'
        if livro == '1esdras':
            ex = '; apócrifo Esdras A = «III Esdrae» na Vulgata (apêndice) e «1 Esdras» na LXX; sem pasta própria: ver o Comestor (cita «III Esdr.») e Josefo, Ant. XI'
            C.pista(cap, 'lat-paralelos', f'Esd {cap} ≈ Esdras A: {desc} — não copiar{ex}')
            continue
        C.pista(cap, 'lat-paralelos', f'Esd {cap} ≈ {livro} {c}: {desc} — não copiar a base de lá; ver {livro}/{c:03d}/base/{ex}')

NL = ('Nicolau de Lira, Postilla litteralis super Biblia (Esdras): fora do Corpus Corporum e sem PDF limpo conferido; procurar no archive.org («Biblia sacra cum glossa ordinaria et postilla Nicolai de Lyra», '
      'edições do séc. XV–XVII, OCR ruim) ou na edição de Roma (1471–72). Também a «Postilla moralis» e as «Additiones» de Paulo de Burgos e Mateus Doring.')
AU = ('Pedro de Riga, Aurora: o «Liber Esdrae» em versos não está no Corpus Corporum (só fragmentos); procurar a edição Beichner (1965) ou impressos antigos no archive.org.')
for cap in C.CAPS:
    C.pista(cap, 'lat-extras', NL)
    C.pista(cap, 'lat-extras', AU)
C.pista(1, 'lat-extras', 'Jerônimo, Prólogo a Esdras e Neemias (Prologus in Esdram; PL 28): vem no começo do arquivo da Glossa em Esd 1 («B. Hieronymi in Esdram et Nehemiam prologus»).')
C.pista(1, 'lat-extras', 'Jerônimo, Comentário a Isaías (Is 44,28–45,13: Ciro) e a Daniel (setenta anos): grupo Padres; lido sob Isaías/Daniel, ainda sem pasta.')
C.pista(1, 'lat-extras', 'Pseudo-Jerônimo, Quaestiones Hebraicae in II Par.: a última nota (2 Cr 36,22) está em Esd 1 (esd-lat-pseudojeronimo.py); Caetano e Dionísio também deixam o comentário ao decreto de Ciro no fim de 2 Cr.')
C.pista(1, 'lat-extras', 'Rábano Mauro: não há «Commentaria in Esdram» (a nota de 2cr-lat-pistas.py que lhe atribui «In Esdram» está errada; conferido em esd-lat-citacoes.py: PL 109 só tem Paralipômenos, Judite, Ester e Macabeus).')
for cap in (3, 4, 5, 6):
    C.pista(cap, 'lat-extras', 'Beda, De templo Salomonis (PL 91; Corpus 8464) e De tabernaculo: leitura alegórica do templo (o segundo templo em Esd 3–6 só aparece de passagem); Beda, In Ezram et Neemiam é o comentário principal (arquivo esd-lat-beda).')
C.pista(4, 'lat-extras', 'Esd 4,8–6,18 e 7,12-26 estão em aramaico (hebr.); conferir se algum latino nota a mudança de língua (não verificado).')
C.pista(5, 'lat-extras', 'Ageu e Zacarias (Esd 5,1; 6,14): Jerônimo, In Aggaeum e In Zachariam (PL 25), Cirilo e Teodoreto (grupos Padres e gregos).')
C.pista(7, 'lat-extras', 'Esdras restaura a Lei: tradição latina de que Esdras reescreveu os livros queimados (4 Esdras 14; Ireneu, Adv. haer. III 21,2; Jerônimo, Adv. Helvidium 7; Comestor): ver o arquivo do Comestor em Esd 7; «scriba velox» (Esd 7,6).')
C.pista(8, 'lat-extras', 'Jejum e oração no rio Ahava (Esd 8,21-23): ver os arquivos latinos de Esd 8 (Beda, Glossa, Dionísio).')
C.pista(10, 'lat-extras', 'Esd 10 (repúdio das mulheres estrangeiras): ver os arquivos latinos de Esd 10 (Beda, Glossa, Dionísio, Caetano, Lápide); os paralelos do Evangelho (Mt 5,32; 19,9) seriam leitura própria.')
C.pista(10, 'lat-extras', 'Esd 10 é o fim do livro; o comentário latino segue com Neemias (II Esdrae). Em Beda, L. III (caput XV ss.) e na Glossa, Liber II Esdrae (Corpus 8962); fora desta pesquisa.')
C.gravar_extras('lat-paralelos')
C.gravar_extras('lat-extras')
C.finalizar()
G.registrar(C, 'esd-lat-pistas.py', 'Pistas: paralelos (Ne 7, 2 Cr 36, Ag/Zc, Esdras A/III Esdrae…), Lira, Aurora, Jerônimo', ['_pistas-lat-paralelos', '_pistas-lat-extras'],
            'só pistas; Neemias, Isaías, Jeremias, Ageu, Zacarias, Daniel, Malaquias, Ester sem pasta de pesquisa (marcados «SEM base/»)')
