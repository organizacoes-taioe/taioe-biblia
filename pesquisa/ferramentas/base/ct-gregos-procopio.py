"""Cântico: Procópio de Gaza (atrib.), Epítome de extratos sobre o Cântico (catena; Gregório de Nissa, Orígenes, Nilo, Cirilo, Fílon de Carpásia, Apolinário).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ct-gregos-procopio.py"""
import os, sys, re, unicodedata, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _cantico_comum as C
_s = importlib.util.spec_from_file_location("G", os.path.join(os.path.dirname(os.path.abspath(__file__)), "ct-gregos-comum.py"))
G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)
RUN = "    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/"

T = unicodedata.normalize("NFC", "\n".join(C.pdf_linhas("procopio-catena-cant.pdf")))
URL = C.khazarzar_url("Procopius of Gaza_PG 87a-87c", "Catena in Canticum canticorum.pdf")
m = [x.start() for x in re.finditer(r"ΚΕΦΑΛ(?:ΑΙΟΝ ΠΡΩΤΟΝ|\.) ?\S{0,4}[ʹ.]", T)]
assert len(m) == 8, (len(m), [T[i:i+20] for i in m])
por = {c: T[a:b].strip() for c, a, b in zip(range(1, 9), m, m[1:] + [len(T)])}
por[1] = T[:m[0]].strip() + "\n\n" + por[1]
G.conferir(por)
for c, t in por.items():
    nomes = {}
    for x in re.findall(r"\{([^}]*)\}", t):
        nomes[x.strip(". ")] = nomes.get(x.strip(". "), 0) + 1
    C.gravar(c, "procopio-catena-cant", "Procópio de Gaza, Epítome de extratos sobre o Cântico (catena)",
             G.campos("Procópio de Gaza (c. 465–528), compilador", "Catena in Canticum canticorum", f"Ct {c}", "PG 87/2, 1545–1754 (os números soltos são colunas)", URL,
                      "extratos: " + ", ".join(f"{k} {v}" for k, v in sorted(nomes.items(), key=lambda x: -x[1]))), t,
             nota="Cada extrato traz o autor entre chaves ({Γρηγορίου.} = Nisseno; {Ὠριγένους.}; {Νείλου.}; {Κυρίλλου.}; {Φίλωνος.} = Fílon de Carpásia; {Ἀπολιναρίου.} = Apolinário, condenado: só pista). É por aqui que entram Nilo de Ancira e Fílon de Carpásia.")
C.finalizar(); G.registrar("ct-gregos-procopio", "Procópio de Gaza, catena sobre o Cântico (com Nilo, Fílon, Orígenes, Cirilo)", por, 8)
