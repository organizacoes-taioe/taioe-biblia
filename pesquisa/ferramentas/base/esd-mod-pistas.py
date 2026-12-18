"""Pistas modernas de Esdras: paralelos com base pronta, Catecismo, Papas, santos modernos. Grupo `mod`.

    python3 -I -X utf8 pesquisa/ferramentas/base/esd-mod-pistas.py

Só pistas. `_pistas-mod-paralelos.md` (capítulos paralelos de Esdras em 2 Cr, Is, Jr, Ag, Zc, Ne, Dn, Dt, que já têm `base/` em `pesquisa/<livro>/<ccc>/base/`: não se copia, só se conta quantos arquivos há e quantos são modernos)
e `_pistas-mod.md` (Catecismo, Papas, santos modernos). Catecismo, Papas e santos modernos: NÃO varridos.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _esdras_comum as C

G = 'mod'
GP = 'mod-paralelos'
CIC = 'https://www.vatican.va/archive/cathechism_po/index_new/'

# cap de 2 Cr -> [(pasta, [caps], descrição do paralelo)]
PAR = {
    1: [('2cronicas', [36], '1,1-3a = 2 Cr 36,22-23 (o decreto de Ciro; o fim de Crônicas é o começo de Esdras)'), ('isaias', [44, 45], 'Is 44,28; 45,1-13 (Ciro, o ungido que reconstrói Jerusalém e o Templo)'), ('jeremias', [25, 29], 'Jr 25,11-12; 29,10 (os setenta anos; «para que se cumprisse a palavra do Senhor por Jeremias»)')],
    2: [('neemias', [7], 'Esd 2,1-70 = Ne 7,6-72 (a lista dos que voltaram, com diferenças de números e nomes)')],
    3: [('ageu', [1, 2], 'a reconstrução do altar e o lançamento dos alicerces (3,8-13) cf. Ag 2,15-19; Zc 4,9; 8,9'), ('zacarias', [4, 8], 'Zc 4,9: «as mãos de Zorobabel lançaram os alicerces»')],
    4: [('ageu', [1], 'a oposição e a parada das obras (4,24) até o 2º ano de Dario (Ag 1,1)')],
    5: [('ageu', [1, 2], 'Esd 5,1-2: Ageu e Zacarias profetizam e Zorobabel e Josué retomam a obra (Ag 1,1-15; Zc 1,1; 4)'), ('zacarias', [1, 4], 'Zc 1–8')],
    6: [('ageu', [2], 'a conclusão do Templo (6,14-15) cf. Ag 2,1-9; Zc 6,9-15'), ('zacarias', [6, 7, 8], 'Zc 6–8')],
    7: [('neemias', [8], 'Esdras, o escriba, lê a Lei diante do povo (Ne 8; Neemias continua o relato de Esd 7–10)')],
    8: [('neemias', [8], 'Esd 8 prepara a vinda de Esdras; Ne 8 lê a Lei')],
    9: [('neemias', [9, 10, 13], 'a oração penitencial de Esdras (9,6-15) cf. Ne 9; os casamentos mistos, Ne 10,31; 13,23-27'), ('deuteronomio', [7], 'Dt 7,1-6 (a proibição dos casamentos com os povos da terra)'), ('daniel', [9], 'a oração penitencial de Dn 9,4-19')],
    10: [('neemias', [13], 'os casamentos mistos: Ne 13,23-31; Ne 10,31'), ('deuteronomio', [7], 'Dt 7,1-6; 23,4-9')],
}

MOD = ('agostinho-', 'ambrosio-', 'jeronimo-', 'gregorio-', 'bernardo-', 'medievais-', 'padres-', 'tomas-', 'liturgia', 'escriva', 'beda-', 'rabano-')


def main():
    base = os.path.join(C.RAIZ)
    for cap, itens in PAR.items():
        for pasta, caps, desc in itens:
            prontos = []
            for c in caps:
                d = os.path.join(base, pasta, f'{c:03d}', 'base')
                fs = [f for f in os.listdir(d) if f.endswith('.md') and not f.startswith('_')] if os.path.isdir(d) else []
                nm = len([f for f in fs if f.startswith(MOD)])
                prontos.append(f'{c}: {len(fs)} arquivos, {nm} de modernos/Padres latinos' if fs else f'{c}: sem base ainda')
            C.pista(cap, GP, f'Paralelo em {pasta} {"/".join(str(c) for c in caps)} ({desc}); base em `pesquisa/{pasta}/<ccc>/base/` ({"; ".join(prontos)}). NÃO copiada para cá.')
    C.pista(1, GP, 'O apócrifo grego Esdras A (LXX «Ἔσδρας Α»; Vulgata «III Esdrae», apêndice): 1 Esdr 2,1-14 ≈ Esd 1; 1 Esdr 5,7–9,55 ≈ Esd 2–10 e Ne 8; paralelo, NÃO é Esdras canônico; os Padres gregos o citam muito (Josefo, Ant. 11, o segue).')
    C.pista(1, G, 'Ciro e o edito (1,1-4): Is 44,28–45,1; o «ungido» (Is 45,1) e a volta dos vasos do Templo; lido na Missa de 2ª-feira da 25ª semana do Tempo Comum, ano ímpar: ver `liturgia.md`. Catecismo, Papas e santos modernos: NÃO varridos.')
    C.pista(3, G, 'O choro dos anciãos que viram o primeiro Templo (3,12-13) e o louvor «porque é bom, porque a sua misericórdia dura para sempre» (3,11; Sl 136): tema dos medievais sobre a segunda Casa; pistas só (não varrido).')
    C.pista(6, G, 'A dedicação do Templo e a Páscoa (6,16-22): lido na Missa de 3ª-feira da 25ª semana, ano ímpar: ver `liturgia.md`; o Comum da Dedicação de uma igreja usa outros textos (2 Cr 5–7).')
    C.pista(7, G, 'Esdras, «escriba perito na Lei de Moisés» (7,6.10): Isidoro, De ecclesiasticis officiis e Etymologiae; Agostinho (De civitate Dei 18; a conferir) e Isidoro o têm como restaurador dos livros; ver `*-passagens-sobre-esdras.md`.')
    C.pista(9, G, 'A oração penitencial de Esdras (9,5-15): lida na Missa de 4ª-feira da 25ª semana, ano ímpar (liturgia.md); Papas e santos modernos: NÃO varridos.')
    C.pista(10, G, 'Os casamentos mistos (Esd 9–10): tema discutido já nos Padres (a conferir nos arquivos de Jerônimo e Agostinho; cf. 1Cor 7,12-15); Catecismo NÃO varrido.')
    for cap in C.CAPS:
        C.ausente(cap, G, 'Papas (Angelus, audiências, encíclicas), Catecismo e santos modernos (Teresa de Ávila, João da Cruz, Francisco de Sales, Afonso, Newman): não varridos nesta rodada (só as pistas gerais nos caps. 1, 3, 6, 7, 9, 10).')
    C.gravar_extras(G)
    C.gravar_extras(GP)
    C.finalizar()
    import _esdras_mod_passagens as P
    P.registrar('mod-pistas', 'Pistas: paralelos 2 Cr, Is, Jr, Ag, Zc, Ne, Dn, Dt; Catecismo; modernos', C.CAPS, 'só pistas; Catecismo, Papas e santos modernos NÃO varridos')


if __name__ == '__main__':
    main()
