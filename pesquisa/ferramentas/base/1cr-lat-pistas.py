"""Pistas do grupo lat para 1 Crônicas: paralelos com base pronta em 1–2 Samuel, Gênesis etc., e obras que não deu para baixar (Lira, Aurora).

    python3 -I -X utf8 pesquisa/ferramentas/base/1cr-lat-pistas.py

Grava base/_pistas-lat-paralelos.md (paralelos: qual capítulo de outro livro tem base pronta, com os arquivos latinos que já existem lá) e base/_pistas-lat-extras.md (Lira, Aurora, Jerônimo). Não baixa nada.
Os capítulos citados seguem a NV (= hebraico) em todos os livros.
"""
import glob, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1cronicas_comum as C

R = C.RAIZ
LAT = ('glossa', 'rabano', 'lapide', 'comestor', 'caetano', 'dionisio', 'hugo', 'isidoro', 'angelomo', 'pseudo', 'beda', 'ruperto', 'aurora', 'jeronimo-quaestiones', 'alcuino', 'agostinho-quaestiones', 'medievais')
# (livro, capítulo, o que paralela)
P = {
    1: [('genesis', 5, '1,1-4 (Adão a Noé)'), ('genesis', 10, '1,5-23 (tábua das nações)'), ('genesis', 11, '1,24-27 (Sem a Abraão)'), ('genesis', 25, '1,28-34 (Ismael, Cetura, Esaú)'), ('genesis', 36, '1,35-54 (Esaú, Seir e reis de Edom)')],
    2: [('genesis', 29, '2,1-2 (filhos de Israel)'), ('genesis', 38, '2,3-4 (Judá e Tamar)'), ('josue', 7, '2,7 (Acã)'), ('rute', 4, '2,9-15 (Rão, Booz, Obed, Jessé)'), ('1samuel', 16, '2,13-16 (Jessé e seus filhos)'), ('2samuel', 17, '2,16-17 (Abigail, Amasa)'), ('numeros', 26, '2,1-55 (clãs)')],
    3: [('2samuel', 3, '3,1-4 (filhos de Davi em Hebron)'), ('2samuel', 5, '3,5-8 (filhos em Jerusalém)'), ('1reis', 11, '3,10 (Roboão; reis de Judá em 1–2 Rs)'), ('2reis', 24, '3,15-16 (últimos reis)'), ('2reis', 25, '3,17-19 (exílio de Joaquin)')],
    4: [('genesis', 38, '4,1 (Farés)'), ('genesis', 46, '4,1 (descendência de Judá)'), ('josue', 15, '4,13-15 (Otoniel, Caleb)'), ('josue', 19, '4,28-33 (cidades de Simeão)'), ('numeros', 26, '4,24 (clãs de Simeão)')],
    5: [('genesis', 29, '5,1 (Rúben, primogenitura)'), ('genesis', 49, '5,1-2 (bênção de Jacó)'), ('numeros', 32, '5,18-22 (Rúben, Gad, Manassés a leste)'), ('2reis', 15, '5,26 (Tiglat-Piléser)'), ('2reis', 17, '5,26 (exílio das tribos)')],
    6: [('exodo', 6, '6,1-3 e 5,29 (Levi, Aarão)'), ('numeros', 3, '6,1-30 (clãs levitas)'), ('josue', 21, '6,39-66 (cidades levíticas)'), ('1samuel', 1, '6,18-23 (Samuel, Elcana)'), ('salmos', 88, '6,18-33 (Hemã, Etã: títulos dos salmos)'), ('2samuel', 8, '6,34-38 (Sadoc, Abiatar)')],
    7: [('genesis', 46, '7,1-13 (filhos de Issacar, Benjamim, Neftali)'), ('numeros', 26, '7,14-40 (clãs de Manassés, Efraim, Aser)'), ('josue', 1, '7,27 (Josué, filho de Nun)')],
    8: [('genesis', 46, '8,1-5 (filhos de Benjamim)'), ('1samuel', 9, '8,33 (Cis, Saul)'), ('1samuel', 14, '8,33 (Jônatas)'), ('2samuel', 9, '8,34 (Meribaal)')],
    9: [('genesis', 35, '9,1 (genealogias)'), ('1reis', 7, '9,19-33 (porteiros e serviço do templo)')],
    10: [('1samuel', 31, '10,1-14 (morte de Saul em Gelboé)'), ('2samuel', 1, '10,1-12 (lamento; versículos paralelos)'), ('1samuel', 28, '10,13-14 (pitonisa; Saul consulta o espírito)')],
    11: [('2samuel', 5, '11,1-9 (Davi rei em Hebron e Jerusalém; Sião)'), ('2samuel', 23, '11,10-47 (os valentes de Davi)'), ('2samuel', 24, '11,18-19 (águas de Belém)')],
    12: [('1samuel', 27, '12,1-7 (Siceleg)'), ('1samuel', 29, '12,19-22 (filisteus não aceitam Davi)'), ('1samuel', 30, '12,21 (Siceleg, os amalecitas)'), ('2samuel', 5, '12,23-40 (Davi proclamado em Hebron)')],
    13: [('2samuel', 6, '13,1-14 (a arca; Oza e Obed-Edom)')],
    14: [('2samuel', 5, '14,1-17 (palácio de Hiram; filisteus em Baal-Perasim)')],
    15: [('2samuel', 6, '15,1-29 (levitas levam a arca; Micol)')],
    16: [('2samuel', 6, '16,1-3 (arca na tenda; oferendas)'), ('salmos', 105, '16,8-22 (Sl 105,1-15)'), ('salmos', 96, '16,23-33 (Sl 96)'), ('salmos', 106, '16,34-36 (Sl 106,1.47-48)')],
    17: [('2samuel', 7, '17,1-27 (profecia de Natã, a aliança davídica)')],
    18: [('2samuel', 8, '18,1-17 (vitórias de Davi; oficiais)')],
    19: [('2samuel', 10, '19,1-19 (Hanon, ameaça amonita)')],
    20: [('2samuel', 11, '20,1 (Rabá)'), ('2samuel', 12, '20,1-3 (coroa de Moloc; tomada de Rabá)'), ('2samuel', 21, '20,4-8 (gigantes de Gat)')],
    21: [('2samuel', 24, '21,1-30 (recenseamento e peste; eira de Ornã)')],
    22: [('2samuel', 7, '22,6-10 (promessa de Salomão como construtor)'), ('1reis', 5, '22,14-16 (materiais para o templo)')],
    23: [('numeros', 3, '23,6-23 (clãs levitas)'), ('numeros', 4, '23,24-32 (serviço dos levitas)'), ('1reis', 1, '23,1 (Davi nomeia Salomão rei)')],
    24: [('levitico', 10, '24,1-2 (Nadab e Abiú)'), ('2samuel', 8, '24,6 (Sadoc e Abimelec)'), ('numeros', 3, '24,1-19 (descendentes de Aarão)')],
    25: [('salmos', 88, '25,1-31 (cantores: Asaf, Hemã, Jedutun; títulos)')],
    26: [('numeros', 3, '26,1-32 (porteiros e tesouros)'), ('2reis', 12, '26,26-28 (dons consagrados)')],
    27: [('2samuel', 23, '27,1-15 (os 12 chefes mensais e os valentes)'), ('2samuel', 15, '27,33-34 (Aquitofel, Hušai)'), ('2samuel', 8, '27,34 (Joab, Abiatar)')],
    28: [('2samuel', 7, '28,2-7 (Davi quer construir o templo)'), ('exodo', 25, '28,11-19 (o modelo; arca e tenda)'), ('1reis', 8, '28,9-10 (dedicação do templo; fonte para 2 Cr 6)')],
    29: [('1reis', 1, '29,22-25 (unção de Salomão e Sadoc)'), ('1reis', 2, '29,26-30 (morte de Davi, reinado de 40 anos)'), ('1reis', 8, '29,10-19 (bênção de Davi; paralelo da oração de Salomão)')],
}
for cap, itens in P.items():
    for livro, c, desc in itens:
        d = os.path.join(R, livro, f'{c:03d}', 'base')
        arqs = sorted(os.path.basename(f) for f in glob.glob(os.path.join(d, '*.md')) if not os.path.basename(f).startswith('_') and os.path.basename(f).startswith(LAT))
        if os.path.isdir(d):
            ex = f'; já tem {len(arqs)} arquivo(s) latinos/medievais ({", ".join(a[:-3] for a in arqs[:6])}{"…" if len(arqs) > 6 else ""})' if arqs else '; pasta base/ existe (sem arquivos latinos)'
        else:
            ex = '; SEM base/ nesse capítulo (ainda a fazer)'
        C.pista(cap, 'lat-paralelos', f'1 Cr {cap} ≈ {livro} {c}: {desc} — não copiar a base de lá; ver {livro}/{c:03d}/base/{ex}')

NL = ('Nicolau de Lira, Postilla litteralis super Biblia (Paralipomenon, I): fora do Corpus Corporum e sem PDF limpo conferido; procurar no archive.org («Biblia sacra cum glossa ordinaria et postilla Nicolai de Lyra», '
      'edições do séc. XV–XVII, OCR ruim) ou na edição de Roma (1471–72). Também a «Postilla moralis» e as «Additiones» de Paulo de Burgos e Mateus Doring.')
AU = ('Pedro de Riga, Aurora: o «Liber Paralipomenon» em versos não está no Corpus Corporum (só fragmentos, sem 1 Cr); procurar a edição Beichner (1965) ou impressos antigos no archive.org.')
JE = ('Jerônimo, Prefácio aos Paralipômenos (Domnioni et Rogatiano, «Si Septuaginta interpretum…», PL 28, na Vulgata) e Carta 53 a Paulino («Paralipomenon liber, instrumenti veteris epitome»): '
      'lidos no grupo mod/Padres; aqui só pista, sobre o título «Verba dierum» e a função suplementar do livro.')
for cap in C.CAPS:
    C.pista(cap, 'lat-extras', NL)
    C.pista(cap, 'lat-extras', AU)
C.pista(1, 'lat-extras', JE)
C.pista(1, 'lat-extras', 'Prólogo de Rábano a Luís, o Piedoso (PL 109, 279 ss.): trata do livro inteiro; está no Corpus Corporum (texto 8903) antes do Livro I, fora do corte do cap. 1.')
for cap in (22, 28, 29):
    C.pista(cap, 'lat-extras', 'Beda, De templo Salomonis (PL 91) e De tabernaculo (Corpus 8463): fundo para os preparativos do templo por Davi (22, 28–29). Hugo de S. Vítor, De arca Noe e De arca morali, e Ricardo de S. Vítor, idem; só como pista.')
for cap in (15, 16, 25):
    C.pista(cap, 'lat-extras', 'Cantores, levitas e música do templo: Beda, Agostinho (Enarrationes in psalmos, títulos de Asaf, Hemã, Jedutun) e Cassiodoro, Expositio psalmorum (PL 70) — leitura dos grupos mod e Padres; não seguido aqui.')
C.gravar_extras('lat-paralelos')
C.gravar_extras('lat-extras')
C.finalizar()
