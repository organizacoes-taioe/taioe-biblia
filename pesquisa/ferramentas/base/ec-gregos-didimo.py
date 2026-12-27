"""Eclesiastes, grupo gregos: Dídimo, o Cego, Commentarii in Ecclesiasten (papiro de Tura; khazarzar, texto já no cache de tobias).
O PDF traz as págs. 145–239 (Ecl 5,8–8,8) e 316–362 (11,1–12,6) do códice. Corte pelos lemas (ec-gregos-comum.ancoras).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ec-gregos-didimo.py

Grava eclesiastes/<ccc>/base/didimo-comm-eccl.md."""
import os, sys, re, unicodedata, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _eclesiastes_comum as C
_s = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ec-gregos-comum.py'))
G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)
txt = unicodedata.normalize('NFC', '\n'.join(G.limpo(C.ler(os.path.join(C.RAIZ, 'cache', 'tobias', 'didimo-Commentarii-in-Ecclesiasten.pdf.txt')))))
URL = C.khazarzar_url('Didymus the Blind_PG 39', 'Commentarii in Ecclesiasten.pdf')
por = G.cortar_por_ancoras(txt, G.ancoras(txt))
assert sorted(por) == [5, 6, 7, 8, 11, 12], sorted(por)
G.conferir(por)
cobre = {5: 'vv. 8–19 (o texto digital começa em 5,8, pág. 145 do códice)', 8: 'vv. 1–8 (o texto digital pára na pág. 239)'}
for c, t in por.items():
    pg = [int(x) for x in re.findall(r'(?m)^(\d{3})(?= \D)', t)]
    C.gravar(c, 'didimo-comm-eccl', 'Dídimo, o Cego, Comentário ao Eclesiastes (Tura)',
             G.campos('Dídimo, o Cego (c. 313–398)', 'Commentarii in Ecclesiasten (papiro de Tura)', f'Ecl {c}' + (f'; págs. {min(pg)}–{max(pg)} do códice' if pg else ''),
                      'ed. G. Binder, L. Liesenborghs, M. Gronewald et al. (PTA, 1965–1983)', URL, cobre.get(c, 'o capítulo')), t,
             nota='Edição moderna (papiro): citação curta. Texto com os sinais de edição (pontos sob letras, lacunas «·····»). Corte pelos lemas; o começo da 1.ª página de um capítulo pode trazer o fim do anterior. Dídimo foi condenado junto com o origenismo em textos posteriores: conferir o critério antes de usar como autoridade.')
for c in (1, 2, 3, 4, 9, 10):
    C.pista(c, 'gregos-didimo', f'Dídimo, *Comentário ao Eclesiastes* (Tura): o papiro comenta o cap. {c}, mas o texto digital do khazarzar não traz essas páginas (só 145–239 e 316–362); ver a ed. PTA (moderna). Extratos com o nome de Dídimo na catena de Procópio (1,1–4,6).')
C.gravar_extras('gregos-didimo'); C.finalizar()
G.registrar('ec-gregos-didimo', 'Dídimo, Commentarii in Ecclesiasten (Tura)', por, len(por), 'o texto digital só tem 5,8–8,8 e 11–12')
