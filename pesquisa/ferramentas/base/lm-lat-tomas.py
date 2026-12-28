"""Santo Tomás, In Threnos (Corpus Thomisticum, cth.html).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/lm-lat-tomas.py"""
import html, importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module("lm-lat-comum")
C, _ = T.livro("lm")
t = C.ler(T.achar(C, "tomas_cth.html"), enc="iso-8859-1")
k = t.rfind("<DIV CLASS=\"centro\">")
t = t[:k] if k > 0 else t
partes = re.split(r"<DIV CLASS=\"C\">\s*Caput\s+(\d+)\s*</DIV>", t)
i = partes[0].find("<P TITLE=")
por = {}
blocos = [(1, partes[0][i:] if i >= 0 else "")] + [(int(partes[k]), partes[k + 1]) for k in range(1, len(partes), 2)]
for cap, corpo in blocos:
    corpo = re.sub(r"<SCRIPT.*?</SCRIPT>", "", corpo, flags=re.S | re.I)
    corpo = re.sub(r"<A NAME=\"(\d+)\"><SPAN CLASS=\"ref\">\[\d+\][^<]*</SPAN></A>", r"[\1] ", corpo)
    corpo = re.sub(r"<DIV CLASS=\"[DG]\">(.*?)</DIV>", r"\n\n\1\n\n", corpo, flags=re.S)
    corpo = re.sub(r"<P[^>]*>", "\n\n", corpo)
    corpo = re.sub(r"</?I>", "_", corpo)
    corpo = html.unescape(re.sub(r"<[^>]+>", "", corpo)).replace("\r", "")
    corpo = re.sub(r"[ \t]*\n[ \t]*", "\n", corpo).strip()
    if corpo:
        por[cap] = (por[cap] + "\n\n" if cap in por else "") + corpo
T.gravar("lm", "tomas-in-threnos", "Santo Tomás de Aquino (1225–1274)", "In Threnos Jeremiae expositio", por, "Corpus Thomisticum", "https://www.corpusthomisticum.org/cth.html", "Cortado pelos títulos «Caput N». [nnnnn] = parágrafo; _x_ = citação.")
