"""Eclesiastes, grupo gregos: pseudo-Crisóstomo, Comentário ao Eclesiastes (khazarzar, texto já no cache de tobias), pelos números de capítulo do próprio texto.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ec-gregos-crisostomo.py

Grava eclesiastes/<ccc>/base/pseudo-crisostomo-comm-eccl.md."""
import os, sys, re, unicodedata, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _eclesiastes_comum as C
_s = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ec-gregos-comum.py'))
G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)
txt = unicodedata.normalize('NFC', '\n'.join(G.limpo(C.ler(os.path.join(C.RAIZ, 'cache', 'tobias', 'crisx-In-Ecclesiasten.pdf.txt')))))
URL = C.khazarzar_url('John Chrysostom_PG 47-64', 'In Ecclesiasten.pdf')
lxx = C.lxx()
ini = {1: 0}
for c in range(2, 13):
    ant = ini[max(ini)]
    for x in re.finditer(rf'(?<![\d.]){c}\s+(?=(\S+\s+\S+\s+\S+\s+\S+))', txt):
        if x.start() <= ant:
            continue
        w = [p.replace('χ', 'κ') for p in G._n(x.group(1))]
        alvo = {p.replace('χ', 'κ') for p in lxx[(c, 1)]}
        if len(set(w) & alvo) >= 2:
            ini[c] = x.start(); break
# caps. 2 e 8 caem em lacunas do texto («*** 2 ***», «*** 8 ***»); o 6 começa em 6,3
ini[2] = txt.index('*** 2 ***')
ini[6] = txt.index(unicodedata.normalize('NFC', '6 Ἐὰν γεννήσῃ'))  # o texto passa de 5,15 a 6,3
assert ini[5] < ini[6] < ini[7]
ini[8] = txt.index('*** 8 ***')
assert txt.index('*** 8 ***') > ini[7]
ini[10] = txt.index(unicodedata.normalize('NFC', '10 Ἐὰν τὸ πνεῦμα'))
print('capítulos marcados:', sorted(ini))
assert len(ini) == 12, sorted(ini)
por = {c: txt[ini[c]:ini.get(c + 1, len(txt))].strip() for c in range(1, 13)}
G.conferir(por)
for c, t in por.items():
    C.gravar(c, 'pseudo-crisostomo-comm-eccl', 'Pseudo-Crisóstomo, Comentário ao Eclesiastes',
             G.campos('Anônimo, atribuído a São João Crisóstomo (inautêntico ou duvidoso; conferir)', 'Ἑρμηνεία εἰς τὸν Ἐκκλησιαστήν (Commentarius in Ecclesiasten)', f'Ecl {c}', 'ed. S. Leanza (CCSG 4; a conferir)', URL, 'o capítulo (comentário breve)'), t,
             nota='Edição moderna: citação curta. A atribuição a Crisóstomo não é aceita pela crítica: não apresentar como dele. O texto tem lacunas («***»): falta quase todo o cap. 2, o começo do 8, Ecl 10,1–3 e o trecho de 5,16 a 6,2.')
C.finalizar()
G.registrar('ec-gregos-crisostomo', 'Pseudo-Crisóstomo, Commentarius in Ecclesiasten', por, 12, 'atribuição a Crisóstomo não autêntica; conferir')
