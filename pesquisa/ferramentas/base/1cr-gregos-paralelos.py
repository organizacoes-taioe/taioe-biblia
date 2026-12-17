"""Pistas de paralelos: que capítulo de 1–2 Samuel, 1 Reis, Gênesis, Êxodo, Números, Josué, Rute e Salmos já tem base e traz os mesmos gregos/orientais para o capítulo de 1 Cr.

    python3 -I -X utf8 1cr-gregos-paralelos.py

Não copia nada: só anota, em base/_pistas-gregos-paralelos.md de cada capítulo, onde olhar (a base de lá existe em pesquisa/<livro>/<ccc>/base/). Conferido pela presença da pasta.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1cronicas_comum as C

P = {
 1: [('genesis', '4–5, 10–11, 25; 36', 'genealogias de Adão a Esaú; Gn 36 = reis de Edom (1 Cr 1,43-54)')],
 2: [('genesis', '29–30, 38, 46', 'filhos de Israel, Judá e Tamar (38), Fares e Zara'), ('rute', '4', 'Boaz, Obed e Jessé (1 Cr 2,11-15)'), ('josue', '7', 'Acã/Acar (1 Cr 2,7)'), ('1samuel', '16–17', 'Jessé e seus filhos')],
 3: [('2samuel', '3, 5', 'os filhos de Davi nascidos em Hebron e Jerusalém (3,1-9; 2 Sm 3,2-5; 5,13-16)'), ('1reis', '1, 11, 14–15', 'sucessão dos reis de Judá')],
 4: [('josue', '15, 19', 'cidades de Judá e de Simeão'), ('genesis', '38', 'Selá')],
 5: [('genesis', '29, 35, 49', 'Rúben, o leito de Jacó e a primogenitura de José'), ('numeros', '26, 32', 'Gad e as tribos a leste do Jordão'), ('2reis', '15, 17', 'o exílio assírio (1 Cr 5,26)'), ('josue', '13, 22', 'a herança transjordânica')],
 6: [('genesis', '46', 'filhos de Levi'), ('exodo', '6', 'Gérson, Caat, Merari'), ('numeros', '3–4, 26, 35', 'levitas e cidades de refúgio'), ('josue', '21', 'cidades levíticas (1 Cr 6,54-81)')],
 7: [('genesis', '46', 'Issacar, Benjamim, Neftali, Manassés, Efraim, Aser'), ('numeros', '26', 'recenseamento das tribos'), ('josue', '17', 'Manassés e Efraim')],
 8: [('genesis', '46', 'filhos de Benjamim'), ('1samuel', '9, 14, 31', 'Saul, Cis, Ner, Jônatas')],
 9: [('1samuel', '1–3', 'os porteiros e Samuel'), ('2reis', '25', 'o exílio (1 Cr 9,1)'), ('esdras', '2; Ne 11', 'os que voltaram (paralelo; sem base nesta pasta)')],
 10: [('1samuel', '31', 'a morte de Saul em Gelboé (paralelo quase literal)'), ('2samuel', '1', 'o relato de Davi sobre a morte de Saul')],
 11: [('2samuel', '5, 23', 'Davi rei em Hebron e Jerusalém; os valentes (2 Sm 23,8-39)'), ('1samuel', '27–30', 'Siceleg e os valentes')],
 12: [('1samuel', '22, 27, 29–30', 'os que se juntaram a Davi (Siceleg, Adulam)'), ('2samuel', '2–5', 'o reino de Davi sobre todo Israel')],
 13: [('2samuel', '6', 'a arca, Oza e Obed-Edom (paralelo quase literal; 1 Sm 6–7, 2 Sm 6)'), ('1samuel', '6–7', 'a arca em Cariat-Jearim')],
 14: [('2samuel', '5', 'Hirão, filhos de Davi e as vitórias sobre os filisteus (2 Sm 5,11-25)')],
 15: [('2samuel', '6', 'a arca em Jerusalém, a dança de Davi e Micol (2 Sm 6,12-23)')],
 16: [('2samuel', '6', 'a arca na tenda; (v. 7-36: Salmos 96, 105, 106)'), ('salmos', '96, 105, 106', 'o cântico de 1 Cr 16,8-36 (Sl 105,1-15; 96; 106,1.47-48); a base de Salmos de lá cobre o texto')],
 17: [('2samuel', '7', 'a profecia de Natã e a oração de Davi (paralelo quase literal)'), ('1reis', '8', 'o templo e a promessa')],
 18: [('2samuel', '8', 'as conquistas de Davi e a administração (paralelo quase literal)')],
 19: [('2samuel', '10', 'Amon e os sírios (paralelo quase literal)')],
 20: [('2samuel', '11–12, 21', 'o cerco de Rabá; os gigantes filisteus (2 Sm 21,15-22)')],
 21: [('2samuel', '24', 'o recenseamento, a peste e a eira de Araúna/Ornã (paralelo; 1 Cr acrescenta Satanás)')],
 22: [('2samuel', '7', 'Davi não edifica o templo (2 Sm 7,13)'), ('1reis', '5–6, 8', 'os materiais e a construção por Salomão'), ('1reis', '2', 'o conselho de Davi a Salomão (1 Rs 2,1-4)')],
 23: [('1reis', '1', 'Salomão feito rei')],
 24: [('numeros', '3', 'Abiú e Nadab; Eleazar e Itamar; a ordem sacerdotal'), ('levitico', '10', 'Nadab e Abiú')],
 25: [('2reis', '', 'sem paralelo')],
 26: [('numeros', '3–4, 7', 'levitas, guardas e tesouros'), ('2samuel', '8', 'os despojos consagrados')],
 27: [('2samuel', '23', 'os valentes e os chefes (2 Sm 23; 8,16-18; 20,23-26)')],
 28: [('1reis', '5–8', 'o plano do templo (paralelo de 1 Rs 6–7: o modelo)'), ('2samuel', '7', 'a promessa'), ('1reis', '2', 'o conselho de Davi')],
 29: [('1reis', '1–2', 'Salomão ungido segunda vez, o fim de Davi (1 Rs 1,28–2,12)'), ('2samuel', '5', 'o reinado de Davi (1 Cr 29,26-28)')],
}
n = 0
for cap, itens in P.items():
    for livro, caps, nota in itens:
        if caps in ('', 'sem paralelo'):
            continue
        existe = os.path.isdir(os.path.join(C.RAIZ, livro)) if livro in ('genesis', 'exodo', 'levitico', 'numeros', 'josue', 'rute', '1samuel', '2samuel', '1reis', '2reis', 'salmos', 'juizes', 'deuteronomio') else False
        marca = 'base existente em pesquisa/%s/<ccc>/base/' % livro if existe else 'sem base nesta pasta'
        C.pista(cap, 'gregos-paralelos', f'{livro} {caps}: {nota}; {marca}. Os gregos e os orientais (Teodoreto, Procópio, Cirilo, Efrém, Afraates) de lá valem aqui; NÃO foram copiados.')
        n += 1
C.pista(25, 'gregos-paralelos', 'Sem paralelo em Samuel e Reis: os cantores Asaf, Hemã e Jedutun (1 Cr 25) só têm os Padres que comentam os títulos dos Salmos (ver padres-*-passagens.md).')
C.gravar_extras('gregos-paralelos')
C.finalizar()
print(n, 'pistas')
