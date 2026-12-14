"""Pistas modernas de II Reis: Catecismo, Papas, santos modernos. Grupo `mod`.

    python3 -I -X utf8 pesquisa/ferramentas/base/2rs-mod-pistas.py

Só pistas (número, citação, link): direito autoral da LEV/Santa Sé, não se copia.
- Catecismo (pt-PT, vatican.va/archive/cathechism_po; varridas 26 das 27 páginas (todas menos o Prólogo) por «2 Rs N, v» nas notas em 2026-12-14): só o § 2684 (nota 32: 2 Rs 2,9).
- Papas (páginas conferidas na web em 2026-12-14): Francisco, Angelus de 30/1/2022 (4º domingo do Tempo Comum C, Lc 4,21-30: Naamã, 2 Rs 5,1-14). Conferidos sem menção a Naamã ou Eliseu:
  Angelus de Francisco 13/10/2019, 3/2/2019, 29/7/2018, 2/7/2017, 9/10/2016; de Bento XVI 31/1/2010, 26/7/2009, 3/7/2011, 14/10/2007 (nenhum cita II Reis).
- Santos modernos (Teresa de Ávila, João da Cruz, Francisco de Sales, Afonso, Luís de Granada, Newman): não varridos; só pistas gerais, a conferir.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2reis_comum as C

G = 'mod'
CIC = 'https://www.vatican.va/archive/cathechism_po/index_new/'
VA = 'https://www.vatican.va/content/'
PISTAS = {
    1: ['Elias e o fogo do céu sobre os capitães de cinquenta (2 Rs 1,10-12): Lc 9,54 (os filhos do trovão); ver a Catena aurea (base). Santos modernos: não varridos.'],
    2: [f'Catecismo § 2684 (nota 32: 2 Rs 2,9): o carisma de uma testemunha pode passar a discípulos, «como o espírito de Elias o foi a Eliseu» (e a João Batista, Lc 1,17): as espiritualidades — {CIC}p4s1cap2_2650-2696_po.html',
        'Santa Teresa de Ávila (Elias e Eliseu, pais do Carmelo: Fundações, cap. 29; Moradas V,1,2) e São João da Cruz (Subida do Monte Carmelo): não varridos nesta rodada; conferir nos textos (Elias no carro de fogo; o manto e o «duplo espírito»).',
        f'Francisco, audiência de 7/10/2020 (catequese 9, «A oração de Elias»): trata de Elias em 1 Rs; não conferida a menção à assunção (2 Rs 2) — {VA}francesco/pt/audiences/2020/documents/papa-francesco_20201007_udienza-generale.html'],
    5: [f'Francisco, Angelus de 30/1/2022 (4º domingo do Tempo Comum C; Lc 4,21-30): Naamã, o sírio, que se humilha e mergulha sete vezes no rio (2 Rs 5,1-14), e a viúva de Sarepta como modelos de acolhimento — {VA}francesco/pt/angelus/2022/documents/20220130-angelus.html',
        'São Josemaria Escrivá: 1 ponto no escriva.org (En diálogo con el Señor, n. 50; 2 Rs 5,10: a simplicidade de Naamã): ver `_pistas-escriva.md`.',
        'Naamã como figura do batismo: Ambrósio (De mysteriis, De sacramentis; ver `ambrosio-de-mysteriis-trechos.md`), Agostinho e Tertuliano (De baptismo); modernos (Newman, Bossuet): não varridos.'],
    6: ['O machado que flutua (2 Rs 6,1-7) como figura da cruz e do batismo: Ambrósio (De sacramentis, `ambrosio-de-sacramentis-trechos.md`), Agostinho (sermões, em `agostinho-passagens-sobre-2reis.md`); modernos: não varridos.'],
    20: ['Ezequias doente e o sol que retrocede (2 Rs 20; Is 38): ver as passagens dos Padres em `base/` (Jerônimo sobre Is 36–39, Gregório), a conferir; modernos (Francisco de Sales, Bossuet): não varridos.'],
    22: ['O livro da Lei achado no templo (2 Rs 22–23; 2 Cr 34): ver as passagens dos Padres em `base/` (Jerônimo, Agostinho), a conferir; modernos: não varridos (Dei Verbum não o cita).'],
}


def main():
    for cap, ls in PISTAS.items():
        for l in ls:
            C.pista(cap, G, l)
    for cap in C.CAPS:
        C.ausente(cap, G, 'Santos modernos e Carmelo (Teresa, João da Cruz, Francisco de Sales, Afonso, Luís de Granada), Newman, Bossuet: não varridos nesta rodada (só as pistas gerais acima, em 1, 2, 5, 6, 20 e 22).')
    C.gravar_extras(G)
    C.finalizar()


if __name__ == '__main__':
    main()
