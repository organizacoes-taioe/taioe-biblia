"""Provérbios, grupo ori: Digital Syriac Corpus (syriaccorpus.org): onde os autores siríacos citam «os Provérbios de Salomão» (ܡܬܠܐ ܕܫܠܝܡܘܢ), sobre; e o Comentário literal a Provérbios de Dionísio bar Salibi (texto 239; só pista), inteiro no cap. 1, o texto sem sinais.
Só pistas (uma por texto, no cap. 1, com n.º de menções e link); o corpus não traz a Peshitta de Provérbios para casar versículos, e os comentários a Provérbios
de Dionísio bar Salibi, Isho`dad e bar Koni não estão no corpus. Quem se confirmou fora da comunhão com Roma leva «SÓ PISTA».
Santo Efrém: o comentário siríaco a Provérbios não existe (Assemani II traz Jó, Isaías, Jeremias, Ezequiel, Daniel...): ausente.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pv-ori-siriaco.py

Fonte: clone do Digital Syriac Corpus (TEI CC BY 4.0) em cache/2samuel/orientais/sc."""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _proverbios_comum as C
_s = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pv-gregos-comum.py'))
G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)

SC = os.path.join(C.RAIZ, 'cache', '2samuel', 'orientais', 'sc', 'data', 'tei')
SIN = re.compile('[̀-ͯܰ-ݏـ‌‍]')
JOB = re.compile('ܡܬܠܐ\\s+ܕ?ܫܠܝܡܘܢ')
FORA = r'Narsai|Philoxenos|Isaac of Nineveh|Gregorius bar Hebraeus|Moshe bar Kepha|Anton of Tagrit|Dionysius bar Salibi|Joseph Hazzaya|Ishoʿyahb|Abraham of Nathpar|Timothy II|Jacob of Edessa|Daniel of Salah|Simeon of Beth Arsham|Cyrillona|Zuqnin|Chronicle of'
achados = []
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
raw = open(os.path.join(SC, '239.xml'), encoding='utf-8').read()
corpo = re.sub(r'<pb [^>]*n="(\d+)"[^>]*/>', r'[pág. \1]', raw[raw.find('<body'):])
corpo = re.sub(r'<[^>]+>', ' ', corpo)
corpo = re.sub(r'[ \t]+', ' ', corpo)
corpo = re.sub(r'\n\s*\n+', '\n\n', corpo).strip()
campos = G.campos('Dionísio bar Salibi (†1171)', 'Comentário literal a Provérbios (Old Testament Commentaries, texto 239 do Digital Syriac Corpus)', 'Provérbios (livro inteiro, sem divisão por capítulo)',
                  'Digital Syriac Corpus, texto 239', 'https://syriaccorpus.org/239', 'o comentário inteiro, siríaco', lingua='syr', oriental='sim')
C.gravar(1, 'dionisio-bar-salibi-prov', 'Dionísio bar Salibi, Comentário literal a Provérbios (siríaco)', campos, corpo,
         nota='Siríaco jacobita (miafisita), fora da comunhão com Roma: só pista. O texto vem sem divisão por capítulo (o corpus não traz a Peshitta de Provérbios para casar), por isso o comentário inteiro está neste arquivo do cap. 1.',
         uso='só pista (Dionísio bar Salibi, siríaco jacobita fora da comunhão com Roma; não vai ao site)')
n233 = True
achados.sort(reverse=True)
for n, num, au, ti, fora in achados:
    C.pista(1, 'ori-siriaco', f'{au}, {ti[:70]} (texto {num}): cita «os Provérbios de Salomão» {n}× (sem capítulo); https://syriaccorpus.org/{num}' + ('; SÓ PISTA (fora da comunhão com Roma; não vai ao site)' if fora else ''))
C.ausente(1, 'ori-siriaco', 'Santo Efrém, o Sírio: não há comentário seu a Provérbios (Assemani II tem Jó, Isaías, Jeremias, Ezequiel, Daniel…); nada a cortar')
C.pista(1, 'ori-siriaco', 'Isho`dad de Merv e Teodoro bar Koni têm comentários a Provérbios, mas fora da comunhão com Roma e fora do Digital Syriac Corpus: SÓ PISTA (não baixados)')
C.pista(1, 'ori-siriaco', 'Santo Efrém e Jacó de Sarug: Pr 8,22 e a Sabedoria aparecem nos hinos «Sobre a Fé» e nos memre; ver os textos do corpus listados acima')
C.gravar_extras('ori-siriaco')
C.finalizar()
print(len(achados), 'textos com Provérbios')
G.registrar('pv-ori-siriaco', 'Digital Syriac Corpus: menções aos Provérbios de Salomão (só pistas)', [1], 1, f'{len(achados)} textos como pista; sem Peshitta de Provérbios no corpus', grupo='ori')
