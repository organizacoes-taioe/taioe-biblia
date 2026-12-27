"""Cântico: Orígenes, Commentarium in Canticum na versão latina de Rufino (GCS 33, OCR do archive.org); Ct 1,1–2,15.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ct-gregos-rufino.py"""
import os, sys, re, unicodedata, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _cantico_comum as C
_s = importlib.util.spec_from_file_location("G", os.path.join(os.path.dirname(os.path.abspath(__file__)), "ct-gregos-comum.py"))
G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)
RUN = "    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/"

p = C.baixar("https://archive.org/download/GCS33/GCS33_djvu.txt", "GCS33_djvu.txt", minimo=100000)
L = C.ler(p).split("\n")
def acha(rx, de=0):
    r = re.compile(rx)
    return next(i for i in range(de, len(L)) if r.search(L[i]))
a = acha(r"^COMMENTARIUM\s+IN\s+CANT", 6000)
b = acha(r"Ego\s+flos\s+campi\s+et", acha(r"LI\S+\s+TERTIUS", a))
z = acha(r"HOMILIAE\s+IN\s+ISAIAM", b)
print(a, b, z, L[b])
def limpa(ls):
    return "\n".join(x.strip() for x in ls if x.strip())
for c, t, cob in ((1, limpa(L[a:b]), "prólogo e livros I–III (até Ct 1,17)"), (2, limpa(L[b:z]), "fim do livro III e IV (Ct 2,1–15)")):
    C.gravar(c, "origenes-rufino-cant", "Orígenes, Comentário ao Cântico dos Cânticos (versão de Rufino)",
             G.campos("Orígenes (c. 185–c. 253), traduzido por Rufino", "Commentarium in Canticum canticorum", cob, "GCS 33 (W. A. Baehrens, 1925), p. 61–241", "https://archive.org/details/GCS33", cob, lingua="la", oriental="sim"), t,
             nota="OCR: o texto vem misturado com o aparato crítico, números de linha e cabeçalhos; transcrever da imagem antes de citar. O comentário para em Ct 2,15. As homilias (Jerônimo) são do grupo latino.")
for c in range(3, 9):
    C.ausente(c, "gregos-origenes", "Orígenes, Comentário (Rufino): o que resta para em Ct 2,15.")
C.gravar_extras("gregos-origenes"); C.finalizar()
G.registrar("ct-gregos-rufino", "Orígenes/Rufino, Commentarium in Canticum", [1, 2], 2, "OCR com aparato misturado")
