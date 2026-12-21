"""Cirilo de Jerusalém, Dídimo, Epifânio, Anfilóquio (e Metódio, se disponível) por nome, frase típica e citação da LXX de Ester (REGRAS_EST em _ester_gregos.py). Nenhum Padre grego comentou Ester seguidamente: são passagens.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 est-gregos-outros.py

Grava ester/<ccc>/base/outros-<autor>-passagens.md. Aproximado: ler o contexto no PDF antes de citar.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _ester_gregos as G, _ester_comum as C

AUT = {'Cirilo de Jerusalém': 'São Cirilo de Jerusalém (c. 313–386)', 'Didimo': 'Dídimo, o Cego (c. 313–398)', 'Epifânio': 'Santo Epifânio de Salamina (c. 315–403)', 'Anfilóquio': 'Santo Anfilóquio de Icônio (c. 340–395)'}
VOL = {'Cirilo de Jerusalém': '33', 'Didimo': '39', 'Epifânio': '41–43', 'Anfilóquio': '39'}
falhas, fontes = [], []
fontes += G.colher('Cyrillus Hierosolymitanus_PG 33', 'Cirilo de Jerusalém', [(x + '.pdf', x) for x in ['Catecheses ad illuminandos', 'Procatechesis', 'Mystagogiae']], falhas, 'cirj')
fontes += G.colher('Didymus the Blind_PG 39', 'Didimo', [(x + '.pdf', x) for x in ['Commentarii in Zacchariam', 'Commentarii in Ecclesiasten', 'Commentarii in Job', 'Commentarii in Psalmos', 'In Genesim', 'De trinitate', 'Fragmenta in Psalmos', 'Fragmenta in Proverbia']], falhas, 'didimo')
fontes += G.colher('Epiphanius_PG 41-43', 'Epifânio', [(x + '.pdf', x) for x in ['Panarion', 'De mensuribus et ponderibus', 'De prophetarum vita et obitu', 'Ancoratus', 'Testimonia ex divinis et sacris scripturis']], falhas, 'epif')
fontes += G.colher('Amphilochius Iconiensis_PG 39', 'Anfilóquio', [(x + '.pdf', x) for x in ['Iambi ad Seleucum', 'Contra haereticos', 'In mulierem peccatricem', 'In Lazarum', 'In illud Pater']], falhas, 'anf')
print(len(fontes), 'obras;', falhas)
PISTAS = [(1, 'Cirilo de Jerusalém, Catecheses 4,33-36 (PG 33,496-500: os 22 livros do AT, com Ester); Anfilóquio, Iambi ad Seleucum (PG 37,1593-1598: Ester e a dúvida de alguns sobre o livro) e Epifânio, De mensuribus 4 e Panarion 8: cânon (indicação de memória, a conferir).'),
          (4, 'Dídimo, Comentário a Zacarias e Epifânio, Panarion: só se achados (indicação de memória, a conferir).')]
G.lote('est-gregos-outros', 'gregos-outros', 'outros', AUT, VOL, fontes, falhas, PISTAS, descr='Cirilo de Jerusalém, Didimo, Epifânio e Anfilóquio por nome, frase e LXX', obras_txt='Catecheses, Didimo (Zacarias, Eclesiastes, Jó, Salmos, Gênesis), Panarion, De mensuribus, Iambi')
