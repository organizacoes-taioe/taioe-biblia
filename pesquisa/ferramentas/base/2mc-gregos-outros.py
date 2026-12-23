"""Cirilo de Jerusalém, Dídimo, Epifânio, Anfilóquio (e Metódio, se disponível) por nome, frase típica e citação da LXX de II Macabeus (REGRAS_2MC em _2macabeus_gregos.py). Nenhum Padre grego comentou II Macabeus seguidamente: são passagens.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 2mc-gregos-outros.py

Grava 2macabeus/<ccc>/base/outros-<autor>-passagens.md. Aproximado: ler o contexto no PDF antes de citar.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2macabeus_gregos as G, _2macabeus_comum as C

AUT = {'Cirilo de Jerusalém': 'São Cirilo de Jerusalém (c. 313–386)', 'Didimo': 'Dídimo, o Cego (c. 313–398)', 'Epifânio': 'Santo Epifânio de Salamina (c. 315–403)', 'Anfilóquio': 'Santo Anfilóquio de Icônio (c. 340–395)'}
VOL = {'Cirilo de Jerusalém': '33', 'Didimo': '39', 'Epifânio': '41–43', 'Anfilóquio': '39'}
falhas, fontes = [], []
fontes += G.colher('Cyrillus Hierosolymitanus_PG 33', 'Cirilo de Jerusalém', [(x + '.pdf', x) for x in ['Catecheses ad illuminandos', 'Procatechesis', 'Mystagogiae']], falhas, 'cirj')
fontes += G.colher('Didymus the Blind_PG 39', 'Didimo', [(x + '.pdf', x) for x in ['Commentarii in Zacchariam', 'Commentarii in Ecclesiasten', 'Commentarii in Job', 'Commentarii in Psalmos', 'In Genesim', 'De trinitate', 'Fragmenta in Psalmos', 'Fragmenta in Proverbia']], falhas, 'didimo')
fontes += G.colher('Epiphanius_PG 41-43', 'Epifânio', [(x + '.pdf', x) for x in ['Panarion', 'De mensuribus et ponderibus', 'De prophetarum vita et obitu', 'Ancoratus', 'Testimonia ex divinis et sacris scripturis']], falhas, 'epif')
fontes += G.colher('Amphilochius Iconiensis_PG 39', 'Anfilóquio', [(x + '.pdf', x) for x in ['Iambi ad Seleucum', 'Contra haereticos', 'In mulierem peccatricem', 'In Lazarum', 'In illud Pater']], falhas, 'anf')
print(len(fontes), 'obras;', falhas)
PISTAS = [(1, 'Cirilo de Jerusalém, Catecheses 4,33-36 (PG 33,496-500: os 22 livros do AT, sem Macabeus), 5,? e 18,? (ressurreição; Eleazar?), Anfilóquio, Iambi ad Seleucum (PG 37,1593-1598) e Epifânio, De mensuribus 4 (Macabeus fora do cânon, mas «úteis»), Panarion 8,6 (Macabeus; ressurreição): só dão ausência ou pista de cânon, salvo o que a varredura achou acima. Dídimo e Metódio (PG 18, sem captura): só se achados (a conferir).')]
G.lote('2mc-gregos-outros', 'gregos-outros', 'outros', AUT, VOL, fontes, falhas, PISTAS, descr='Cirilo de Jerusalém, Didimo, Epifânio e Anfilóquio por nome, frase e LXX', obras_txt='Catecheses, Didimo (Zacarias, Eclesiastes, Jó, Salmos, Gênesis), Panarion, De mensuribus, Iambi')
