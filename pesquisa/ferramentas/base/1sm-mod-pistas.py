"""Pistas modernas de I Samuel: Catecismo, Papas, santos modernos. Grupo `mod`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1sm-mod-pistas.py

Só pistas (número, citação, link): o direito autoral é da LEV/Santa Sé e não se copia.
- Catecismo (pt-PT, vatican.va/archive/cathechism_po, cache do Juízes; varredura das 27 páginas por «1 Sm», «Samuel», «Golias», «Abigail»): §§ 120, 436 (nota 25), 489 (nota 135), 633 (nota 533), 695 (nota 21), 2578-2579 e a nota 24 do § 2578.
  O número do parágrafo de uma nota foi lido da página; conferir.
- Papas: Francisco, audiência de 24/6/2020 (a oração de David, 1 Sm 16,1-13), achada por busca na web (não é varredura completa).
- Santos modernos (Francisco de Sales, Afonso de Ligório, Bossuet, João da Cruz, Teresa, Luís de Granada): NÃO varridos; só as pistas abaixo, de conhecimento geral, a conferir no corpus de cada um.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1samuel_comum as C

G = 'mod'
CIC = 'https://www.vatican.va/archive/cathechism_po/index_new/'
PISTAS = {
    1: [f'Catecismo da Igreja Católica § 489 (nota 135: «Cf. 1 Sm 1»): Ana, mãe de Samuel, entre as mulheres que preparam a plenitude dos tempos em Maria — {CIC}p1s2cap2_422-682_po.html',
        f'Catecismo § 120: o cânon do AT nomeia «os dois livros de Samuel» — {CIC}p1s1c2_50-141_po.html',
        f'Catecismo § 2578, nota 24 (1 Sm 1,9-18): a oração de Ana — {CIC}p4s1cap1_2566-2649_po.html'],
    2: ['Magnificat ↔ cântico de Ana: ver a pista da Catena aurea em Lc 1 e a base de liturgia (Laudes de quarta-feira, semana II).'],
    3: [f'Catecismo § 2578 (cita 1 Sm 3,9-10: «Falai, Senhor, que o vosso servo escuta»; Samuel aprende a escutar com Ana e Eli) — {CIC}p4s1cap1_2566-2649_po.html'],
    9: [f'Catecismo § 436 (nota 25: Cf. 1 Sm 9,16; 10,1; 16,1.12-13), a unção dos reis, em «Cristo» = ungido — {CIC}p1s2cap2_422-682_po.html'],
    10: [f'Catecismo § 436 (nota 25: Cf. 1 Sm 9,16; 10,1; 16,1.12-13) — {CIC}p1s2cap2_422-682_po.html'],
    12: [f'Catecismo § 2578 (cita 1 Sm 12,23: «longe de mim pecar contra o Senhor deixando de rogar por vós») — {CIC}p4s1cap1_2566-2649_po.html'],
    16: [f'Catecismo § 436 (nota 25) e § 695 (nota 21: Cf. 1 Sm 16,13, a unção e o Espírito) — {CIC}p1s2cap2_422-682_po.html ; {CIC}p1s2cap3_683-1065_po.html',
         'Papa Francisco, Audiência Geral de 24/6/2020 (Catequese 8: A oração de David; trata 1 Sm 16,1-13) — https://www.vatican.va/content/francesco/pt/audiences/2020/documents/papa-francesco_20200624_udienza-generale.pdf',
         'Catecismo § 2579 (David, o rei «segundo o coração de Deus») — ' + CIC + 'p4s1cap1_2566-2649_po.html'],
    28: [f'Catecismo § 633 (nota 533: Cf. Sl 89,49; 1 Sm 28,19; Ez 32,17-32): os mortos no Xeol, ligados à descida de Cristo aos infernos — {CIC}p1s2cap2_422-682_po.html'],
    24: ['Bossuet, Politique tirée des propres paroles de l\'Écriture sainte (1709), livros sobre a autoridade real e a pessoa do rei «cristo do Senhor» (Saul e Davi, 1 Sm 24 e 26): texto não conferido; edição escaneada em https://fr.wikisource.org/wiki/Auteur:Jacques-B%C3%A9nigne_Bossuet'],
    26: ['Bossuet, Politique tirée de l\'Écriture sainte: a pessoa do rei é sagrada (Davi poupa Saul): passagem não localizada; ver a pista do cap. 24.'],
}
GERAIS = [
    'São João da Cruz, Subida do Monte Carmelo, livro II (visões e palavras sobrenaturais; usa o episódio de Saul e da pitonisa de Endor?): NÃO conferido, de memória; abrir o texto para confirmar antes de usar (1 Sm 28).',
    'São Francisco de Sales, Filotéia e Tratado do Amor de Deus: citações de Davi e Saul não varridas; conferir no corpus (salesianos).',
    'Santo Afonso de Ligório: Glórias de Maria e Preparação para a morte citam Davi; 1 Sm não varrido.',
    'Santa Teresa de Jesus: citações de Davi e Saul (Caminho, Castelo Interior) não varridas.',
    'Luís de Granada, Guia de pecadores e Memorial da vida cristã: citações de Saul/Davi não varridas.',
]


def main():
    for cap, ls in PISTAS.items():
        for l in ls:
            C.pista(cap, G, l)
    for cap in C.CAPS:
        for l in GERAIS:
            if cap in (15, 28):
                C.pista(cap, G, l)
        C.ausente(cap, G, 'São Josemaria Escrivá, Bento XVI, Francisco de Sales, Afonso de Ligório, Teresa, João da Cruz, Luís de Granada: não varridos para este capítulo (só pistas gerais em 015 e 028).')
    C.gravar_extras(G)
    C.finalizar()


if __name__ == '__main__':
    main()
