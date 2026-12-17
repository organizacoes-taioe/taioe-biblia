"""Pistas modernas de II Crônicas: paralelos com base pronta, Catecismo, Papas, santos modernos. Grupo `mod`.


    python3 -I -X utf8 pesquisa/ferramentas/base/2cr-mod-pistas.py

Só pistas (número, citação, link). Dois arquivos por capítulo, quando houver: `_pistas-mod-paralelos.md` (qual capítulo de 1 Rs, 2 Rs, Is, Jr, Esd, Sl ou Gn, paralelo de 2 Cr, JÁ TEM `base/` pronta em `pesquisa/<livro>/<ccc>/base/`:
não se copia a base de lá, só se conta quantos arquivos há e quantos são modernos) e `_pistas-mod.md` (Catecismo, Papas, santos modernos).
2 Cr 1–9 segue 1 Rs 3–11; 2 Cr 10–36 segue 1 Rs 12–2 Rs 25 (de modo seletivo; 2 Cr 30–31, 35 e partes de 15, 17, 19, 20, 29 são próprios).
- Catecismo: NÃO varrido nesta rodada para 2 Cr (o de I Crônicas achou só o § 441; conferir 2 Cr 7,14 e 36,22-23 no índice de citações do Catecismo).
- Papas e santos modernos: NÃO varridos; só as pistas gerais abaixo.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2cronicas_comum as C

G = 'mod'
GP = 'mod-paralelos'
CIC = 'https://www.vatican.va/archive/cathechism_po/index_new/'

# cap de 2 Cr -> [(pasta, [caps], descrição do paralelo)]
PAR = {
    1: [('1reis', [3], '1,1-13 = 1 Rs 3,4-15 (Gabaon, o sonho, a sabedoria)'), ('1reis', [10], '1,14-17 = 1 Rs 10,26-29 (carros e cavalos)')],
    2: [('1reis', [5], '2,1-17 = 1 Rs 5,15-32 (Hiram, os preparativos do Templo; hebr. 2,1 = Vg 2,2)')],
    3: [('1reis', [6, 7], '3,1-14 = 1 Rs 6 (o Templo); 3,15-17 = 1 Rs 7,15-22 (as colunas Jaquin e Booz)')],
    4: [('1reis', [7], '4,1-22 = 1 Rs 7,23-51 (mar de bronze, bacias, mobília)')],
    5: [('1reis', [8], '5,2–6,2 = 1 Rs 8,1-13 (a arca no Templo, a nuvem)')],
    6: [('1reis', [8], '6,3-42 = 1 Rs 8,14-53 (a oração de Salomão; 6,41-42 acrescentam Sl 132,8-10)'), ('salmos', [132], '6,41-42 = Sl 132,8-10')],
    7: [('1reis', [8, 9], '7,1-10 = 1 Rs 8,54-66 (fogo do céu e dedicação, só em Crônicas); 7,11-22 = 1 Rs 9,1-9 (a resposta do Senhor; 7,14 «se meu povo se humilhar» é próprio)')],
    8: [('1reis', [9], '8,1-18 = 1 Rs 9,10-28')],
    9: [('1reis', [10, 11], '9,1-12 = 1 Rs 10,1-13 (a rainha de Sabá); 9,13-28 = 1 Rs 10,14-29; 9,29-31 = 1 Rs 11,41-43')],
    10: [('1reis', [12], '10,1–11,4 = 1 Rs 12,1-24 (a divisão do reino)')],
    11: [('1reis', [12], '11,1-4 = 1 Rs 12,21-24; 11,5-23 é próprio (cidades fortificadas, os levitas)')],
    12: [('1reis', [14], '12,1-16 = 1 Rs 14,21-31 (Roboão e Sesac); 12,2-8 é próprio (Semaías)')],
    13: [('1reis', [15], '13,1-2.22-23(hebr. 14,1) = 1 Rs 15,1-8 (Abias); o discurso no monte Semarom é próprio')],
    14: [('1reis', [15], '14,1-4.(Vg 14,2-5) = 1 Rs 15,8-15 (Asa); a guerra com Zara, o Etíope, é própria')],
    15: [('1reis', [15], '15,16-19 = 1 Rs 15,13-16 (Maaca, a paz com Baasa); 15,1-15 é próprio (Azarias, filho de Oded)')],
    16: [('1reis', [15], '16,1-6 = 1 Rs 15,17-22 (Baasa e Ben-Adad); 16,11-14 = 1 Rs 15,23-24')],
    17: [('1reis', [15, 22], 'Josafá: 17,1 = 1 Rs 15,24; o resto é próprio de Crônicas (reforma e ensino da Lei)')],
    18: [('1reis', [22], '18,1-34 = 1 Rs 22,1-40 (Acab e o profeta Miqueias)')],
    19: [('1reis', [22], '19 é próprio (Jeú, os juízes); ver a continuação em 1 Rs 22,41-51')],
    20: [('1reis', [22], '20,31–21,1 = 1 Rs 22,41-51 (resumo de Josafá); a vitória do vale da Bênção (20,1-30) é própria')],
    21: [('2reis', [8], '21,1-20: 21,5-10 = 2 Rs 8,16-24 (Jorão); a carta de Elias (21,12-15) é própria')],
    22: [('2reis', [8, 9, 11], '22,1-9 = 2 Rs 8,25-29; 9,16-28 (Ocozias, Jeú); 22,10-12 = 2 Rs 11,1-3 (Atalia)')],
    23: [('2reis', [11], '23,1-21 = 2 Rs 11,4-20 (Joiada e Joás; a diferença: os levitas)')],
    24: [('2reis', [12], '24,1-14 = 2 Rs 12,1-17 (Joás e o Templo); 24,15-22 (a morte de Joiada, Zacarias apedrejado; Mt 23,35) é próprio; 24,23-27 = 2 Rs 12,18-22')],
    25: [('2reis', [14], '25,1-4 = 2 Rs 14,1-6; 25,11-28 = 2 Rs 14,7-20 (Amasias); 25,5-10 (os cem talentos) é próprio')],
    26: [('2reis', [14, 15], '26,1-4.21-23 = 2 Rs 14,21-22; 15,1-7 (Ozias, Azarias); 26,5-20 é próprio (o incenso, a lepra)')],
    27: [('2reis', [15], '27,1-9 = 2 Rs 15,32-38 (Joatão)')],
    28: [('2reis', [16], '28,1-4 = 2 Rs 16,1-4; 28,16-27 = 2 Rs 16,5-20 (Acaz); 28,5-15 (Oded, os cativos de Samaria) é próprio')],
    29: [('2reis', [18], '29,1-2 = 2 Rs 18,1-3; 29,3-36 (a purificação do Templo) é próprio')],
    30: [('2reis', [18], '30 é próprio (a Páscoa de Ezequias); cf. 2 Rs 18,4')],
    31: [('2reis', [18], '31,1 = 2 Rs 18,4; o resto (dízimos, divisão dos sacerdotes) é próprio')],
    32: [('2reis', [18, 19, 20], '32,1-23 = 2 Rs 18,13–19,37 (Senaqueribe); 32,24-33 = 2 Rs 20,1-21'), ('isaias', [36, 37, 38, 39], 'Is 36–39 = 2 Rs 18,13–20,19: o mesmo relato, no profeta')],
    33: [('2reis', [21], '33,1-20 = 2 Rs 21,1-18 (Manassés; a conversão em 33,10-17 é própria; Oração de Manassés, apócrifa); 33,21-25 = 2 Rs 21,19-26 (Amon)')],
    34: [('2reis', [22, 23], '34,1-33 = 2 Rs 22,1–23,3 (Josias, o livro da Lei); 34,3-7 e 34,8-13 diferem na ordem cronológica')],
    35: [('2reis', [23], '35,20-27 = 2 Rs 23,28-30 (Neco, a morte de Josias); 35,1-19 (a Páscoa de Josias) é própria; cf. 2 Rs 23,21-23')],
    36: [('2reis', [23, 24, 25], '36,1-4 = 2 Rs 23,30-35; 36,5-8 = 23,36–24,7; 36,9-10 = 24,8-17; 36,11-21 = 24,18–25,21 (o exílio)'), ('esdras', [1], '36,22-23 = Esd 1,1-3a (o decreto de Ciro); Jr 25,11-12; 29,10 (os setenta anos)'), ('jeremias', [25, 29], 'os setenta anos: Jr 25,11-12; 29,10')],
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
            C.pista(cap, GP, f'Paralelo em {pasta} {"/".join(str(c) for c in caps)} ({desc}); base pronta em `pesquisa/{pasta}/<ccc>/base/` ({"; ".join(prontos)}). NÃO copiada para cá: só vale aqui o que cita II Par. ou o texto próprio de Crônicas.')
    C.pista(7, G, '«Si humiliatus fuerit populus meus» (7,14) é a passagem mais usada de 2 Cr nos modernos (penitência nacional, intercessão); Papas e santos modernos: NÃO varridos.')
    C.pista(6, G, 'A oração de Salomão na dedicação do Templo (6,12-42; 1 Rs 8): as liturgias de dedicação de igreja a usam; ver `liturgia.md` (5, 6) e os Padres sobre 1 Rs 8.')
    C.pista(24, G, 'Zacarias apedrejado «entre o templo e o altar» (24,20-22) é o último mártir do AT em Mt 23,35 e Lc 11,51: ver `tomas-catena-aurea.md` (Mt 23 l. 11; Lc 11 l. 12) e Jerônimo (Comentário a Mateus 23,35: ver o arquivo de Jerônimo).')
    C.pista(26, G, 'Ozias e o incenso (26,16-21): o rei não pode ser sacerdote; tema de Gregório Magno (Regra pastoral) e dos medievais (Bernardo, Gerhoh) sobre a usurpação do sacerdócio: ver os arquivos `*-passagens-*` quando houver.')
    C.pista(33, G, 'Manassés arrependido (33,10-20): a Oração de Manassés (Vg, apêndice; LXX, Odes) NÃO está na Nova Vulgata; a Oração de Manassés (Vg, apêndice) é lida só em tradições fora do Lecionário romano.')
    C.pista(30, G, 'A Páscoa de Ezequias (30) e a de Josias (35): pistas só (não varrido).')
    C.pista(36, G, 'O fim do livro: o exílio e o decreto de Ciro (36,22-23) é o começo de Esdras; lido no 4º domingo da Quaresma (ano B): ver `liturgia.md`.')
    for cap in C.CAPS:
        C.ausente(cap, G, 'Papas (Angelus, audiências, encíclicas) e santos modernos (Teresa de Ávila, João da Cruz, Francisco de Sales, Afonso, Luís de Granada, Newman): não varridos nesta rodada (só as pistas gerais acima, nos caps. 6, 7, 24, 26, 30, 33, 36).')
    C.gravar_extras(G)
    C.gravar_extras(GP)
    C.finalizar()


if __name__ == '__main__':
    main()
