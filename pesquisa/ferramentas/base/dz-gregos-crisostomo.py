"""São João Crisóstomo sobre Jonas e Nínive: as homilias Ad populum Antiochenum (das estátuas) 5 e 20 e duas homilias do
De paenitentia que se detêm nos ninivitas; textos do khazarzar no cache, em Jn 3.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/dz-gregos-crisostomo.py"""
import importlib, os, re, sys, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
G = importlib.import_module('dz-gregos-comum')
C = G.C


def pedaco(rel, a, b):
    L = unicodedata.normalize('NFC', C.ler(os.path.join(C.RAIZ, 'cache', rel))).replace('\f', '').split('\n')[a:b]
    return '\n'.join(l for l in L if l.strip() and not l.strip().startswith(C.RODAPE_KH) and not re.fullmatch(r'\s*\d{1,4}\s*', l))


AP, DP = 'tobias/crisx-Ad-populum-Antiochenum.pdf.txt', 'esdras/crisx-De-paenitentia.pdf.txt'
for arq, tit, obra, rel, a, b, ed, pdf in (
        ('crisostomo-ad-populum-5', 'São João Crisóstomo, Ad populum Antiochenum, homilia 5 (Jó e os ninivitas)', 'Ad populum Antiochenum, hom. 5', AP, 2432, 3032, 'PG 49, 67–80 (conferir)', 'Ad populum Antiochenum.pdf'),
        ('crisostomo-ad-populum-20', 'São João Crisóstomo, Ad populum Antiochenum, homilia 20 (lembra Nínive)', 'Ad populum Antiochenum, hom. 20', AP, 8381, 8988, 'PG 49, 197–212 (conferir)', 'Ad populum Antiochenum.pdf'),
        ('crisostomo-de-paenitentia-ninive-a', 'São João Crisóstomo, De paenitentia: homilia sobre os ninivitas (1ª do arquivo)', 'De paenitentia (homilia a identificar)', DP, 0, 590, 'PG 49 (colunas a conferir)', 'De paenitentia.pdf'),
        ('crisostomo-de-paenitentia-ninive-b', 'São João Crisóstomo, De paenitentia: homilia que comenta Jonas', 'De paenitentia (homilia a identificar)', DP, 795, 1416, 'PG 49 (colunas a conferir)', 'De paenitentia.pdf')):
    G.gravar('jonas', 3, arq, tit, G.campos('São João Crisóstomo (c. 349–407)', obra, 'Jn 3', ed, G.fonte('John Chrysostom_PG 47-64', pdf), 'a homilia inteira'),
             pedaco(rel, a, b), 'Separada pelo «Ἀμήν» final da anterior; o número da homilia e as colunas não foram conferidos.')
G.finalizar()
G.registrar('dz-gregos-crisostomo.py', 'Crisóstomo sobre Jonas e Nínive', [('jonas', 3)], 4)
print('ok')
