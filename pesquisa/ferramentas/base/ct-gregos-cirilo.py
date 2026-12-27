"""Cântico: São Cirilo de Alexandria, fragmentos (PG 69), cortados pelos lemas da LXX.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ct-gregos-cirilo.py"""
import os, sys, re, unicodedata, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _cantico_comum as C
_s = importlib.util.spec_from_file_location("G", os.path.join(os.path.dirname(os.path.abspath(__file__)), "ct-gregos-comum.py"))
G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)
RUN = "    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/"

T = unicodedata.normalize("NFC", "\n".join(G.limpo(C.ler(os.path.join(C.RAIZ, "cache/tobias/cir-Fragmenta-in-Canticum-canticorum.pdf.txt")))))
URL = C.khazarzar_url("Cyril of Alexandria_PG 68-77", "Fragmenta in Canticum canticorum.pdf")
P = " ".join(T.split())
MARCAS = ["Ἐγὼ ἄνθος τοῦ πεδίου", "Ἐπὶ κοίτην μου", "Δεῦρο ἀπὸ Λιβάνου", "Ἐν τῷ σταυρῷ, φησὶ", "Ἐγὼ αὐτῷ τὴν πίστιν", "Ἔργον τεχνίτου", "Ἤγουν εὔχεται τὴν ἐπιδημίαν"]
ini = [0] + [P.index(x) for x in MARCAS]
assert ini == sorted(ini), ini
por = {c: P[a:b].strip() for c, a, b in zip(range(1, 9), ini, ini[1:] + [len(P)])}
G.conferir(por, 120)
for c, t in por.items():
    C.gravar(c, "cirilo-fragmentos", "São Cirilo de Alexandria, Fragmentos sobre o Cântico",
             G.campos("São Cirilo de Alexandria (c. 376–444)", "Fragmenta in Canticum canticorum", f"Ct {c}", "PG 69, 1277–1294", URL, "fragmentos de catena sobre lemas soltos"), t,
             nota="Fragmentos de cadeia: autoria de cada um não garantida. Corte à mão pelos lemas; as fronteiras dos caps. 5–8 são aproximadas.")
C.finalizar(); G.registrar("ct-gregos-cirilo", "Cirilo de Alexandria, fragmentos", por, len(por), "corte à mão; fronteiras 5–8 aproximadas")
