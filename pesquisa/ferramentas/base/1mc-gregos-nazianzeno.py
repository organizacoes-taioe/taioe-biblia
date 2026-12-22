"""São Gregório de Nazianzo (PG 35-38) por nome, frase típica e citação da LXX de I Macabeus (REGRAS_1MC em _1macabeus_gregos.py). Nenhum Padre grego comentou I Macabeus seguidamente: são passagens.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 1mc-gregos-nazianzeno.py

Grava 1macabeus/<ccc>/base/nazianzeno-<autor>-passagens.md. Aproximado: ler o contexto no PDF antes de citar.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1macabeus_gregos as G, _1macabeus_comum as C

AUT = {'Nazianzo': 'São Gregório de Nazianzo (329–390)'}
VOL = {'Nazianzo': '35–38'}
falhas, fontes = [], []
fontes += G.colher('Gregory of Nazianzus_PG 35-38', 'Nazianzo', [(x + '.pdf', x) for x in ['De pauperum amore', 'Funebris in laudem Caesarii fratris oratio', 'Funebris oratio in laudem Basilii Magni Caesareae in Cappado', 'In laudem sororis Gorgoniae', 'Funebris oratio in patrem 1', 'Apologetica', 'Apologeticus ad patrem', 'De moderatione in disputando', 'In laudem Heronis philosophi 1', 'Contra Julianum imperatorem i', 'Contra Julianum imperatorem ii', 'In sanctum baptisma', 'In sanctum pascha', 'In sancta lumina', 'In theophania', 'In pentecosten', 'In novam Dominicam 1', 'De pace i', 'De pace ii', 'De pace iii', 'Ad Julianum tributorum exaequatorem', 'De seipso et ad eos qui ipsum cathedram Constantinopolitanam', 'De vita sua', 'Epistulae', 'Epistulae theologicae', 'Carmina dogmatica', 'Carmina moralia', 'Carmina quae spectant ad alios', 'Carmina de se ipso', 'In Machabaeorum laudem 1', 'In laudem Athanasii', 'In laudem Cypriani', 'De theologia', 'De filio orat 29', 'De filio orat 30', 'De spiritu sancto', 'Comparatio vitarum']], falhas, 'nazianzo')
print(len(fontes), 'obras;', falhas)
PISTAS = [(1, 'Gregório de Nazianzo, Carmina I,1,12 (PG 37,471-474): lista dos livros do AT (22) sem Macabeus; Or. 15 (In Machabaeorum laudem) é sobre 2 Mc 6-7: só pista de 2 Mc, nada gravado se o contexto for dos sete irmãos (indicação de memória, a conferir).')]
G.lote('1mc-gregos-nazianzeno', 'gregos-nazianzeno', 'nazianzeno', AUT, VOL, fontes, falhas, PISTAS, descr='Gregório de Nazianzo por nome, frase e LXX (discursos, Epístolas, Carmina)', obras_txt='discursos, Epistulae e Carmina da PG 35–38')
