"""Pistas do grupo lat para Tobias: paralelos (com base pronta em outros livros), Jerônimo e a numeração, e os ausentes (Rábano, Caetano, Hugo, Isidoro, Alcuíno, Lira, Aurora).

    python3 -I -X utf8 pesquisa/ferramentas/base/tb-lat-pistas.py

Grava base/_pistas-lat-paralelos.md, base/_pistas-lat-extras.md e base/_ausentes-lat-obras.md. Não baixa nada. Os capítulos citados dos outros livros seguem a NV; livros sem pasta são marcados «SEM base/».
"""
import glob, os, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _tobias_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tb-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)
R = C.RAIZ
LAT = ('glossa', 'rabano', 'lapide', 'comestor', 'caetano', 'dionisio', 'beda', 'ambrosio', 'agostinho', 'jeronimo', 'medievais')
P = {
    1: [('2reis', 17, '1,2.15 (a deportação de Neftali por Salmanasar/Teglat-Falasar; 2 Rs 15,29; 17,1-6; 18,9-12)'), ('deuteronomio', 14, '1,6-8 (dízimos aos pobres, ao órfão e ao prosélito; Dt 14,22-29; 26,12)'),
        ('1reis', 12, '1,4-5 (os bezerros de Jeroboão; 1 Rs 12,26-33)'), ('2reis', 19, '1,18-21 (Senaquerib derrotado, 185 mil mortos; 2 Rs 19,35-37)')],
    2: [('deuteronomio', 14, '2,1-2 (o banquete de Pentecostes e o convite aos pobres; Dt 16,10-14)'), ('genesis', 24, '(Gn 24: a escolha de uma esposa na parentela, comparar o enviado e o anjo; cf. Tb 5–8)')],
    3: [('genesis', 24, '3,7-9 (Sara, filha de Raguel; as promessas e o casamento na parentela; Gn 24)'), ('jonas', 4, '3,6.13 (o desejo de morrer; Jn 4,3.8; Jó 3; 1 Rs 19,4)')],
    4: [('genesis', 24, '4,12 (casar na própria parentela, como os patriarcas: Noé, Abraão, Isaac, Jacó; Gn 24)'), ('proverbios', 19, '4,7-11.16-17 (a esmola como tesouro; Pr 19,17; Eclo 29,9-12; 3,30 «a esmola expia o pecado»; Dn 4,24)'),
        ('eclesiastico', 29, '4,7-11.15.17-18 (esmola, a regra de ouro «não faças a ninguém o que odeias»; Eclo 29,8-13; 31,15 [Vg]; 34,22: o salário do operário)'), ('mateus', 7, '4,15 (a regra de ouro; Mt 7,12; Lc 6,31)')],
    5: [('genesis', 24, '5,4-8 (o companheiro de viagem e o anjo que guia o filho para buscar esposa; Gn 24,7.40)'), ('exodo', 23, '5,4 (o anjo que vai adiante; Ex 23,20)')],
    6: [('genesis', 24, '6,10-18 (a esposa «destinada desde sempre»; Gn 24,14.44)'), ('genesis', 2, '6,18 (Eva dada a Adão como auxílio; Gn 2,18)')],
    7: [('genesis', 24, '7,9-13 (a bênção da noiva e o contrato; Gn 24,50-60)'), ('genesis', 29, '7,13 (o contrato de casamento; Gn 29)')],
    8: [('genesis', 2, '8,5-8 (a oração dos esposos; Gn 2,18-24; Is 54; Ef 5,22-33)'), ('levitico', 16, '8,2-3 (o incenso e o demônio fugido; Lv 16,12-13)')],
    9: [('genesis', 24, '9,1-6 (o enviado que busca, como o servo de Abraão; Gn 24)')],
    10: [('genesis', 24, '10,1-13 (a despedida de Rebeca e a volta; Gn 24,54-61; 28,20-22)'), ('genesis', 37, '10,4-7 (a mãe que chora o filho ausente; Gn 37,34-35; 45,26-28)')],
    11: [('isaias', 35, '11,13-15 (a cura dos cegos; Is 29,18; 35,5; 42,7; Mt 9,27-30)'), ('genesis', 46, '11,11-14 (o pai que revê o filho; Gn 46,29-30)')],
    12: [('isaias', 6, '12,12-15 (os sete anjos que estão diante de Deus; Is 6,2-3; Ap 8,2; Zc 4,10; Dn 7,10)'), ('eclesiastico', 3, '12,8-9 (a esmola livra da morte; Eclo 3,30; Pr 10,2; 11,4)'),
         ('genesis', 18, '12,18-19 (o anjo que «comeu» sem comer; Gn 18,8; 19,3; Jz 6,21; 13,15-16)'), ('jo', 1, '12,12-15 (o anjo apresenta a oração; cf. Jó 33,23-26; Ap 5,8; 8,3-4)')],
    13: [('isaias', 54, '13,11-18 (Jerusalém reconstruída de pedras preciosas; Is 54,11-12; 60,1-22; Ap 21,10-21)'), ('apocalipse', 21, '13,16-18 (a Jerusalém celeste; Ap 21,2.18-21; 22,5)'),
         ('deuteronomio', 32, '13,2.5 (Deus fere e cura, mata e faz viver; Dt 32,39; 1 Sm 2,6; Os 6,1)'), ('salmos', 146, '13,10-18 (louvor com alegria; Sl 146–148; Eclo 36)')],
    14: [('jonas', 3, '14,4.8 (a destruição de Nínive; Jn 3,4; Na 1–3; Sf 2,13-15)'), ('naum', 3, '14,4.8 (Na 3,1-19: a queda de Nínive)'), ('isaias', 2, '14,6-7 (a conversão das nações a Jerusalém; Is 2,2-4; 60,3-9; Zc 8,20-23)'),
         ('genesis', 50, '14,10-13 (sepultar os pais com honra; Gn 50,1-13)'), ('ester', 7, '14,10 (Amã e Mardoqueu; Est 7,9-10; Sl 7,16: o que cava a cova cai nela; Eclo 27,26-27)')],
}
for cap, itens in P.items():
    for livro, c, desc in itens:
        d = os.path.join(R, livro, f'{c:03d}', 'base')
        arqs = sorted(os.path.basename(f) for f in glob.glob(os.path.join(d, '*.md')) if not os.path.basename(f).startswith('_') and os.path.basename(f).startswith(LAT))
        if os.path.isdir(d):
            ex = f'; já tem {len(arqs)} arquivo(s) latinos/medievais ({", ".join(a[:-3] for a in arqs[:6])}{"…" if len(arqs) > 6 else ""})' if arqs else '; pasta base/ existe (sem arquivos latinos)'
        else:
            ex = '; SEM base/ nesse capítulo (ainda a fazer)'
        C.pista(cap, 'lat-paralelos', f'Tb {cap} ≈ {livro} {c}: {desc} — não copiar a base de lá; ver {livro}/{c:03d}/base/{ex}')

NL = ('Nicolau de Lira, Postilla litteralis super Biblia (Tobias): fora do Corpus Corporum e sem PDF limpo conferido; procurar no archive.org («Biblia sacra cum glossa ordinaria et postilla Nicolai de Lyra», '
      'edições do séc. XV–XVII, OCR ruim). Também Hugo de S. Caro (Postilla) e Dionísio já está feito (tb-lat-dionisio.py).')
AU = 'Pedro de Riga, Aurora: o «Tobias» em versos (Liber Tobiae) não está no Corpus Corporum (só fragmentos); procurar a edição Beichner (1965) ou impressos antigos no archive.org.'
for cap in C.CAPS:
    C.pista(cap, 'lat-extras', NL)
    C.pista(cap, 'lat-extras', AU)
    C.ausente(cap, 'lat-obras', 'Sem comentário a Tobias nem trecho dele: Rábano Mauro (PL 109 tem Judite, Ester, Sabedoria, Eclesiástico, Macabeus; nenhuma «expositio» de Tobias e, no Corpus, nada além de menções soltas em Eclo, Paralipômenos, Macabeus e Sabedoria — '
              'ver _pistas-lat-citacoes); Caetano (In omnes authenticos historiales libros, 1533: comenta Josué a Ester e Jó, e diz expressamente que não comentou Judite, Tobias e Macabeus: OCR conferido, só uma frase de abertura sobre isso); '
              'Hugo de S. Vítor e Angelomo (só Regum); Alcuíno e Isidoro (nada sobre Tobias nas Quaestiones).')
C.pista(1, 'lat-extras', 'Jerônimo, Prólogo a Tobias (Praefatio in librum Tobiae, ao bispo Cromácio e Heliodoro; PL 29): traduzido do aramaico em um só dia, ditado por um intérprete; tem a Glossa e o começo do Comestor discutindo o cânon (os hebreus o põem entre os apócrifos). Não baixado: a Glossa (Corpus 8970) e Lápide (Argumentum) o comentam.')
C.pista(1, 'lat-extras', 'Lápide, no «Argumentum» de Tobias (arquivo do cap. 1), discute autor, idade de Tobias e o texto (Vg, grego, aramaico) com Dionísio e a Glossa; o comentário de Beda (cap. 1) abre com «Liber sancti Patris Tobiae…».')
C.pista(4, 'lat-extras', 'Tb 4: os preceitos de Tobias a Tobias filho (4,3-21 NV; Vg 4,3-23) são a base do De Tobia de Ambrósio (tratado da usura, ambrosio-de-tobia.md, 24 caput) e da seção moral de Dionísio e Lápide; Gregório e Cipriano (De opere et eleemosynis) também citam Tb 4,8-12 (pistas-lat-citacoes).')
C.pista(7, 'lat-extras', 'Tb 6,16–8,10 (Vg 6,16-22; 7,12-13; 8,4-10): as «três noites de Tobias» de Jerônimo, sem paralelo exato no grego longo; Beda e Lápide as comentam em 6/7/8 (conferir o versículo).')
C.pista(12, 'lat-extras', 'Tb 12: os «sete anjos» (12,15) e Rafael «medicina de Deus»: Beda (cap. 12), Lápide e Dionísio comentam; paralelos Ap 8,2 e Zc 4,10 (_pistas-lat-paralelos).')
C.gravar_extras('lat-paralelos')
C.gravar_extras('lat-extras')
C.gravar_extras('lat-obras')
C.finalizar()
G.registrar(C, 'tb-lat-pistas.py', 'Pistas: paralelos (Gn 24, Is 54/60, Ap 21, Jn/Na, Eclo/Pr…), Lira, Aurora, Jerônimo; ausentes Rábano, Caetano, Hugo, Isidoro', ['_pistas-lat-paralelos', '_pistas-lat-extras', '_ausentes-lat-obras'],
            'só pistas; livros sem pasta de pesquisa marcados «SEM base/»')
