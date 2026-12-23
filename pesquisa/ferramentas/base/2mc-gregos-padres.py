"""Outros Padres e escritores gregos (PG) por nome, frase típica e citação da LXX de II Macabeus (REGRAS_2MC em _2macabeus_gregos.py): Justino e Pseudo-Justino (Acta, Cohortatio, Quaestiones), Irineu, Teófilo de Antioquia, Taciano, Atenágoras (ressurreição; criação), Gregório Taumaturgo, Hesíquio de Jerusalém (homilia In sanctos martyres), Severiano, Macário, Evágrio, Júlio Africano, Nemésio, João Malalas, Crônica Pascal, Jorge Sincelo (Ecloga chronographica), Asterio de Amasseia, Pedro de Alexandria.
Nenhum comenta II Macabeus seguidamente: são passagens (e cronologias).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 2mc-gregos-padres.py

Grava 2macabeus/<ccc>/base/diversos-<autor>-passagens.md. Aproximado: ler o contexto no PDF antes de citar.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2macabeus_gregos as G, _2macabeus_comum as C

AUT = {'Justino': 'São Justino e Pseudo-Justino (PG 6; obras atribuídas: conferir)', 'Irineu': 'Santo Irineu de Lião (PG 7, os fragmentos em grego)', 'Teófilo': 'Teófilo de Antioquia (PG 6)', 'Taciano': 'Taciano (PG 6)', 'Atenágoras': 'Atenágoras de Atenas (PG 6)',
       'Taumaturgo': 'São Gregório Taumaturgo (c. 213–270; PG 10; obras atribuídas: conferir)', 'Hesíquio': 'Hesíquio de Jerusalém (†c. 450; PG 93)', 'Severiano': 'Severiano de Gábala (PG 65, fragmentos)', 'Macário': 'Pseudo-Macário, o Egípcio (PG 34)',
       'Evágrio': 'Evágrio Pôntico (PG 40)', 'Africano': 'Júlio Africano (PG 10)', 'Nemésio': 'Nemésio de Emesa (PG 40)', 'Cronistas': 'Cronistas bizantinos (Malalas PG 97; Crônica Pascal PG 92; Sincelo PG 110)', 'Asterio': 'Asterio de Amasseia (PG 40)', 'Pedro': 'Pedro de Alexandria (PG 18)'}
VOL = {'Justino': '6', 'Irineu': '7', 'Teófilo': '6', 'Taciano': '6', 'Atenágoras': '6', 'Taumaturgo': '10', 'Hesíquio': '93', 'Severiano': '65', 'Macário': '34', 'Evágrio': '40', 'Africano': '10', 'Nemésio': '40', 'Cronistas': '92; 97; 110', 'Asterio': '40', 'Pedro': '18'}
falhas, fontes = [], []


def add(pasta, aut, arqs, pref):
    global fontes
    fontes += G.colher(pasta, aut, [(x + '.pdf', x) for x in arqs], falhas, pref)


add('Iustinus_PG 06', 'Justino', ['Acta justini et septem sodalium', 'Cohortatio ad gentiles', 'Dialogus cum Tryphone', 'Expositio rectae fidei', 'Quaestiones Christianorum ad gentiles', 'Quaestiones et responsiones ad orthodoxos', 'Quaestiones gentilium ad Christianos', 'Epistula ad Zenam et Serenum'], 'just')
add('Irenaeus Lugdunensis_PG 07', 'Irineu', ['Adversus haereses libri 1_2', 'Adversus haereses liber 3', 'Adversus haereses liber 4', 'Adversus haereses liber 5', 'Fragmenta deperditorum operum'], 'iren')
add('Theofilus Antiochieus_PG 06', 'Teófilo', ['Ad Autolycum'], 'teofa')
add('Tatian_PG 06', 'Taciano', ['Oratio ad Graecos'], 'tac')
add('Athenagoras_PG 06', 'Atenágoras', ['De resurrectione', 'Legatio'], 'aten')
add('Gregory Thaumaturgus_PG 10', 'Taumaturgo', ['Sermo in omnes sanctos', 'In Origenem oratio panegyrica', 'De fide capitula duodecim', 'Ad Tatianum de anima per capita disputatio', 'Fragmenta in Jeremiam', 'Metaphrasis in Ecclesiasten Salamonis'], 'taum')
add('Hesychius_PG 93', 'Hesíquio', ['In sanctos martyres', 'In sanctum Stephanum', 'In sanctum Procopium', 'In sanctum Antonium', 'Homilia i in sanctum pascha', 'Homilia ii in sanctum pascha', 'Homilia i in sanctum Lazarum', 'Homilia ii in sanctum Lazarum', 'In Lazarum et in ramos palmarum', 'Homilia i de Hypapante', 'Homilia ii de Hypapante'], 'hes')
add('Severianus_PG 65', 'Severiano', ['Fragmenta in epistulam ad Hebraeos', 'in epistulam i ad Corinthios', 'Fragmenta in epistulam ii ad Corinthios', 'In illud Quando ipsi subiciet omnia', 'De caeco et Zacchaeo'], 'sev')
add('Macarius of Egypt_PG 34', 'Macário', ['Homiliae spirituales 50', 'Sermones 1_22 & 24_27'], 'mac')
add('Evagrius Ponticus_PG 40', 'Evágrio', ['Scholia in Ecclesiasten', 'Scholia in Proverbia', 'Expositio in Proverbia Salomonis', 'Tractatus ad Eulogium'], 'evag')
add('Julius Africanus_PG 10', 'Africano', ['Epistula ad Aristidem', 'Epistula ad Origenem'], 'afr')
add('Nemesius Emesenus_PG 40', 'Nemésio', ['De natura hominis'], 'nem')
add('Asterius Amasenus_PG 40', 'Asterio', ['Homilia 9', 'Homiliae'], 'ast')
add('Peter of Alexandria_PG 18', 'Pedro', ['De paschate ad Tricentium'], 'ped')
add('John Malalas_PG 97', 'Cronistas', ['Chronographia eclogae'], 'mal')
add('Chronicon Paschale_PG 92', 'Cronistas', ['Chronicon paschale'], 'cp')
add('Georgius Syncellus Constantinopolitanus_PG 110', 'Cronistas', ['Ecloga chronographic'], 'sinc')
print(len(fontes), 'obras;', falhas)
PISTAS = [(1, 'Justino, Dialogus 120 e Cohortatio 22-23, Irineu (Adv. haer. II 10, 4: «ex nihilo»), Teófilo, Ad Autolycum II 4 (criação do nada) e Atenágoras, De resurrectione (ressurreição dos corpos): só dão paralelos de 2 Mc 7,28 se achados acima; Hipólito (PG 10, In Danielem; extras/) e Metódio (PG 18): sem captura, pista; Clemente de Roma, 1 Clem 45, e Hermas, Mand. I (ex nihilo): paralelos sem 2 Mc explícito (indicação de memória, a conferir).'),
          (7, 'Santo Atanásio e Gregório de Nissa (Encomium in XL martyres) e Basílio, In XL martyres, não são sobre os Macabeus; as homilias dos Macabeus inteiras: Gregório de Nazianzo, Or. 15, Crisóstomo, De Maccabaeis e De Eleazaro (arquivos «inteira»), e Hesíquio, In sanctos martyres, se tratar deles (ver acima). Pseudo-Crisóstomo e Pseudo-Basílio: nenhuma homilia grega dos Macabeus achada fora de Gregório e Crisóstomo (indicação de memória, a conferir).')]
G.lote('2mc-gregos-padres', 'gregos-padres', 'diversos', AUT, VOL, fontes, falhas, PISTAS, descr='Outros gregos (Justino, Irineu, Teófilo, Taciano, Atenágoras, Taumaturgo, Hesíquio, Severiano, Macário, Evágrio, Africano, Nemésio, Asterio, Pedro, cronistas)', obras_txt='obras de Justino, Irineu, Teófilo, Taciano, Atenágoras, Taumaturgo, Hesíquio, Severiano, Macário, Evágrio, Africano, Nemésio, Asterio, Pedro e cronistas (lista no script)')
