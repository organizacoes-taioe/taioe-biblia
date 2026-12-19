"""Pistas do grupo lat para Neemias: paralelos (com base pronta em outros livros), Esdras A / III Esdrae, obras que não deu para baixar (Lira, Aurora) e ausentes (Isidoro, Pseudo-Jerônimo).

    python3 -I -X utf8 pesquisa/ferramentas/base/ne-lat-pistas.py

Grava base/_pistas-lat-paralelos.md, base/_pistas-lat-extras.md, base/_ausentes-lat-isidoro.md e base/_ausentes-lat-pseudojeronimo.md. Não baixa nada.
Os capítulos citados seguem a NV (= hebraico) em todos os livros. Livros ainda sem pasta de pesquisa são marcados «SEM base/».
"""
import glob, os, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _neemias_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ne-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)

R = C.RAIZ
LAT = ('glossa', 'rabano', 'lapide', 'comestor', 'caetano', 'dionisio', 'hugo', 'isidoro', 'angelomo', 'pseudo', 'beda', 'ruperto', 'aurora', 'jeronimo-quaestiones', 'alcuino', 'agostinho-quaestiones', 'medievais')
# (livro, capítulo, o que paralela)
P = {
    1: [('daniel', 9, '1,5-11 (a oração penitencial de Neemias; cf. Dn 9,4-19 e Esd 9,6-15; Beda lê Ne 1 e Dn 9 juntos)'), ('deuteronomio', 30, '1,8-9 («lembra-te da palavra que mandaste a Moisés»: Dt 30,1-5; 4,25-31; Lv 26,33-45)'),
        ('levitico', 26, '1,8 (a dispersão e o retorno; Lv 26,33.40-45)'), ('esdras', 7, '1,11 (o rei Artaxerxes; Esd 7,1-26)'), ('esdras', 2, '1,2 (os do cativeiro e o resto; Esd 2)'),
        ('genesis', 40, '1,11 (o copeiro do rei; Gn 40; o copeiro de José)')],
    2: [('esdras', 7, '2,1-9 (a carta de Artaxerxes e a viagem; Esd 7,11-28; 8,22)'), ('esdras', 4, '2,10.19 (Sanabalat, Tobias, Gosem: a oposição; Esd 4,1-24)'), ('daniel', 9, '2,1 (a «ordem para reconstruir Jerusalém», Dn 9,25: os 490 anos; Beda, caput XVI, calcula a partir de Ne 2,1)'),
        ('2cronicas', 26, '2,13 (porta do Vale; 2 Cr 26,9)'), ('2cronicas', 32, '2,14 (a fonte do Rei, a piscina; 2 Cr 32,30; Is 7,3; 22,9-11)'), ('2cronicas', 33, '2,13-14 (o muro, a porta dos Peixes; 2 Cr 33,14)')],
    3: [('2cronicas', 26, '3,13-14.25-27 (a porta do Vale, as torres e o muro de Ozias; 2 Cr 26,9)'), ('2cronicas', 33, '3,26-27 (o muro de Ofel; 2 Cr 33,14)'), ('2cronicas', 27, '3,26-27 (Ofel; 2 Cr 27,3)'),
        ('jeremias', 31, '3,1.28 (a torre de Hananeel e a porta dos Cavalos; Jr 31,38-40)'), ('zacarias', 14, '3,1.31 (a porta de Benjamim, a torre de Hananeel; Zc 14,10)'), ('esdras', 10, '3,12 (as filhas de Salum; cf. Esd 10,40-44)')],
    4: [('esdras', 4, '4,1-17 (a oposição aos construtores; Esd 4,1-24: mesmos nomes)'), ('2cronicas', 20, '4,9-14 (orar e vigiar; 2 Cr 20,3-17)'), ('1reis', 8, '4,14 (lutai por vossos irmãos; Dt 20,1-4; 1 Mc 3,18-22)')],
    5: [('exodo', 22, '5,1-13 (não explorar o irmão pobre com usura; Ex 22,24; Lv 25,35-37; Dt 23,20)'), ('levitico', 25, '5,2-11 (Lv 25,35-43; o ano jubilar e a redenção de escravos)'), ('deuteronomio', 15, '5,5.8 (Dt 15,1-15: o ano sabático e a escravidão por dívida)'),
        ('2reis', 4, '5,5 (os filhos penhorados; 2 Rs 4,1-7)'), ('esdras', 7, '5,14-18 (o governador e a mesa; Esd 7; 8,35-36)')],
    6: [('esdras', 4, '6,5-7.17-19 (as cartas de Sanabalat e Tobias; Esd 4,7-23; 5,6-17)'), ('1reis', 22, '6,10-14 (a profetisa Noadias e os falsos profetas; cf. Jr 28; Ez 13,17-23)'), ('2cronicas', 33, '6,15 (o muro concluído em 52 dias; 2 Cr 33,14)')],
    7: [('esdras', 2, '7,6-72 = Esd 2,1-70 (a lista dos que voltaram; diferenças de número: Beda e Lápide as discutem)'), ('1cronicas', 9, '7,1-3.73 (porteiros, levitas e cantores; 1 Cr 9,17-34; Ne 11)'),
        ('1esdras', 5, '7,6-72 ≈ 1 Esdr 5,7-45 (a lista em III Esdrae)'), ('exodo', 28, '7,65 (Urim e Tummim; Ex 28,30; Nm 27,21)'), ('esdras', 8, '7,72–8,18 (Esdras e a Lei; Esd 7–8)')],
    8: [('1esdras', 9, '7,72–8,13 ≈ 1 Esdr 9,37-55 (Esdras A: a leitura da Lei, a festa de «nolite lugere»; paralelo mais próximo, sem pasta própria)'),
        ('esdras', 7, '8,1-12 (Esdras lê a Lei; Esd 7,6-10)'), ('levitico', 23, '8,13-18 (a festa das tendas; Lv 23,33-43)'), ('deuteronomio', 31, '8,1-18 (a leitura da Lei na festa das tendas do ano sabático; Dt 31,10-13)'),
        ('esdras', 3, '8,17 (a festa das tendas desde Josué; Esd 3,4)'), ('numeros', 29, '8,18 (sacrifícios das tendas; Nm 29,12-38)')],
    9: [('salmos', 105, '9,6-37 (a história de Israel em oração; Sl 105 [Vg 104]; 106 [105]; 78 [77]; 136 [135])'), ('salmos', 106, '9,6-37 (idem; Sl 106 [Vg 105])'), ('genesis', 15, '9,7-8 (Abraão, Ur, a aliança; Gn 12; 15; 17)'),
        ('exodo', 14, '9,9-12 (o Mar Vermelho, a coluna de nuvem e fogo; Ex 13–14)'), ('exodo', 19, '9,13-14 (o Sinai e a Lei; Ex 19–20)'), ('exodo', 32, '9,16-18 (o bezerro de ouro; Ex 32)'),
        ('numeros', 20, '9,15 (a água da rocha; Nm 20)'), ('deuteronomio', 8, '9,21 (quarenta anos no deserto; Dt 8,2-4)'), ('esdras', 9, '9,32-37 (a oração de Esdras; Esd 9,6-15)'), ('daniel', 9, '9,32-33 (Dn 9,4-19)')],
    10: [('esdras', 9, '10,29-31 (não casar com os povos da terra; Esd 9–10; Dt 7,3)'), ('exodo', 30, '10,33-34 (a terça parte do ciclo; Ex 30,11-16; o meio-siclo)'), ('levitico', 23, '10,32 (os sábados e as festas; Lv 23)'),
        ('numeros', 18, '10,36-40 (primícias, dízimos e primogênitos; Nm 18,8-32; Dt 14,22-29)'), ('esdras', 8, '10,1 (o governador Atersata; Esd 2,63; 8,9)'), ('1cronicas', 24, '10,35 (a lenha e as classes; cf. 1 Cr 24)')],
    11: [('1cronicas', 9, '11,3-36 ≈ 1 Cr 9,2-34 (os habitantes de Jerusalém; tradição textual comum, nomes divergentes)'), ('josue', 18, '11,25-36 (as cidades de Judá e Benjamim; Js 15; 18)'), ('1cronicas', 24, '11,10-14 (as classes sacerdotais; 1 Cr 24)'),
        ('esdras', 2, '11,3 (os netineus; Esd 2,43-58)')],
    12: [('1cronicas', 24, '12,1-7.12-21 (as classes sacerdotais; 1 Cr 24; Esd 2,36-39)'), ('esdras', 2, '12,1-9 (os que voltaram com Zorobabel e Josué; Esd 2; 3,2.8-9)'), ('1cronicas', 15, '12,24.36 (cantores e instrumentos de Davi; 1 Cr 15–16; 25)'),
        ('2cronicas', 5, '12,27-43 (a dedicação; 2 Cr 5,12-13; 7,1-6)'), ('esdras', 3, '12,46 (Davi e Asaf; Esd 3,10-11)')],
    13: [('deuteronomio', 23, '13,1-3 (amonitas e moabitas excluídos; Dt 23,4-9)'), ('numeros', 22, '13,2 (Balaão; Nm 22–24; 31,16)'), ('esdras', 9, '13,23-30 (casamentos mistos; Esd 9–10)'), ('1reis', 11, '13,26 (Salomão e as mulheres estrangeiras; 1 Rs 11,1-8)'),
         ('malaquias', 2, '13,23-29 (Ml 2,10-16)'), ('malaquias', 3, '13,10-13 (dízimos esquecidos; Ml 3,8-10)'), ('exodo', 20, '13,15-22 (o sábado; Ex 20,8-11; Jr 17,19-27)'), ('jeremias', 17, '13,15-22 (Jr 17,19-27: o sábado e as portas de Jerusalém)'),
         ('numeros', 18, '13,5.10-13 (dízimos e levitas; Nm 18,21-32)'), ('esdras', 10, '13,28 (o neto do sumo sacerdote, genro de Sanabalat; cf. Esd 10,18)')],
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
            ex = '; apócrifo Esdras A = «III Esdrae» na Vulgata (apêndice) e «1 Esdras» na LXX; sem pasta própria: ver Josefo, Ant. XI'
            C.pista(cap, 'lat-paralelos', f'Ne {cap} ≈ Esdras A: {desc} — não copiar{ex}')
            continue
        C.pista(cap, 'lat-paralelos', f'Ne {cap} ≈ {livro} {c}: {desc} — não copiar a base de lá; ver {livro}/{c:03d}/base/{ex}')

NL = ('Nicolau de Lira, Postilla litteralis super Biblia (Neemias): fora do Corpus Corporum e sem PDF limpo conferido; procurar no archive.org («Biblia sacra cum glossa ordinaria et postilla Nicolai de Lyra», '
      'edições do séc. XV–XVII, OCR ruim) ou na edição de Roma (1471–72). Também a «Postilla moralis» e as «Additiones» de Paulo de Burgos e Mateus Doring.')
AU = ('Pedro de Riga, Aurora: o «Liber Neemiae» em versos não está no Corpus Corporum (só fragmentos); procurar a edição Beichner (1965) ou impressos antigos no archive.org.')
for cap in C.CAPS:
    C.pista(cap, 'lat-extras', NL)
    C.pista(cap, 'lat-extras', AU)
    C.ausente(cap, 'lat-isidoro', 'Isidoro de Sevilha, Quaestiones in VT, «In Esdram» (PL 83, Corpus 21433): só 3 capítulos alegóricos sobre o retorno do cativeiro (v. esd-lat-isidoro.py); não há seção própria sobre Neemias (nenhuma menção a Neemias no texto).')
    C.ausente(cap, 'lat-pseudojeronimo', 'Pseudo-Jerônimo, Quaestiones Hebraicae in libros Paralipomenon/Regum (PL 23, Corpus 7140): sem seção nem remissão a Neemias («II Esdrae»); só a nota a 2 Cr 36,22 (v. esd-lat-pseudojeronimo.py).')
C.pista(1, 'lat-extras', 'Jerônimo, Prólogo a Esdras e Neemias (PL 28): vem no começo do arquivo da Glossa em Esd 1 («B. Hieronymi in Esdram et Nehemiam prologus»); o Liber II Esdrae da Glossa (Corpus 8962) não o repete.')
C.pista(1, 'lat-extras', 'Lápide, no «Argumentum» de Neemias (arquivo do cap. 1), discute se Neemias de Ne 1 é o mesmo de Esd 2,2 e 8,9 (Atersata): os latinos Salviano, Sánchez e outros dizem que sim.')
C.pista(1, 'lat-extras', 'Nota (esd-lat-lapide.py): o corte do cap. 10 de Esdras vai até a «SYNOPSIS» de Ne 1 e por isso leva o «Argumentum» de Neemias de Lápide (l. 103249–103437 do OCR), que o ne-lat-lapide.py também grava em Ne 1; revisar o recorte de Esd 10 se quiser tirar a duplicata.')
C.pista(2, 'lat-extras', 'Ne 2,1 e as setenta semanas de Daniel (Dn 9,25): Beda (L. III, caput XVI) conta os 490 anos a partir do vigésimo ano de Artaxerxes; Jerônimo (In Danielem), Júlio Africano e Eusébio (Demonstratio VIII) discutem a data: leitura própria dos grupos Padres/gregos.')
C.pista(8, 'lat-extras', 'Ne 8 ≈ 1 Esdr 9,37-55 (Esdras A / III Esdrae): a leitura da Lei por Esdras; sem pasta própria para Esdras A (ver as pistas _pistas-lat-paralelos).')
C.pista(8, 'lat-extras', 'Comestor, CAP. VIII «De inventione ignis» (fogo do altar escondido por Jeremias; 2 Mac 1,19-36): trecho intercalado na narrativa de Neemias; ver o arquivo do Comestor em Ne 7/8 (corte por DP, não é Ne 8).')
C.pista(13, 'lat-extras', 'Ne 13: «Memento mei, Deus meus» (13,14.22.31): fecho do livro; Beda, L. III, caput XXXVII.')
C.pista(10, 'lat-extras', 'Numeração: o «Cap. X» de Lápide e Dionísio abre em Vg 10,1 (= NV 10,2, a lista dos signatários), o de Caetano em Vg 10,28 (= NV 10,29).')
C.gravar_extras('lat-paralelos')
C.gravar_extras('lat-extras')
C.gravar_extras('lat-isidoro')
C.gravar_extras('lat-pseudojeronimo')
C.finalizar()
G.registrar(C, 'ne-lat-pistas.py', 'Pistas: paralelos (Esd, 1–2 Cr, Dn 9, Ml, Dt, Esdras A/III Esdrae…), Lira, Aurora; ausentes Isidoro e Pseudo-Jerônimo', ['_pistas-lat-paralelos', '_pistas-lat-extras', '_ausentes-lat-isidoro', '_ausentes-lat-pseudojeronimo'],
            'só pistas; Isaías, Jeremias, Zacarias, Daniel, Malaquias, Jó etc. sem pasta de pesquisa (marcados «SEM base/»)')
