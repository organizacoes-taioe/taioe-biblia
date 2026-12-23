"""São Gregório de Nazianzo (PG 35-38) por nome, frase típica e citação da LXX de II Macabeus (REGRAS_2MC em _2macabeus_gregos.py). Além disso, a Or. 15 (In Machabaeorum laudem) entra INTEIRA, repartida entre os caps. 6 e 7.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 2mc-gregos-nazianzeno.py

Grava 2macabeus/<ccc>/base/nazianzeno-or15-inteira.md (caps 6 e 7) e nazianzeno-<autor>-passagens.md. Aproximado: ler o contexto no PDF antes de citar.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2macabeus_gregos as G, _2macabeus_comum as C

AUT = {'Nazianzo': 'São Gregório de Nazianzo (329–390)'}
VOL = {'Nazianzo': '35–38'}
falhas, fontes = [], []
fontes += G.colher('Gregory of Nazianzus_PG 35-38', 'Nazianzo', [(x + '.pdf', x) for x in ['De pauperum amore', 'Funebris in laudem Caesarii fratris oratio', 'Funebris oratio in laudem Basilii Magni Caesareae in Cappado', 'In laudem sororis Gorgoniae', 'Funebris oratio in patrem 1', 'Apologetica', 'Apologeticus ad patrem', 'De moderatione in disputando', 'In laudem Heronis philosophi 1', 'Contra Julianum imperatorem i', 'Contra Julianum imperatorem ii', 'In sanctum baptisma', 'In sanctum pascha', 'In sancta lumina', 'In theophania', 'In pentecosten', 'In novam Dominicam 1', 'De pace i', 'De pace ii', 'De pace iii', 'Ad Julianum tributorum exaequatorem', 'De seipso et ad eos qui ipsum cathedram Constantinopolitanam', 'De vita sua', 'Epistulae', 'Epistulae theologicae', 'Carmina dogmatica', 'Carmina moralia', 'Carmina quae spectant ad alios', 'Carmina de se ipso', 'In laudem Athanasii', 'In laudem Cypriani', 'De theologia', 'De filio orat 29', 'De filio orat 30', 'De spiritu sancto', 'Comparatio vitarum']], falhas, 'nazianzo')
print(len(fontes), 'obras;', falhas)
# Or. 15, «Aos Macabeus» (PG 35,911-934): a obra inteira sobre 2 Mc 6-7
f15 = G.colher('Gregory of Nazianzus_PG 35-38', 'Nazianzo', [('In Machabaeorum laudem 1.pdf', 'In Machabaeorum laudem 1')], falhas, 'nazianzo')
for t, _a, tit, url in f15:
    G.obra_inteira('2mc-gregos-nazianzeno-or15', 'nazianzeno-or15', AUT['Nazianzo'], 'Or. 15, In Machabaeorum laudem (Εἰς τοὺς Μακκαβαίους)', '35,911-934', t, url,
                   'Gregório de Nazianzo, Or. 15 inteira (sobre os sete irmãos e a mãe, com Eleazar)',
                   'Obra inteira, não recorte: a homilia 15, em louvor dos Macabeus (2 Mc 6-7: Eleazar, os sete irmãos e a mãe), pregada talvez em Constantinopla (c. 379-381; festa de 1.º de agosto). A repartição entre o cap. 6 (Eleazar) e o 7 (os sete e a mãe) é por palavra-chave; Gregório trata Eleazar só de passagem (como pai espiritual dos sete). Texto da «Ψηφιακή Πατρολογία».')
PISTAS = [(1, 'Gregório de Nazianzo, Carmina I,1,12 (PG 37,471-474): lista dos livros do AT (22) sem Macabeus (o cânon, pista para o prólogo e para o uso do livro); o poema De seipso sobre os mártires e Or. 15: ver o arquivo nazianzeno-or15-inteira (indicação de memória, a conferir).')]
G.lote('2mc-gregos-nazianzeno', 'gregos-nazianzeno', 'nazianzeno', AUT, VOL, fontes, falhas, PISTAS, descr='Gregório de Nazianzo por nome, frase e LXX (discursos, Epístolas, Carmina; a Or. 15 fica à parte, inteira)', obras_txt='discursos, Epistulae e Carmina da PG 35–38 (a Or. 15 está no arquivo «inteira»)')
