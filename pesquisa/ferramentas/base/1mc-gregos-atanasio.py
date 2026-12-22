"""Santo Atanásio (PG 25-28), com o Pseudo-Atanásio (Synopsis scripturae sacrae) por nome, frase típica e citação da LXX de I Macabeus (REGRAS_1MC em _1macabeus_gregos.py). Nenhum Padre grego comentou I Macabeus seguidamente: são passagens.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 1mc-gregos-atanasio.py

Grava 1macabeus/<ccc>/base/atanasio-<autor>-passagens.md. Aproximado: ler o contexto no PDF antes de citar.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1macabeus_gregos as G, _1macabeus_comum as C

AUT = {'Atanásio': 'Santo Atanásio de Alexandria (c. 296–373)', 'PsAtanásio': 'Pseudo-Atanásio (obras atribuídas a Santo Atanásio, de autoria incerta)'}
VOL = {'Atanásio': '25–28', 'PsAtanásio': '28'}
PASTA = 'Athanasius the Great of Alexandria_ PG 25-28'
A = ['Apologia contra Arianos', 'Epistula festalis xxxix', 'Apologia ad Constantium imperatorem', 'Apologia de fuga sua', 'Orationes contra Arianos', 'Historia Arianorum', 'De decretis Nicaenae synodi', 'De synodis Arimini in Italia et Seleuciae in Isauria',
     'Epistulae quattuor ad Serapionem', 'De incarnatione verbi', 'Contra gentes', 'Epistula ad Marcellinum de interpretatione Psalmorum', 'Expositiones in Psalmos', 'De virginitate', 'Epistula encyclica', 'Epistula ad episcopos Aegypti et Libyae',
     'Epistula ad Dracontium', 'Epistula ad Amun', 'Epistula ad Adelphium', 'Epistula ad Epictetum', 'Vita Antonii', 'Epistula ad monachos 1', 'Testimonia e scriptura', 'Dialogus Athanasii et Zacchaei', 'Disputatio contra Arium']
P = ['Quaestiones in scripturam sacram', 'Quaestiones aliae', 'Doctrina ad Antiochum ducem', 'Synopsis scripturae sacrae', 'Sermo de patientia', 'Sermo major de fide', 'Sermo pro iis qui saeculo renuntiarunt', 'Doctrina ad monachos', 'Syntagma ad monachos',
     'Syntagma ad quendam politicum', 'Homilia de semente', 'Liber de definitionibus', 'Quaestiones in evangelia', 'Sermo exhortatorius', 'Sermo ad Antiochum ducem']
falhas = []
fontes = [(t, 'Atanásio', n, u) for t, _a, n, u in G.colher(PASTA, 'Atanásio', [(x + '.pdf', x) for x in A], falhas, 'ath')]
fontes += [(t, 'PsAtanásio', n, u) for t, _a, n, u in G.colher(PASTA, 'PsAtanásio', [(x + '.pdf', x) for x in P], falhas, 'ath')]
print(len(fontes), 'obras;', falhas)
PISTAS = [(1, 'Atanásio, Epistula festalis 39 (367; PG 26,1176-1177): o cânon dos 22 livros do AT sem Macabeus; os Macabeus não aparecem nos «lidos» (Sabedoria, Eclesiástico, Ester, Judite, Tobias, Didaqué, Pastor); Synopsis scripturae sacrae (Pseudo-Atanásio) resume os livros dos Macabeus: ver os trechos acima, se achados (indicação de memória, a conferir).')]
G.lote('1mc-gregos-atanasio', 'gregos-atanasio', 'atanasio', AUT, VOL, fontes, falhas, PISTAS, descr='Atanásio e Pseudo-Atanásio por nome, frase e LXX (Ep. fest. 39, Apol. c. Ar., Or. c. Ar., Hist. Ar. etc.)', obras_txt='obras de Atanásio da PG 25–28 (dogmáticas, ascéticas e a Synopsis)')
