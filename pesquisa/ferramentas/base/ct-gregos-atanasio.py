"""Cântico: textos sob o nome de Santo Atanásio (homilia, escólios, secção da Synopsis Scripturae).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ct-gregos-atanasio.py"""
import os, sys, re, unicodedata, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _cantico_comum as C
_s = importlib.util.spec_from_file_location("G", os.path.join(os.path.dirname(os.path.abspath(__file__)), "ct-gregos-comum.py"))
G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)
RUN = "    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/"

def le(n):
    return unicodedata.normalize("NFC", "\n".join(C.pdf_linhas(n)))
PASTA = "Athanasius the Great of Alexandria_ PG 25-28"
AUT = "Atribuído a Santo Atanásio de Alexandria (autoria não garantida)"
n = 0
H1 = le("ath-hom-cant.pdf")
for c in (4, 5):
    C.gravar(c, "atanasio-hom-cant", "Pseudo-Atanásio (?), Homilia sobre o Cântico",
             G.campos(AUT, "Homilia in Canticum canticorum", "sobretudo Ct 4–5", "PG 27, 1349–1362", C.khazarzar_url(PASTA, "Homilia in Canticum canticorum.pdf"), "homilia inteira (repetida nos caps. 4 e 5)"), H1,
             nota="Homilia sem divisão por capítulo; vai inteira. Autoria a conferir."); n += 1
S = le("ath-scholia-cant.pdf")
a, b = S.find("Ἐκάλεσα αὐτὸν"), S.find("Καταβήτω ἀδελφιδός")
assert 0 < a < b
for c, t, cob in ((1, S[:a], "Ct 1,7–8"), (3, S[a:b], "Ct 3,1–11"), (4, S[b:], "Ct 4,16")):
    C.gravar(c, "atanasio-escolios-cant", "Pseudo-Atanásio (?), Escólios sobre o Cântico",
             G.campos(AUT, "Scholia in Cantica canticorum", cob, "PG 27, 1347–1350", C.khazarzar_url(PASTA, "Scholia in cantica canticorum.pdf"), cob), t.strip(),
             nota="Escólios curtos de cadeia. Corte feito pelos lemas, à mão."); n += 1
Y = le("ath-synopsis.pdf")
i = re.search(r"Βιβλίον ι(?:ς|ϛ) ?ʹ, Ἆσμα", Y).start()
j = Y.find("Βιβλίον", i + 20)
assert j - i < 13000, j - i
C.gravar(1, "atanasio-synopsis-cant", "Pseudo-Atanásio, Sinopse da Sagrada Escritura: o Cântico",
         G.campos("Pseudo-Atanásio", "Synopsis scripturae sacrae, livro 16", "introdução ao Cântico inteiro", "PG 28, 349–356", C.khazarzar_url(PASTA, "Synopsis scripturae sacrae.pdf"), "argumento do livro"), Y[i:j].strip()); n += 1
C.finalizar(); G.registrar("ct-gregos-atanasio", "Pseudo-Atanásio: homilia, escólios, Synopsis", [1, 3, 4, 5], n, "autoria duvidosa")
