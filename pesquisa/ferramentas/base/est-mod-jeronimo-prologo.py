"""São Jerônimo, Praefatio in librum Esther (PL 28, col. 1433-1435, Corpus Corporum idno 7200) e as notas dele aos acréscimos gregos. Grupo `mod-jeronimo-prologo`.

    python3 -I -X utf8 pesquisa/ferramentas/base/est-mod-jeronimo-prologo.py

Grava o prólogo (até «INCIPIT LIBER ESTHER») no cap. 1 e, em `jeronimo-notas-aos-acrescimos`, as frases em que Jerônimo avisa que o trecho seguinte NÃO está no hebraico
(Vg 10,3→10,4; 11,1; 11,2; 13,1-7; 13,8; 16,1): cap. 10, 1, 3, 4, 8. O texto da Vulgata (idno 7200) NÃO é gravado aqui (é do grupo dos latinos/Vulgata).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _ester_comum as C
import _ester_mod_passagens as P

IDNO = 7200


def acha(L, frase, ini=0):
    return next(i for i in range(ini, len(L)) if frase in L[i])


if __name__ == '__main__':
    L = P.garantir(IDNO)
    fim = acha(L, 'INCIPIT LIBER ESTHER')
    corpo = C.cortar(L, 0, fim)
    base = {'Autor': 'São Jerônimo (c. 347–420)', 'Língua': 'la', 'Oriental': 'não', 'Fonte': C.cc_url(IDNO),
            'Edição': 'PL 28, col. 1433-1448 (Migne; texto do Corpus Corporum idno 7200)'}
    C.gravar(1, 'jeronimo-praefatio-in-esther', 'São Jerônimo, Prefácio ao livro de Ester',
             dict(base, Obra='Praefatio in librum Esther (Vulgata)', Passagem='Est, prefácio (Vg; livro traduzido do hebraico, «verbo e verbo», contra a edição Vulgata antiga, que o enchia de acréscimos; dedicado a Paula e Eustóquio)',
                  Cobre='o prefácio inteiro, até «INCIPIT LIBER ESTHER»; corte exato'), corpo,
             nota='Jerônimo traduz o hebraico de Ester «palavra por palavra» e depois, em apêndice, reúne as partes só gregas (marcadas com obelo), que viram Vg 10,4–16,24. É a origem da numeração de 16 capítulos.')
    notas = [
        (10, 'Quae habentur in Hebraeo, plena fide expressi', 'Vg 10,3 → 10,4: «Quae habentur in Hebraeo, plena fide expressi. Haec autem, quae sequuntur, scripta reperi in editione Vulgata…» (Vg 10,4–13 = nosso 10,3a-3k, a explicação do sonho)', -7, 4),
        (1, 'Hoc quoque principium erat in editione Vulgata', 'Vg 11,1: «Hoc quoque principium erat in editione Vulgata, quod nec in Hebraeo, nec apud ullum fertur interpretatum» (a epístola Phurim e o sonho de Mardoqueu, Vg 11,2 = nosso 1,1a)', -5, 2),
        (3, 'Quae in sola Vulgata editione reperimus', 'Vg 13,1: «Quae in sola Vulgata editione reperimus. Epistolae autem hoc exemplar fuit» (o edito de Amã, nosso 3,13a-13h)', -4, 2),
        (4, 'Quae sequuntur, post eum locum scripta reperi', 'Vg 13,8: «Quae sequuntur, post eum locum scripta reperi…  Nec tamen habentur in Hebraico, et apud nullum penitus feruntur interpretum» (orações de Mardoqueu e de Ester, nosso 4,17a-17kk)', -1, 3),
        (8, 'quod et ipsum in Hebraico volumine non habetur', 'Vg 16,1: «Exemplar epistolae regis Artaxerxis… quod et ipsum in Hebraico volumine non habetur» (o edito a favor dos judeus, nosso 8,12a-12cc)', -3, 1),
    ]
    caps = [1]
    for cap, frase, ref, a, b in notas:
        i = acha(L, frase)
        c = C.cortar(L, max(0, i + a), i + b + 1)
        C.gravar(cap, 'jeronimo-notas-aos-acrescimos', 'São Jerônimo, notas aos acréscimos gregos de Ester',
                 dict(base, Obra='Liber Esther (Vulgata): notas do tradutor antes dos acréscimos gregos', Passagem=ref,
                      Cobre='só a nota (poucas linhas) com o fim do trecho anterior; o texto dos acréscimos está na Vulgata (grupo latinos)'), c,
                 nota='Frases de Jerônimo dentro do texto da Vulgata; por isso a numeração do prólogo de 16 capítulos (Vg) não coincide com a nossa: ' + C.NUMERACAO)
        caps.append(cap)
    C.finalizar()
    P.registrar('mod-jeronimo-prologo', 'Jerônimo, Praefatio in librum Esther e notas aos acréscimos', sorted(caps), 'exato (prefácio); notas por âncora de frase')
    print(len(corpo), 'caracteres; caps', sorted(caps))
