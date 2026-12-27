"""Cântico: Santo Hipólito, fragmentos do Comentário (GCS 1, Bonwetsch 1897; versão alemã do eslavo, siríaco e armênio; OCR do archive.org).

    python3 -I -X utf8 pesquisa/ferramentas/base/ct-gregos-hipolito.py"""
import os, sys, re, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _cantico_comum as C
_s = importlib.util.spec_from_file_location("G", os.path.join(os.path.dirname(os.path.abspath(__file__)), "ct-gregos-comum.py"))
G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)

L = C.ler(C.caminho("hippolytuswerke01hipp.txt")).split("\n")
def acha(x, de=22600):
    return next(i for i in range(de, len(L)) if x in L[i])
a = acha("SLAVISCHE (ARMENISCHE") if any("SLAVISCHE (ARMENISCHE" in l for l in L[22600:22800]) else 22690
c2a, c3a, c4a = acha("X. Kap. 2,1."), acha("XV. Kap. 3, 1"), acha("XVII. Kap. 4, 16")
b1, b2, b3, b4, b5 = acha("(Zu Kap. 1,5"), acha("(Zu Kap. 2.)"), acha("(Zu Kap. 3.)"), acha("(Zu Kap. 4.)"), acha("(Zu Kap. 5,1.)")
fim = acha("HIPPOLYT’S KLEINERE", b5)
assert a < c2a < c3a < c4a < b1 < b2 < b3 < b4 < b5 < fim
def t(i, j):
    return "\n".join(x.rstrip() for x in L[i:j] if x.strip())
PARTES = {1: [(a, c2a), (b1, b2)], 2: [(c2a, c3a), (b2, b3)], 3: [(c3a, c4a), (b3, b4)], 4: [(c4a, b1), (b4, b5)], 5: [(b5, fim)]}
for c, ps in PARTES.items():
    C.gravar(c, "hipolito-fragmentos-cant", "Santo Hipólito, Fragmentos do Comentário ao Cântico",
             G.campos("Santo Hipólito de Roma (†235)", "In Canticum canticorum (fragmentos)", f"Ct {c}", "GCS 1/1 (N. Bonwetsch, 1897), p. 343–374",
                      "https://archive.org/details/hippolytuswerke01hipp", "fragmentos eslavos, siríacos e gregos; fragmento armênio longo (Ct 1,5–5,1)", lingua="de (tradução do eslavo, armênio e siríaco)"),
             "\n\n".join(t(i, j) for i, j in ps),
             nota="Texto alemão (tradução de tradução), com aparato misturado pelo OCR. Parte dos fragmentos é de autenticidade duvidosa (compilações). O fragmento armênio longo pode não ser de Hipólito.")
C.finalizar(); G.registrar("ct-gregos-hipolito", "Hipólito, fragmentos do In Canticum (GCS 1, alemão)", PARTES, 5, "tradução alemã; aparato misturado")
