"""Santo Hilário de Poitiers, De Trinitate (PL 10; livro XII sobre Pr 8,22 «Dominus creavit me») e Tractatus super psalmos. Grupo `mod-hilario`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/pv-mod-hilario.py

Corte por citação de Migne «(Prov. N, v)» e frase da Nova Vulgata (APROXIMADO). Até 40 trechos por capítulo na De Trinitate (idno 6871).
"""
import os, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _proverbios_comum as C
_sp = importlib.util.spec_from_file_location("M", os.path.join(os.path.dirname(os.path.abspath(__file__)), "pv-mod-comum.py"))
M = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(M)

OBRAS = {6871: ('De Trinitate', '10'), 21450: ('Tractatus super psalmos', '9'), 6864: ('Commentarius in psalmos', '9'), 6863: ('Commentarius in Matthaeum', '9')}

if __name__ == '__main__':
    M.rodar('mod-hilario', 'hilario-de-trinitate-e-outras-sobre-proverbios', 'Santo Hilário de Poitiers, passagens sobre Provérbios (De Trinitate XII etc.)', 'Santo Hilário de Poitiers (c. 315–367)', 'Hilário', OBRAS, por_obra=40,
            nota_extra='O De Trinitate XII, 35–51 discute Pr 8,22 («O Senhor me criou»); ler o livro XII inteiro no Corpus Corporum (idno 6871).')
