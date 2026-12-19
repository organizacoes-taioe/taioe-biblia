"""Outros Padres gregos (PG 33, 39, 41–43): Cirilo de Jerusalém (Catecheses 4: o cânon, que exclui Tobias), Didimo, o Cego (Comentários a Zacarias, Eclesiastes, Jó, Salmos, Gênesis), Epifânio (Panarion; De mensuribus et ponderibus: o cânon; De prophetarum vita et obitu) e Anfilóquio, por nome, frase típica e citação da LXX de Tobias.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 tb-gregos-outros.py

Grava tobias/<ccc>/base/outros-<autor>-passagens.md (um arquivo por autor e capítulo; nenhum Padre grego comentou Tobias seguidamente: são passagens por nome, frase típica ou citação da LXX).
Obras da PG (khazarzar fora do ar: cópias do Wayback; as já extraídas em pesquisa/cache/ de outros livros são reaproveitadas). Aproximado: ler o contexto no PDF antes de citar.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _tobias_gregos as G, _tobias_comum as C

AUT = {'Cirilo de Jerusalém': 'São Cirilo de Jerusalém (c. 313–386)', 'Didimo': 'Dídimo, o Cego (c. 313–398)', 'Epifânio': 'Santo Epifânio de Salamina (c. 315–403)', 'Anfilóquio': 'Santo Anfilóquio de Icônio (c. 340–395)'}
VOL = {'Cirilo de Jerusalém': '33', 'Didimo': '39', 'Epifânio': '41–43', 'Anfilóquio': '39'}
falhas, fontes = [], []
fontes += G.colher('Cyrillus Hierosolymitanus_PG 33', 'Cirilo de Jerusalém', [(x + '.pdf', x) for x in ['Catecheses ad illuminandos', 'Procatechesis', 'Mystagogiae']], falhas, 'cirj')
fontes += G.colher('Didymus the Blind_PG 39', 'Didimo', [(x + '.pdf', x) for x in ['Commentarii in Zacchariam', 'Commentarii in Ecclesiasten', 'Commentarii in Job', 'Commentarii in Psalmos', 'In Genesim', 'De trinitate', 'Fragmenta in Psalmos', 'Fragmenta in Proverbia']], falhas, 'didimo')
fontes += G.colher('Epiphanius_PG 41-43', 'Epifânio', [(x + '.pdf', x) for x in ['Panarion', 'De mensuribus et ponderibus', 'De prophetarum vita et obitu', 'Ancoratus', 'Testimonia ex divinis et sacris scripturis']], falhas, 'epif')
fontes += G.colher('Amphilochius Iconiensis_PG 39', 'Anfilóquio', [(x + '.pdf', x) for x in ['Iambi ad Seleucum', 'Contra haereticos', 'In mulierem peccatricem', 'In Lazarum', 'In illud Pater']], falhas, 'anf')
print(len(fontes), 'obras;', falhas)
PISTAS = [(1, 'Cirilo de Jerusalém, Catecheses 4,33-36 (PG 33,496-500: os livros do Antigo Testamento, 22, sem Tobias), Anfilóquio, Iambi ad Seleucum (PG 37,1593-1598, o cânon: sem Tobias) e Epifânio, De mensuribus 4 (cânon): só dão ausência: ver os trechos, se achados (indicação de memória, a conferir).'), (12, 'Didimo, o Cego, Comentário a Zacarias (PG 39; «descobertos» em 1941 em Tura): cita Tobias várias vezes; os trechos só entram se achados acima (indicação de memória, a conferir).')]
G.lote('tb-gregos-outros', 'gregos-outros', 'outros', AUT, VOL, fontes, falhas, PISTAS, descr='Cirilo de Jerusalém, Didimo, Epifânio e Anfilóquio por nome, frase e LXX', obras_txt='Catecheses, Didimo (Zacarias, Eclesiastes, Jó, Salmos, Gênesis), Panarion, De mensuribus, Iambi')
