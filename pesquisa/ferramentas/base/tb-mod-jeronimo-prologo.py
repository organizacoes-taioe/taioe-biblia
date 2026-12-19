"""São Jerônimo, Praefatio in librum Tobiae (a Cromácio e Heliodoro; PL 29, col. 23-26, texto do Corpus Corporum idno 7252). Grupo `mod-jeronimo-prologo`.

    python3 -I -X utf8 pesquisa/ferramentas/base/tb-mod-jeronimo-prologo.py

Grava só o prólogo (até «INCIPIT LIBER TOBIAE») no cap. 1. O texto da Vulgata de Tobias (idno 7252) NÃO é gravado aqui (é do grupo dos latinos/Vulgata).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _tobias_comum as C
import _tobias_mod_passagens as P

if __name__ == '__main__':
    L = C.cc_linhas(7252)
    fim = next(i for i, x in enumerate(L) if 'INCIPIT LIBER TOBIAE' in x)
    corpo = C.cortar(L, 0, fim)
    C.gravar(1, 'jeronimo-prologus-in-tobiam', 'São Jerônimo, Prólogo ao livro de Tobias (a Cromácio e Heliodoro)',
             {'Autor': 'São Jerônimo (c. 347–420)', 'Obra': 'Praefatio in librum Tobiae (Vulgata)', 'Passagem': 'Tb, prólogo (sobre a tradução do aramaico em um dia)',
              'Edição': 'PL 29, col. 23-26 (Migne; texto do Corpus Corporum)', 'Fonte': C.cc_url(7252),
              'Cobre': 'o prólogo inteiro, até «INCIPIT LIBER TOBIAE»; corte exato', 'Oriental': 'não', 'Língua': 'la'}, corpo,
             nota='Jerônimo traduziu Tobias do aramaico (caldeu), ditado por um intérprete a um notário, em um dia; por isso a Vulgata é mais curta e numera à parte.')
    C.finalizar()
    P.registrar('mod-jeronimo-prologo', 'Jerônimo, Prologus in Tobiam', [1], 'exato')
    print(len(corpo), 'caracteres')
