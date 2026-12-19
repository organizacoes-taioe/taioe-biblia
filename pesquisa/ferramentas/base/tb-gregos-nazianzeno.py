"""São Gregório de Nazianzo (PG 35–38): discursos (De pauperum amore, Funebris in Caesarium, Gorgoniam, Basilii), Epistulae e Carmina (o poema sobre os livros bíblicos, I,1,12, exclui Tobias do cânon), por nome, frase típica e citação da LXX de Tobias.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 tb-gregos-nazianzeno.py

Grava tobias/<ccc>/base/nazianzeno-<autor>-passagens.md (um arquivo por autor e capítulo; nenhum Padre grego comentou Tobias seguidamente: são passagens por nome, frase típica ou citação da LXX).
Obras da PG (khazarzar fora do ar: cópias do Wayback; as já extraídas em pesquisa/cache/ de outros livros são reaproveitadas). Aproximado: ler o contexto no PDF antes de citar.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _tobias_gregos as G, _tobias_comum as C

AUT = {'Nazianzo': 'São Gregório de Nazianzo (329–390)'}
VOL = {'Nazianzo': '35–38'}
falhas, fontes = [], []
fontes += G.colher('Gregory of Nazianzus_PG 35-38', 'Nazianzo', [(x + '.pdf', x) for x in ['De pauperum amore', 'Funebris in laudem Caesarii fratris oratio', 'Funebris oratio in laudem Basilii Magni Caesareae in Cappado', 'In laudem sororis Gorgoniae', 'Funebris oratio in patrem 1', 'Apologetica', 'Apologeticus ad patrem', 'De moderatione in disputando', 'In laudem Heronis philosophi 1', 'Contra Julianum imperatorem i', 'Contra Julianum imperatorem ii', 'In sanctum baptisma', 'In sanctum pascha', 'In sancta lumina', 'In theophania', 'In pentecosten', 'In novam Dominicam 1', 'De pace i', 'De pace ii', 'De pace iii', 'Ad Julianum tributorum exaequatorem', 'De seipso et ad eos qui ipsum cathedram Constantinopolitanam', 'De vita sua', 'Epistulae', 'Epistulae theologicae', 'Carmina dogmatica', 'Carmina moralia', 'Carmina quae spectant ad alios', 'Carmina de se ipso', 'In Machabaeorum laudem 1', 'In laudem Athanasii', 'In laudem Cypriani', 'De theologia', 'De filio orat 29', 'De filio orat 30', 'De spiritu sancto', 'Comparatio vitarum']], falhas, 'nazianzo')
print(len(fontes), 'obras;', falhas)
PISTAS = [(1, 'Gregório de Nazianzo, Carmina I,1,12 (Περὶ τῶν γνησίων βιβλίων τῆς θείας γραφῆς, PG 37,471-474): lista os livros do Antigo Testamento (22) sem Tobias nem Judite: ver o trecho, se achado; a lista só dá ausência.'), (8, 'Gregório de Nazianzo, Or. 37 (sobre o matrimônio, «Quando Jesus terminou estes discursos») e Or. 40 (o batismo): ver os trechos, se achados (indicação de memória, a conferir).')]
G.lote('tb-gregos-nazianzeno', 'gregos-nazianzeno', 'nazianzeno', AUT, VOL, fontes, falhas, PISTAS, descr='Gregório de Nazianzo por nome, frase e LXX (discursos, Epístolas, Carmina)', obras_txt='discursos, Epistulae e Carmina da PG 35–38')
