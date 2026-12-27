"""Cântico: São Metódio de Olimpo, Banquete, discurso VII (Prócila), que comenta Ct 4,9-15 e 6,8-9 (GCS 27, Bonwetsch 1917; OCR do archive.org).

    python3 -I -X utf8 pesquisa/ferramentas/base/ct-gregos-metodio.py"""
import os, sys, re, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _cantico_comum as C
_s = importlib.util.spec_from_file_location("G", os.path.join(os.path.dirname(os.path.abspath(__file__)), "ct-gregos-comum.py"))
G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)

L = C.ler(C.caminho("methodiusherausg00meth.txt")).split("\n")
a = next(i for i in range(6500, len(L)) if L[i].startswith("Πρόκιλλα.")) - 2
b = next(i for i in range(a, len(L)) if re.search("y?os η΄|γος η΄", L[i]))
T = "\n".join(x.rstrip() for x in L[a:b] if x.strip())
print(a, b, len(T))
for c in (4, 6):
    C.gravar(c, "metodio-banquete-cant", "São Metódio de Olimpo, Banquete, discurso VII",
             G.campos("São Metódio de Olimpo (†c. 311)", "Symposium, oratio VII (Prócila)", "Ct 4,9–15 e 6,8–9", "GCS 27 (G. N. Bonwetsch, 1917)", "https://archive.org/details/methodiusherausg00meth", "o discurso inteiro (repetido nos caps. 4 e 6)"), T,
             nota="OCR com aparato crítico e números de linha misturados: conferir na imagem antes de citar.")
C.finalizar(); G.registrar("ct-gregos-metodio", "Metódio, Banquete VII", [4, 6], 2, "OCR com aparato")
