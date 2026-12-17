"""Pistas modernas de I Crônicas: paralelos com base pronta, Catecismo, Papas, santos modernos. Grupo `mod`.

    python3 -I -X utf8 pesquisa/ferramentas/base/1cr-mod-pistas.py

Só pistas (número, citação, link). Dois arquivos por capítulo, quando houver: `_pistas-mod-paralelos.md` (qual capítulo de 1 Sm, 2 Sm, 1 Rs, Gn, Js, Rt ou Sl, paralelo de 1 Cr, JÁ TEM `base/` pronta em `pesquisa/<livro>/<ccc>/base/`:
não se copia a base de lá; 1 Cr 10–21 é em boa parte paralelo de 1 Sm 31 e 2 Sm 5–24, e as genealogias de 1 Cr 1–3 e 5–9 repetem Gn, Nm, Js, Rt, 2 Sm e Ne) e `_pistas-mod.md` (Catecismo, Papas, santos modernos).
- Catecismo (pt-PT, vatican.va/archive/cathechism_po; varridas 26 das 27 páginas em 2026-12-17, as mesmas do cache de II Reis, por «1 Cr N, v» nas notas): só o § 441 (nota 48: 1 Cr 17,13, o Rei-Messias chamado «filho de Deus»).
- Papas e santos modernos (Teresa, João da Cruz, Francisco de Sales, Afonso, Newman): NÃO varridos; só as pistas gerais abaixo.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1cronicas_comum as C

G = 'mod'
GP = 'mod-paralelos'
CIC = 'https://www.vatican.va/archive/cathechism_po/index_new/'

# cap de 1 Cr -> [(pasta, [caps], descrição do paralelo)]
PAR = {
    1: [('genesis', [5, 10, 11, 25, 36], '1,1-4 = Gn 5; 1,5-23 = Gn 10; 1,24-27 = Gn 11,10-26; 1,28-34 = Gn 25,1-18; 1,35-54 = Gn 36 (reis de Edom)')],
    2: [('genesis', [29, 30, 35, 38], '2,1-2 = filhos de Jacó (Gn 29–30; 35,22-26); 2,3-4 = Judá e Tamar (Gn 38)'), ('josue', [7], '2,7: Acar (Acã), «o que perturbou Israel» = Js 7'),
        ('rute', [4], '2,9-15 = Rt 4,18-22 (de Farés a Davi)')],
    3: [('2samuel', [3, 5], '3,1-9 = 2 Sm 3,2-5 e 5,13-16 (filhos de Davi)')],
    4: [('josue', [15, 19], '4,28-33 = cidades de Simeão (Js 19,2-8)')],
    5: [('genesis', [35, 46, 49], '5,1-2 = Rúben, primogenitura de José (Gn 35,22; 49,3-4; 46,8-9)'), ('numeros', [32], '5,18-22: as duas tribos e meia'), ('2reis', [15, 17], '5,26: deportação (2 Rs 15,29; 17,6)')],
    6: [('exodo', [6], '6,1-3 e 16-30 = Ex 6,16-25'), ('numeros', [3, 26], '6,17-32 = Nm 3'), ('josue', [21], '6,39-66 = cidades levíticas, Js 21'), ('1samuel', [1], '6,19-23: genealogia de Samuel (1 Sm 1,1)')],
    7: [('genesis', [46], '7,1-13 = Gn 46,12-24'), ('numeros', [26], '7,14-40 = Nm 26')],
    8: [('1samuel', [9, 14], '8,33 = 1 Sm 9,1; 14,49-51'), ('2samuel', [4, 9], '8,34 = Meribaal (Mefiboset), 2 Sm 4; 9')],
    9: [('1cronicas', [8], '9,35-44 = 8,29-38, repetido')],
    10: [('1samuel', [31], '10,1-12 = 1 Sm 31 (morte de Saul); 10,13-14 é próprio de Crônicas')],
    11: [('2samuel', [5, 23], '11,1-9 = 2 Sm 5,1-10; 11,10-47 = 2 Sm 23,8-39 (os valentes)')],
    12: [('1samuel', [22, 27, 29, 30], '12,1-23 reúne os que vieram a Davi em Siceleg (1 Sm 27; 29–30; 22)'), ('2samuel', [2, 3], '12,23-40: Hebron (2 Sm 2–3)')],
    13: [('2samuel', [6], '13,1-14 = 2 Sm 6,1-11 (Oza)'), ('1samuel', [7], 'Cariat-Jearim: 1 Sm 7,1-2')],
    14: [('2samuel', [5], '14,1-17 = 2 Sm 5,11-25')],
    15: [('2samuel', [6], '15,25-16,3 = 2 Sm 6,12-19; 15,29 = 2 Sm 6,16 (Micol); 15,1-24 é próprio de Crônicas (os levitas)')],
    16: [('2samuel', [6], '16,1-3 = 2 Sm 6,17-19; 16,4-43 é próprio'), ('salmos', [96, 105, 106], '16,8-36 = Sl 105,1-15; 96,1-13; 106,1.47-48')],
    17: [('2samuel', [7], '17,1-27 = 2 Sm 7,1-29 (a profecia de Natã; diferenças em 17,13-14: «na minha casa e no meu reino»)')],
    18: [('2samuel', [8], '18,1-17 = 2 Sm 8')],
    19: [('2samuel', [10], '19,1-19 = 2 Sm 10')],
    20: [('2samuel', [11, 12, 21], '20,1-3 = 2 Sm 11,1; 12,26-31; 20,4-8 = 2 Sm 21,18-22')],
    21: [('2samuel', [24], '21,1-30 = 2 Sm 24 (o recenseamento, Ornã/Araúna); 21,1: «Satanás», em vez da ira do Senhor')],
    22: [('1reis', [5, 6, 8], 'a preparação do Templo: sem paralelo em Samuel; ver 1 Rs 5–8 (a construção)')],
    23: [('1reis', [1], '23,1 = 1 Rs 1,1 e 2,1 (Davi envelhecido, Salomão rei); o resto é próprio')],
    24: [('1samuel', [1, 2], 'Eli, Abiatar e Sadoc: 1 Sm 2,35; 2 Sm 8,17; 1 Rs 2,26-27 (as classes sacerdotais são próprias)')],
    28: [('1reis', [6, 8], 'o plano do Templo (28,11-19): 1 Rs 6; 8')],
    29: [('1reis', [1, 2, 3], '29,22-30 = a unção de Salomão e a morte de Davi (1 Rs 1,32-40; 2,10-12)')],
}


def main():
    base = os.path.join(C.RAIZ)
    for cap, itens in PAR.items():
        for pasta, caps, desc in itens:
            if pasta == '1cronicas':
                C.pista(cap, GP, f'Paralelo: {desc}; base própria em `pesquisa/1cronicas/{caps[0]:03d}/base/`.')
                continue
            prontos = []
            for c in caps:
                d = os.path.join(base, pasta, f'{c:03d}', 'base')
                n = len([f for f in os.listdir(d) if f.endswith('.md') and not f.startswith('_')]) if os.path.isdir(d) else 0
                prontos.append(f'{c}: {n} arquivos' if n else f'{c}: sem base ainda')
            C.pista(cap, GP, f'Paralelo em {pasta} {"/".join(str(c) for c in caps)} ({desc}); base pronta em `pesquisa/{pasta}/<ccc>/base/` ({"; ".join(prontos)}). NÃO copiada para cá: só vale aqui o que cita I Par. ou o texto próprio de Crônicas.')
    C.pista(17, G, f'Catecismo § 441 (nota 48: 1 Cr 17,13; Sl 2,7): o Rei-Messias prometido é chamado «filho de Deus» (adoção) — {CIC}p1s2cap2_422-682_po.html')
    C.pista(29, G, 'A oração de Davi (29,10-19) é lida como salmo responsorial (5ª-feira da 4ª semana e 6ª-feira da 33ª semana do Tempo Comum) e cântico das Laudes (segunda-feira da 1ª semana): ver `liturgia.md`. «Tudo vem de ti, e do teu próprio dom te demos» é o fundamento da oferta do Ofertório (oração «Benedictus es, Domine… quia de tua largitate accepimus»: Missal Romano, preparação das oferendas; conferir).')
    C.pista(16, G, 'Davi diante da arca e a dança (15–16) na tradição: Ambrósio (Apologia de David), Agostinho (Enarr. Sl 131) e Gregório Magno (Hom. Ez.) ver os arquivos de `base/`; modernos (Teresa de Ávila, Francisco de Sales, Newman, Bento XVI): não varridos. A Vigília da Assunção lê 1 Cr 15–16: a arca figura de Maria (`liturgia.md`).')
    C.pista(4, G, 'A oração de Jabes (4,9-10): popularizada no século XXI (B. Wilkinson); tradição antiga: Jerônimo (Quaestiones hebraicae, grupo latinos), Orígenes e Procópio (grupo gregos); modernos: não varridos.')
    C.pista(12, G, '«Filhos de Issacar, que entendiam os tempos» (12,32): citado desde os Padres para os «sinais dos tempos»; Francisco e Bento XVI não varridos.')
    for cap in C.CAPS:
        C.ausente(cap, G, 'Papas (Angelus, audiências, encíclicas) e santos modernos (Teresa de Ávila, João da Cruz, Francisco de Sales, Afonso, Luís de Granada, Newman): não varridos nesta rodada (só as pistas gerais acima, nos caps. 4, 12, 16, 17, 29).')
    C.gravar_extras(G)
    C.gravar_extras(GP)
    C.finalizar()


if __name__ == '__main__':
    main()
