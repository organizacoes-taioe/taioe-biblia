"""Pistas modernas de II Samuel: Catecismo, Papas, santos modernos. Grupo `mod`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2sm-mod-pistas.py

Só pistas (número, citação, link): o direito autoral é da LEV/Santa Sé e não se copia.
- Catecismo (pt-PT, vatican.va/archive/cathechism_po, cache do Juízes; varredura das 27 páginas por «2 Sm», «Natan», «Urias», «Absalão», «Betsabé»): §§ 215 (2 Sm 7,28),
  238 (nota 39: 2 Sm 7,14), 441 (nota 47: 2 Sm 7,14), 709 (nota 71: 2 Sm 7; Sl 89; Lc 1,32-33), 1481 (liturgia bizantina: Natan perdoou a Davi), 1736 (nota 33: 2 Sm 12,7-15),
  2465 (nota 214: Pr 8,7; 2 Sm 7,28), 2538 (nota 271: 2 Sm 12,1-4, a inveja), 2579 (nota 25: 2 Sm 7,18-29). O número do parágrafo de uma nota foi lido da página; conferir.
- Papas: Francisco, audiência de 24/6/2020 (a oração de David) — achada por conhecimento do tema; conferir se trata 2 Sm 11–12 (o Miserere).
- Santos modernos (Francisco de Sales, Afonso de Ligório, Bossuet, Luís de Granada): NÃO varridos; só as pistas abaixo, de conhecimento geral, a conferir no corpus de cada um.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2samuel_comum as C

G = 'mod'
CIC = 'https://www.vatican.va/archive/cathechism_po/index_new/'
P1 = CIC + 'p1s2c1_198-421_po.html'
P2 = CIC + 'p1s2cap2_422-682_po.html'
P3 = CIC + 'p1s2cap3_683-1065_po.html'
PISTAS = {
    7: [f'Catecismo da Igreja Católica § 709 (nota 71: «Cf. 2 Sm 7; Sl 89; Lc 1,32-33»): o Reino prometido a Davi será obra do Espírito Santo — {P3}',
        f'Catecismo § 238 (nota 39: 2 Sm 7,14): Deus Pai «do rei de Israel» — {P1}',
        f'Catecismo § 441 (nota 47: 2 Sm 7,14; Sl 82,6): «filho de Deus» dado aos reis de Israel — {P2}',
        f'Catecismo § 215 (cita 2 Sm 7,28: «Decerto, Senhor Deus, Vós é que sois Deus e dizeis palavras de verdade») e § 2465 (nota 214) — {P1} ; {CIC}p3s2cap2_2196-2557_po.html',
        f'Catecismo § 2579 (nota 25: 2 Sm 7,18-29): a oração de Davi diante da promessa de Natã — {CIC}p4s1cap1_2566-2649_po.html',
        'Papa Bento XVI, homilias e Angelus do 4º domingo do Advento B (2 Sm 7 e Lc 1,26-38): não localizados nesta pré-pesquisa; procurar em vatican.va/content/benedict-xvi.'],
    11: [f'Catecismo § 1736 (nota 33: 2 Sm 12,7-15): Natan pede contas a Davi «após o adultério com a mulher de Urias e o assassinato deste» — {CIC}p3s1cap1_1699-1876_po.html',
         'São Francisco de Sales, Filotéia e Tratado do Amor de Deus: Davi e Urias, a queda de Davi como aviso (não varridos; conferir no corpus salesiano).',
         'Santo Afonso de Ligório, Preparação para a morte e Glórias de Maria: Davi adúltero e penitente (não varridos).',
         'Luís de Granada, Guia de pecadores: a queda de Davi (2 Sm 11) como exemplo dos perigos da vista (não varrido).',
         'Bossuet, Politique tirée des propres paroles de l\'Écriture sainte (1709): Davi, o poder do rei e o pecado de Urias (não conferido; edição escaneada em https://fr.wikisource.org/wiki/Auteur:Jacques-B%C3%A9nigne_Bossuet).'],
    12: [f'Catecismo § 1736 (nota 33: 2 Sm 12,7-15) — {CIC}p3s1cap1_1699-1876_po.html',
         f'Catecismo § 1481: a absolvição da liturgia bizantina («Deus, que pelo profeta Natan perdoou a David…») — {CIC}p2s2cap1_1420-1532_po.html',
         f'Catecismo § 2538 (nota 271: 2 Sm 12,1-4): a parábola da ovelha e a inveja — {CIC}p3s2cap2_2196-2557_po.html',
         'Papa Francisco, Audiência Geral de 24/6/2020 (Catequese «A oração de David»): conferir se trata 2 Sm 11–12 e o Miserere — https://www.vatican.va/content/francesco/pt/audiences/2020/documents/papa-francesco_20200624_udienza-generale.pdf',
         'São Francisco de Sales e Santo Afonso: o «tu es ille vir» e a penitência de Davi (não varridos).',
         'Bossuet, Sermon sur la pénitence / Méditations sur l\'Évangile: a penitência de Davi (não conferido).'],
    6: ['São Francisco de Sales, Tratado do Amor de Deus, livro de Davi dançando diante da arca (2 Sm 6,14) e Micol: passagem não localizada; conferir no corpus salesiano.',
        'Bossuet, Politique tirée de l\'Écriture sainte, livro sobre a religião e a arca (Oza): passagem não localizada.'],
    24: ['Bossuet, Politique tirée de l\'Écriture sainte: o recenseamento de Davi e a peste (2 Sm 24) como lição ao rei: passagem não localizada; conferir no texto.',
         'São Francisco de Sales, Tratado do Amor de Deus: Davi na peste, «sou eu que pequei» (2 Sm 24,17): não conferido.'],
    16: ['Santo Afonso de Ligório e São Francisco de Sales: a paciência de Davi com Semei (2 Sm 16,5-13) como modelo de mansidão: não varridos (conferir).'],
    18: ['São Francisco de Sales e Bossuet: o lamento de Davi por Absalão («Filho meu, Absalão») e o amor de pai: não varridos.'],
    22: [f'Catecismo: nenhuma citação de 2 Sm 22 encontrada na varredura das 27 páginas (o Sl 17/18 hebr.18 é o mesmo cântico: conferir as citações do Sl 18 no Catecismo).'],
}


def main():
    for cap, ls in PISTAS.items():
        for l in ls:
            C.pista(cap, G, l)
    for cap in C.CAPS:
        C.ausente(cap, G, 'São Josemaria Escrivá, Bento XVI, Francisco de Sales, Afonso de Ligório, Teresa, João da Cruz, Luís de Granada, Bossuet: não varridos para este capítulo (só as pistas gerais em 6, 7, 11, 12, 16, 18, 24).')
    C.gravar_extras(G)
    C.finalizar()


if __name__ == '__main__':
    main()
