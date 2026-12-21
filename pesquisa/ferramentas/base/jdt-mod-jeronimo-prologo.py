"""São Jerônimo, Praefatio in librum Judith (PL 29, col. 37-40, texto do Corpus Corporum idno 7250). Grupo `mod-jeronimo-prologo`.

    python3 -I -X utf8 pesquisa/ferramentas/base/jdt-mod-jeronimo-prologo.py

Grava só o prólogo (até «INCIPIT LIBER JUDITH») no cap. 1. O texto da Vulgata de Judite (idno 7250) NÃO é gravado aqui (é do grupo dos latinos/Vulgata).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _judite_comum as C
import _judite_mod_passagens as P

if __name__ == '__main__':
    L = P.garantir(7250)
    fim = next(i for i, x in enumerate(L) if 'INCIPIT LIBER JUDITH' in x)
    corpo = C.cortar(L, 0, fim)
    C.gravar(1, 'jeronimo-prologus-in-iudith', 'São Jerônimo, Prólogo ao livro de Judite',
             {'Autor': 'São Jerônimo (c. 347–420)', 'Obra': 'Praefatio in librum Judith (Vulgata)', 'Passagem': 'Jdt, prólogo (livro apócrifo para os hebreus, aceito pelo Concílio de Niceia; traduzido do aramaico numa noite; Judite, exemplo de castidade)',
              'Edição': 'PL 29, col. 37-40 (Migne; texto do Corpus Corporum)', 'Fonte': C.cc_url(7250),
              'Cobre': 'o prólogo inteiro, até «INCIPIT LIBER JUDITH»; corte exato', 'Oriental': 'não', 'Língua': 'la'}, corpo,
             nota='Jerônimo traduziu Judite do aramaico (caldeu), «mais o sentido que a palavra», numa só lucubração, a pedido; por isso a Vulgata é mais curta e tem versículos próprios. Judite, «viúva, exemplo de castidade».')
    C.finalizar()
    P.registrar('mod-jeronimo-prologo', 'Jerônimo, Praefatio in librum Judith', [1], 'exato')
    print(len(corpo), 'caracteres')
