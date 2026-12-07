"""São Cesário de Arles (pseudo-Agostinho), Sermones suppositii de Scripturis (PL 39, Appendix), passagens sobre o Levítico, por capítulo. Grupo `latinos-cesario`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/lv-lat-cesario.py

Texto 7338 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.AuInAuH.SeSuDeS; o mesmo do Êxodo; cópia do cache de pesquisa/cache/exodo/). A Appendix da PL 39 não tem
sermão sobre o Levítico (os sermões XVI–XXVII são do Êxodo e o XXVIII em diante, de Números): só passagens que o citam, achadas por nota de Migne «(Levit. N, v)» (ex.:
«Levit. XIX, 2» e «Levit. XXVI, 12») e por palavra-chave (_levitico_mod_passagens.py, auxiliar do grupo modernos, só importado), APROXIMADO. Arquivo: cesario-passagens-sobre-o-levitico.md.
A correspondência com Cesário (Morin, CCSL 103–104) não foi conferida (edição com direito).
Os demais autores latinos pedidos como pistas (Ambrósio, Jerônimo, Agostinho em outras obras, Gregório Magno, Beda) já têm o corte das passagens nos scripts do grupo `modernos`
(lv-mod-ambrosio.py, lv-mod-jeronimo.py, lv-mod-agostinho.py, lv-mod-padres.py): não se repete aqui.
"""
import os, sys, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _levitico_comum as C
import _levitico_mod_passagens as P

OBRAS = {7338: ('Sermones suppositii de Scripturis (pseudo-Agostinho; Cesário de Arles)', 39)}
if __name__ == '__main__':
    P.rodar('latinos-cesario', 'cesario-passagens-sobre-o-levitico', 'São Cesário de Arles (pseudo-Agostinho), passagens sobre o Levítico',
            'São Cesário de Arles (c. 470–542), atribuído a Santo Agostinho na PL 39', 'Cesário (pseudo-Agostinho)', OBRAS, por_obra=3,
            nota_extra='Os Sermones suppositii são atribuídos a Cesário (CCSL 103–104) mas vêm na PL 39 como pseudo-Agostinho; não há sermão sobre o Levítico, só citações.')
