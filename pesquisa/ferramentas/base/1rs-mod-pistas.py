"""Pistas modernas de I Reis: Catecismo, Papas, santos modernos. Grupo `mod`.

    python3 -I -X utf8 pesquisa/ferramentas/base/1rs-mod-pistas.py

Só pistas (número, citação, link): direito autoral da LEV/Santa Sé, não se copia.
- Catecismo (pt-PT, vatican.va/archive/cathechism_po; varredura das 32 páginas pelas notas «1 Rs N, v»; parágrafo achado pela chamada da nota, conferido onde indicado).
- Papas (páginas conferidas na web em 2026-12-13): Bento XVI, audiência de 15/6/2011 (1 Rs 18,20-40); Angelus de 24/7/2011 (1 Rs 3,9); Francisco, audiência de 7/10/2020 (Elias: 17,1; 18,20-40; 19,4; 19,9-13; 21),
  Santa Marta de 16/6/2014 e audiência de 24/2/2016 (Nabot, 1 Rs 21).
- Santos modernos (Teresa, João da Cruz, Sales, Afonso, Granada): não varridos; só pistas gerais, a conferir.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1reis_comum as C

G = 'mod'
CIC = 'https://www.vatican.va/archive/cathechism_po/index_new/'
VA = 'https://www.vatican.va/content/'
PISTAS = {
    3: [f'Bento XVI, Angelus de 24/7/2011 (17º domingo do Tempo Comum A; 1 Rs 3,9, o «coração dócil» de Salomão = a consciência) — {VA}benedict-xvi/pt/angelus/2011/documents/hf_ben-xvi_ang_20110724.html'],
    6: [f'Catecismo § 2130 (nota 62: 1 Rs 6,23-28; 7,23-26): os querubins e o mar de bronze no templo não contrariam a proibição das imagens — {CIC}p3s2cap1_2083-2195_po.html'],
    7: [f'Catecismo § 2130 (nota 62: 1 Rs 6,23-28; 7,23-26) — {CIC}p3s2cap1_2083-2195_po.html'],
    8: [f'Catecismo § 2580 (nota 26: 1 Rs 8,10-61): a oração da dedicação do templo — {CIC}p4s1cap1_2566-2649_po.html',
        f'Catecismo § 697 (nota 36: 1 Rs 8,10-12): a nuvem de glória que enche o templo, figura do Espírito — {CIC}p1s2cap3_683-1065_po.html'],
    17: [f'Catecismo §§ 2581-2584 (notas 27-32: 1 Rs 17,7-24; 18,20-39; 19,9-13), o texto central sobre Elias: pai dos profetas, a viúva de Sarepta, o Carmelo, o Horeb, a Transfiguração — {CIC}p4s1cap1_2566-2649_po.html (conferir: § 2583 traz as notas 30-32)',
         f'Bento XVI, audiência de 15/6/2011 («O homem em oração 6»): comenta 1 Rs 18,20-40; cita 17,17-24 e 19,1-4 de passagem — {VA}benedict-xvi/pt/audiences/2011/documents/hf_ben-xvi_aud_20110615.html',
         f'Francisco, audiência de 7/10/2020 (catequese 9, «A oração de Elias»): 1 Rs 17,1; 18,20-40; 19,4; 19,9-13 — {VA}francesco/pt/audiences/2020/documents/papa-francesco_20201007_udienza-generale.html',
         'Santa Teresa de Ávila (Elias, pai do Carmelo: Fundações, cap. 29; Moradas V,1,2 «nossos santos Padres») e São João da Cruz: não varridos nesta rodada; conferir nos textos.'],
    18: [f'Catecismo § 696 (nota 30: 1 Rs 18,38-39): o fogo que Elias faz descer sobre o sacrifício, símbolo do Espírito — {CIC}p1s2cap3_683-1065_po.html (a chamada fica no § 696 ou 685: conferir)',
         f'Catecismo § 2583 (nota 31: 1 Rs 18,20-39) e § 2582 (nota 28: 1 Rs 18,39) — {CIC}p4s1cap1_2566-2649_po.html',
         f'Catecismo § 2766 (nota 14: Mt 6,7; 1 Rs 18,26-29): os profetas de Baal e as «muitas palavras» — {CIC}p4s2_2759-2865_po.html',
         f'Bento XVI, audiência de 15/6/2011: o Carmelo, 1 Rs 18,20-40 — {VA}benedict-xvi/pt/audiences/2011/documents/hf_ben-xvi_aud_20110615.html',
         f'Francisco, audiência de 7/10/2020: 1 Rs 18,20-40 — {VA}francesco/pt/audiences/2020/documents/papa-francesco_20201007_udienza-generale.html'],
    19: [f'Catecismo § 2583 (nota 32: 1 Rs 19,9-13): Elias na «cavidade do rochedo» como Moisés; § 332 (nota 181: 1 Rs 19,5): o anjo que alimenta Elias; § 436 (nota 27: 1 Rs 19,16): a unção de Eliseu — {CIC}p4s1cap1_2566-2649_po.html ; {CIC}p1s2c1_198-421_po.html ; {CIC}p1s2cap2_422-682_po.html',
         f'Francisco, audiência de 7/10/2020: 1 Rs 19,4 (o desânimo) e 19,9-13 (a brisa suave) — {VA}francesco/pt/audiences/2020/documents/papa-francesco_20201007_udienza-generale.html',
         'São João da Cruz (Cântico Espiritual, est. 14-15, «o silvo dos ares amorosos») e Santa Teresa: a ligação com 1 Rs 19,12 («brisa suave») é interpretação comum, NÃO confirmada nesta rodada; conferir no comentário do próprio santo.',
         'Bento XVI, audiência de 15/6/2011: cita 19,1-4 só de passagem.'],
    21: [f'Catecismo § 2538 (nota 272: Gn 4,3-8; 1 Rs 21,1-29): a inveja que leva aos piores crimes (Nabot) — {CIC}p3s2cap2_2196-2557_po.html',
         f'Catecismo § 1295 (nota 114: 1 Rs 21,8): o selo de Jezabel, imagem do selo do Espírito — {CIC}p2s2cap1_1210-1419_po.html (conferir o número)',
         f'Francisco, Santa Marta, 16/6/2014 («Os pobres pagam sempre o preço da corrupção»): Nabot e Acab — {VA}francesco/pt/cotidie/2014/documents/papa-francesco_20140616_meditazioni-71.html',
         f'Francisco, audiência de 24/2/2016 (poder e serviço; Nabot) — {VA}francesco/pt/audiences/2016/documents/papa-francesco_20160224_udienza-generale.html',
         f'Francisco, audiência de 7/10/2020 cita 1 Rs 21,1-24 — {VA}francesco/pt/audiences/2020/documents/papa-francesco_20201007_udienza-generale.html'],
}


def main():
    for cap, ls in PISTAS.items():
        for l in ls:
            C.pista(cap, G, l)
    for cap in C.CAPS:
        C.ausente(cap, G, 'Santos modernos e Carmelo (Teresa, João da Cruz, Francisco de Sales, Afonso, Luís de Granada), Bossuet: não varridos nesta rodada (só as pistas gerais em 17 e 19).')
    C.gravar_extras(G)
    C.finalizar()


if __name__ == '__main__':
    main()
