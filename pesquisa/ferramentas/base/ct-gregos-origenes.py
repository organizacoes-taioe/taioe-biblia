"""Cântico: Orígenes em grego (escólios PG 17; fragmentos dos Livros X; trecho da Filocalia do pequeno tomo).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ct-gregos-origenes.py"""
import os, sys, re, unicodedata, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _cantico_comum as C
_s = importlib.util.spec_from_file_location("G", os.path.join(os.path.dirname(os.path.abspath(__file__)), "ct-gregos-comum.py"))
G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)
RUN = "    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/"

def le(n):
    return unicodedata.normalize("NFC", "\n".join(C.pdf_linhas(n)))
PASTA = "Origenes_PG 11-17"
n, caps = 0, set()
S = le("origenes-cant-scholia.pdf")
m = [x.start() for x in re.finditer(r"ΚΕΦΑΛΑΙΟΝ \S{0,4}[ʹ.]", S)]
assert len(m) == 8, len(m)
por = {c: S[a:b].strip() for c, a, b in zip(range(1, 9), m, m[1:] + [len(S)])}
G.conferir(por, 100)
for c, t in por.items():
    C.gravar(c, "origenes-escolios-cant", "Orígenes (atrib.), Escólios sobre o Cântico",
             G.campos("Orígenes (c. 185–c. 253); escólios de cadeia, muitos de outros autores", "Scholia in Canticum canticorum", f"Ct {c}", "PG 17, 253–288",
                      C.khazarzar_url(PASTA, "Scholia in Canticum canticorum.pdf"), "o capítulo"), t,
             nota="Compilação de cadeia (cf. Procópio): não citar como de Orígenes sem conferir com o Comentário (Rufino)."); n += 1
L = le("origenes-cant-libri.pdf")
cad = G.ancoras(L)
i = L.find("Ἐγὼ ἄνθος")
por = G.cortar_por_ancoras(L, [x for x in cad if x[1] <= 2], forcar={2: L.rfind(". ", 0, i) + 1} if i > 0 else None)
G.conferir(por, 150)
for c, t in por.items():
    C.gravar(c, "origenes-fragmentos-livros-cant", "Orígenes, Fragmentos gregos do Comentário (Livros X) sobre o Cântico",
             G.campos("Orígenes (c. 185–c. 253)", "Libri X in Canticum canticorum (fragmentos gregos)", f"Ct {c}", "GCS 33 (Baehrens, 1925) / PG 13", C.khazarzar_url(PASTA, "Libri x in Canticum canticorum.pdf"), "fragmentos; os números soltos são páginas da GCS"), t,
             nota="Fragmentos de cadeia do comentário grego perdido. Corte pelos lemas, aproximado."); n += 1
F = le("origenes-cant-hom.pdf")
C.gravar(1, "origenes-tomo-juventude-cant", "Orígenes, do pequeno tomo sobre o Cântico (Filocalia 7)",
         G.campos("Orígenes (c. 185–c. 253)", "In Canticum canticorum (tomo da juventude, fragmento)", "geral: as personagens que falam", "Filocalia 7,1; PG 13", C.khazarzar_url(PASTA, "In Canticum canticorum.pdf"), "um fragmento de método"), F); n += 1
C.finalizar(); G.registrar("ct-gregos-origenes", "Orígenes grego: escólios, fragmentos, tomo", range(1, 9), n, "escólios de autoria mista")
