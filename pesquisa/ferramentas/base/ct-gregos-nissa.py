"""Cântico: São Gregório de Nissa, 15 homilias (Ct 1,1–6,9). Cada homilia vai inteira ao(s) capítulo(s) que comenta.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ct-gregos-nissa.py"""
import os, sys, re, unicodedata, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _cantico_comum as C
_s = importlib.util.spec_from_file_location("G", os.path.join(os.path.dirname(os.path.abspath(__file__)), "ct-gregos-comum.py"))
G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)
RUN = "    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/"

T = unicodedata.normalize("NFC", "\n".join(G.limpo(C.ler(os.path.join(C.RAIZ, "cache/tobias/nissa-In-Canticum-canticorum.pdf.txt")))))
URL = C.khazarzar_url("Gregory of Nyssa_PG 44-46", "In Canticum canticorum.pdf")
m = [x.start() for x in re.finditer(r"(?m)^(?:\d+\.\d+ )?Λόγος (?:ς ?|[α-ωϛ]{1,3} ?)ʹ", T)]
assert len(m) == 15, len(m)
partes = [T[:m[0]]] + [T[a:b] for a, b in zip(m, m[1:] + [len(T)])]
MAPA = {1: ([1], "1,1–4"), 2: ([1], "1,5–8"), 3: ([1], "1,9–14"), 4: ([1, 2], "1,15–2,7"), 5: ([2], "2,8–17"), 6: ([3], "3,1–8"), 7: ([3, 4], "3,9–4,7"),
        8: ([4], "4,8"), 9: ([4], "4,9–15"), 10: ([4, 5], "4,16–5,2"), 11: ([5], "5,2"), 12: ([5], "5,3–7"), 13: ([5], "5,8–10"), 14: ([5], "5,10–16"), 15: ([6], "6,1–9")}
for h in range(1, 16):
    print(h, MAPA[h][0], sorted(C.pontuar(partes[h]).items(), key=lambda x: -x[1])[:3], " ".join(partes[h][:90].split()))
n = 0
for c in range(1, 7):
    hs = [h for h in MAPA if c in MAPA[h][0]]
    corpo = "\n\n".join(f"## Homilia {h} (Ct {MAPA[h][1]})\n\n{partes[h].strip()}" for h in hs)
    if c == 1:
        corpo = "## Prólogo (a Olimpíade)\n\n" + partes[0].strip() + "\n\n" + corpo
    C.gravar(c, "nissa-hom-cant", "São Gregório de Nissa, Homilias sobre o Cântico dos Cânticos",
             G.campos("São Gregório de Nissa (c. 335–c. 395)", "In Canticum canticorum (15 homilias)", f"Ct {c}: homilias {hs[0]}–{hs[-1]}",
                      "PG 44, 755–1120; texto da ed. H. Langerbeck, GNO VI (os números «6.NNN» são as páginas da GNO)", URL,
                      "; ".join(f"hom. {h} = Ct {MAPA[h][1]}" for h in hs)), corpo,
             nota="Edição moderna (GNO): citação curta. Homilia inteira; a que passa de um capítulo está repetida nos dois. Os versículos de cada homilia são aproximados (conferir no lema).")
    n += 1
for c in (7, 8):
    C.ausente(c, "gregos-nissa", "São Gregório de Nissa: as 15 homilias param em Ct 6,9.")
C.gravar_extras("gregos-nissa"); C.finalizar()
G.registrar("ct-gregos-nissa", "Gregório de Nissa, 15 homilias sobre o Cântico", range(1, 7), n, "versículos por homilia aproximados")
