"""Jó, grupo ori: Digital Syriac Corpus (syriaccorpus.org): onde os autores siríacos nomeiam Jó (ܐܝܘܒ), por NOME, sobre o texto sem sinais.
  - Comentário de Dionísio bar Salibi a Jó (texto 233, o único do corpus): vai INTEIRO ao cap. 1 como «só pista» (fora da comunhão com Roma; não vai ao site).
  - Os outros textos (Afraates, Jacó de Sarug, Efrém, Livro dos Degraus, etc.): uma pista por texto no cap. 1 (nome, n.º de menções, link); quem se confirmou fora da comunhão com Roma
    (Narsai, Filoxeno, Isaac de Nínive, Bar Hebreu, Moisés bar Kefa, Antão de Tagrit, Crônica de Zuqnin…) leva «só pista».

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 jo-ori-siriaco.py

Fonte: clone do Digital Syriac Corpus (TEI CC BY 4.0; base de domínio público) em cache/2samuel/orientais/sc. Sem Peshitta de Jó no corpus: as menções não têm capítulo; ver o texto no link."""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jo_comum as C
_s = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'jo-gregos-comum.py'))
G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)

SC = os.path.join(C.RAIZ, 'cache', '2samuel', 'orientais', 'sc', 'data', 'tei')
SIN = re.compile('[̀-ͯܰ-ݏـ‌‍]')
JOB = re.compile('(?<![ܐ-ܯ])ܐܝܘܒ(?![ܐ-ܯ])')
FORA = r'Narsai|Philoxenos|Isaac of Nineveh|Gregorius bar Hebraeus|Moshe bar Kepha|Anton of Tagrit|Dionysius bar Salibi|Joseph Hazzaya|Ishoʿyahb|Abraham of Nathpar|Timothy II|Jacob of Edessa|Daniel of Salah|Simeon of Beth Arsham|Cyrillona|Zuqnin|Chronicle of'
achados, n233 = [], False
for f in sorted(os.listdir(SC), key=lambda x: int(x[:-4]) if x[:-4].isdigit() else 0):
    if not f.endswith('.xml'):
        continue
    raw = open(os.path.join(SC, f), encoding='utf-8').read()
    t = SIN.sub('', raw)
    n = len(JOB.findall(t))
    if not n:
        continue
    num = f[:-4]
    ti = re.search(r'<title[^>]*>([^<]*)</title>', raw)
    ti = re.sub(r'\s+', ' ', ti.group(1)).strip() if ti else ''
    au = re.findall(r'<author[^>]*>([^<]*)<', raw)
    au = au[0].strip() if au else '?'
    fora = bool(re.search(FORA, au + ' ' + ti))
    achados.append((n, num, au, ti, fora))
    if num == '233':
        corpo = re.sub(r'<pb [^>]*n="(\d+)"[^>]*/>', r'[pág. \1]', raw[raw.find('<body'):])
        corpo = re.sub(r'<[^>]+>', ' ', corpo)
        corpo = re.sub(r'[ \t]+', ' ', corpo)
        corpo = re.sub(r'\n\s*\n+', '\n\n', corpo).strip()
        campos = G.campos('Dionísio bar Salibi (†1171)', 'Comentário a Jó (Old Testament Commentaries, texto 233 do Digital Syriac Corpus)', 'Jó (livro inteiro, sem divisão por capítulo)',
                          'Digital Syriac Corpus, texto 233 (manuscrito Syriaca 2295)', 'https://syriaccorpus.org/233', 'o comentário inteiro, 97 KB de siríaco', lingua='syr', oriental='sim')
        C.gravar(1, 'dionisio-bar-salibi-iob', 'Dionísio bar Salibi, Comentário a Jó (siríaco)', campos, corpo,
                 nota='Siríaco jacobita (miafisita), fora da comunhão com Roma: só pista. O texto vem sem divisão por capítulo (o corpus não traz a Peshitta de Jó para casar), por isso o comentário inteiro está neste arquivo do cap. 1.',
                 uso='só pista (Dionísio bar Salibi, siríaco jacobita fora da comunhão com Roma; não vai ao site)')
        n233 = True
achados.sort(reverse=True)
for n, num, au, ti, fora in achados:
    C.pista(1, 'ori-siriaco', f'{au}, {ti[:70]} (texto {num}): nomeia Jó {n}× (por nome, sem capítulo); https://syriaccorpus.org/{num}' + ('; SÓ PISTA (fora da comunhão com Roma; não vai ao site)' if fora else ''))
C.gravar_extras('ori-siriaco')
C.finalizar()
print(len(achados), 'textos com Jó; 233 gravado:', n233)
G.registrar('jo-ori-siriaco', 'Digital Syriac Corpus: menções a Jó e comentário de Dionísio bar Salibi (só pista)', [1], int(n233), f'{len(achados)} textos como pista; sem Peshitta de Jó no corpus', grupo='ori')
