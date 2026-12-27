"""Cântico: Fílon de Carpásia, Enarratio in Canticum (PG 40, 27–154; OCR do archive.org). Só as linhas gregas, cortadas pelos lemas da LXX.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ct-gregos-filon.py"""
import os, sys, re, unicodedata, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _cantico_comum as C
_s = importlib.util.spec_from_file_location("G", os.path.join(os.path.dirname(os.path.abspath(__file__)), "ct-gregos-comum.py"))
G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)
URL = "https://archive.org/details/patrologiae_cursus_completus_gr_vol_040"
p = C.baixar("https://archive.org/download/patrologiae_cursus_completus_gr_vol_040/patrologiae_cursus_completus_gr_vol_040_djvu.txt", "pg40_djvu.txt", minimo=1000000)
L = unicodedata.normalize("NFC", C.ler(p).replace("\u0342\u0342", "\u0342")).split("\n")
a = next(i for i, l in enumerate(L) if i > 1500 and "ΚΑΡΠΑΣΙΟΥ" in C.sem_acento(l))
b = next(i for i, l in enumerate(L) if i > a + 5000 and "ΑΣΤΕΡΙΟΥ" in C.sem_acento(l))
grega = G.filtro_ocr()
T = "\n".join(l.strip() for l in L[a:b] if grega(l))
print(a, b, len(T))
cad = G.ancoras(T)
por = G.cortar_por_ancoras(T, cad)
G.conferir(por, 100)
for c, t in por.items():
    C.gravar(c, "filon-carpasia-cant", "Fílon de Carpásia, Comentário ao Cântico",
             G.campos("Fílon de Carpásia (séc. IV–V)", "Enarratio in Canticum canticorum", f"Ct {c}", "PG 40, 27–154 (Giacomelli)", URL, "o capítulo"), t,
             nota="OCR do grego da PG, só as linhas reconhecidas como gregas (há linhas perdidas, erros de letras e restos de notas): conferir na imagem antes de citar. Corte pelos lemas, aproximado. A catena de Procópio traz extratos com texto limpo.")
C.finalizar(); G.registrar("ct-gregos-filon", "Fílon de Carpásia, Enarratio in Canticum (PG 40)", por, len(por), "OCR; linhas perdidas")
