"""Cântico: Teodoreto de Ciro, Explanatio (8 capítulos, pelos títulos ΚΕΦΑΛΑΙΟΝ).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ct-gregos-teodoreto.py"""
import os, sys, re, unicodedata, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _cantico_comum as C
_s = importlib.util.spec_from_file_location("G", os.path.join(os.path.dirname(os.path.abspath(__file__)), "ct-gregos-comum.py"))
G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)
RUN = "    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/"

T = unicodedata.normalize("NFC", "\n".join(G.limpo(C.ler(os.path.join(C.RAIZ, "cache/tobias/teodoreto-Explanatio-in-Canticum-canticorum.pdf.txt")))))
URL = C.khazarzar_url("Theodoretus of Cyrrhus_PG 80-84", "Explanatio in Canticum canticorum.pdf")
m = [x.start() for x in re.finditer(r"ΚΕΦΑΛ(?:ΑΙΟΝ)?\.? ?\S{1,4}ʹ\.", T)]
assert len(m) == 8, (len(m), [T[i:i+20] for i in m])
por = {c: T[a:b].strip() for c, a, b in zip(range(1, 9), m, m[1:] + [len(T)])}
por[1] = T[:m[0]].strip() + "\n\n" + por[1]
G.conferir(por)
for c, t in por.items():
    C.gravar(c, "teodoreto-cant", "Teodoreto de Ciro, Comentário ao Cântico dos Cânticos",
             G.campos("Teodoreto de Ciro (c. 393–c. 458)", "Explanatio in Canticum canticorum", f"Ct {c}" + (" (com o prefácio)" if c == 1 else ""),
                      "PG 81, 27–214 (os números «81.NN» são colunas)", URL, "o capítulo pela divisão do próprio comentário"), t,
             nota="Corte pelos «ΚΕΦΑΛΑΙΟΝ» da edição; a divisão pode não coincidir em um ou dois versículos com a nossa nas pontas.")
C.finalizar(); G.registrar("ct-gregos-teodoreto", "Teodoreto, Explanatio in Canticum", por, 8, "pontas dos capítulos não conferidas versículo a versículo")
