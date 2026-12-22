"""Pistas modernas de I Macabeus: Catecismo, Afonso de Ligório, Francisco de Sales, papas. Grupo `mod`.

    python3 -I -X utf8 pesquisa/ferramentas/base/1mc-mod-pistas.py

Só pistas (`_pistas-mod.md`). Catecismo: varridas as páginas em pt-PT já no cache (35 arquivos de 1reis/cic e josue/modernos/catecismo): n.º 120 (o cânon lista «os dois livros dos Macabeus») e,
de 2 Mc (NÃO é 1 Mc), os números sobre a ressurreição (2 Mc 7,9) e a oração pelos defuntos (2 Mc 12,45). Nenhuma citação de 1 Mc nessas páginas; as demais páginas do Catecismo e a nota de rodapé de
cada número NÃO foram varridas. Afonso de Ligório, Francisco de Sales, papas recentes (Bento XVI, Francisco, Leão XIV; as catequeses de JP II sobre o martírio): NÃO varridos.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1macabeus_comum as C
import _1macabeus_mod_passagens as P

G = 'mod'
CIC = 'https://www.vatican.va/archive/cathechism_po/index_new/'
if __name__ == '__main__':
    C.pista(1, G, 'Catecismo da Igreja Católica n.º 120: o cânon do Antigo Testamento lista «os dois livros dos Macabeus» — ' + CIC + 'p1s1c2_50-141_po.html')
    C.pista(1, G, 'Catecismo (os números sobre a ressurreição dos mortos e a oração pelos defuntos; ressurreição dos mártires Macabeus, 2 Mc 7,9; oração pelos defuntos, 2 Mc 12,45): É DE 2 Mc, não de I Macabeus — ' + CIC + 'p1s2cap3_683-1065_po.html')
    C.pista(2, G, 'Procurar: o zelo de Matatias (1 Mc 2,24-27.50-64) em santos modernos (Afonso de Ligório, Francisco de Sales, Leão XIII e Pio XII sobre o zelo e o martírio) e a «guerra justa» (CIC 2307-2317 não cita 1 Mc nas páginas varridas): NÃO varrido.')
    C.pista(4, G, 'Procurar: a Dedicação do templo (Encênias, Jo 10,22; 1 Mc 4,36-59) em papas e na liturgia da Dedicação (ver liturgia.md): NÃO varrido.')
    C.pista(8, G, 'Procurar: a aliança de Judas com Roma (1 Mc 8) em Leão XIII (doutrina social) e documentos sobre Igreja e Estado: NÃO varrido.')
    for cap in C.CAPS:
        C.ausente(cap, G, 'Catecismo (nas páginas varridas), Papas recentes e santos modernos: nenhuma varredura sistemática do texto de 1 Mc; ver as pistas dos caps. 1, 2, 4 e 8.')
    C.gravar_extras(G)
    P.registrar('mod-pistas', 'Pistas: Catecismo (n.º 120; 992 e 1032 são de 2 Mc), papas e santos modernos', C.CAPS, 'só pistas; Papas e santos modernos NÃO varridos')
