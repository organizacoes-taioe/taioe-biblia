"""Pseudo-Jerônimo, Quaestiones Hebraicae in libros Regum (PL 23, Corpus Corporum idno 7140). Grupo `mod-jeronimo-quaest`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2rs-mod-jeronimo-quaestiones.py

O texto do Corpus Corporum traz só «IN LIBRUM I REGUM», «II REGUM», «III REGUM» (= 1 Rs na NV) e os Paralipômenos; NÃO há «IN LIBRUM IV REGUM»
(o script confere). Por isso todos os capítulos de II Reis ficam como ausentes. Pista: a obra cita «IV Reg.» dentro dos Paralipômenos (varredura abaixo).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2reis_comum as C
import _2reis_mod_passagens as P

IDNO = 7140


def main():
    L = P.garantir(IDNO)
    cab = [l.strip() for l in L if re.match(r'^\s*IN LIBR\w+ ', l)]
    print('seções:', cab)
    assert not any('IV REG' in c or 'QUART' in c for c in cab), 'a obra tem IV Regum: refazer o script'
    for cap in C.CAPS:
        C.ausente(cap, 'mod-jeronimo-quaest', f'pseudo-Jerônimo, Quaestiones Hebraicae in libros Regum (PL 23, cc 7140): o texto do Corpus Corporum não traz «In librum IV Regum» (só I, II, III Regum e Paralipômenos); nada sobre 2 Rs {cap}.')
    C.gravar_extras('mod-jeronimo-quaest')
    C.finalizar()


if __name__ == '__main__':
    main()
