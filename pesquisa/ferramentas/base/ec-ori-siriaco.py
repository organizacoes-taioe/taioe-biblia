"""Eclesiastes, grupo ori: Digital Syriac Corpus (syriaccorpus.org). O comentário de Dionísio bar Salibi ao Eclesiastes (texto 240; só pista), inteiro
no cap. 1 (o TEI não divide por capítulo), e como pistas os textos que nomeiam «Qohelet» (ܩܘܗܠܬ) ou dizem «vaidade das vaidades».

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ec-ori-siriaco.py

Fonte: clone do corpus (TEI CC BY 4.0) em cache/2samuel/orientais/sc."""
import os, sys, re, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _eclesiastes_comum as C
_s = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ec-gregos-comum.py'))
G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)
SC = os.path.join(C.RAIZ, 'cache', '2samuel', 'orientais', 'sc', 'data', 'tei')
SIN = re.compile('[\u0300-\u036f\u0730-\u074f\u0640\u200c\u200d]')
FORA = r'Narsai|Philoxenos|Isaac of Nineveh|bar Hebraeus|bar Kepha|bar Salibi|Ishoʿ'
achados = []
for f in sorted(os.listdir(SC)):
    if not f.endswith('.xml') or f == '240.xml':
        continue
    raw = open(os.path.join(SC, f), encoding='utf-8').read()
    t = SIN.sub('', raw)
    q, h = len(re.findall('ܩܘܗܠܬ', t)), len(re.findall('ܗܒܠ ܗܒܠ[ܝ\u0308]*ܢ', t))
    if q + h:
        au = re.findall(r'<author[^>]*>([^<]*)<', raw)
        achados.append((q + h, f[:-4], au[0].strip() if au else '?', q, h))
raw = open(os.path.join(SC, '240.xml'), encoding='utf-8').read()
corpo = re.sub(r'<pb [^>]*n="(\d+)"[^>]*/>', r'[pág. \1]', raw[raw.find('<body'):])
corpo = re.sub(r'<[^>]+>', ' ', corpo)
corpo = re.sub(r'\n\s*\n+', '\n\n', re.sub(r'[ \t]+', ' ', corpo)).strip()
C.gravar(1, 'dionisio-bar-salibi-comm-eccl', 'Dionísio bar Salibi, Comentário ao Eclesiastes (siríaco)',
         G.campos('Dionísio bar Salibi (†1171)', 'Comentário literal ao Eclesiastes segundo a Peshitta (Old Testament Commentaries, texto 240)', 'Eclesiastes (livro inteiro, sem divisão por capítulo)',
                  'Digital Syriac Corpus, texto 240', 'https://syriaccorpus.org/240', 'o comentário inteiro', lingua='syr', oriental='sim'), corpo,
         nota='Siríaco jacobita (miafisita), fora da comunhão com Roma: só pista. O corpus não divide por capítulo; o comentário inteiro está neste arquivo do cap. 1.',
         uso='só pista (Dionísio bar Salibi, fora da comunhão com Roma; não vai ao site)')
for c in range(2, 13):
    C.pista(c, 'ori-siriaco', 'Dionísio bar Salibi, *Comentário ao Eclesiastes* (siríaco): o texto inteiro está em `001/base/dionisio-bar-salibi-comm-eccl.md`; https://syriaccorpus.org/240; SÓ PISTA (fora da comunhão com Roma)')
for n, num, au, q, h in sorted(achados, reverse=True):
    C.pista(1, 'ori-siriaco', f'{au} (texto {num}): «Qohelet» {q}×, «vaidade das vaidades» {h}×; https://syriaccorpus.org/{num}' + ('; SÓ PISTA (fora da comunhão com Roma; não vai ao site)' if re.search(FORA, au) else ''))
C.ausente(1, 'ori-siriaco', 'Santo Efrém, o Sírio: não se conhece comentário seu ao Eclesiastes em siríaco, e o Digital Syriac Corpus não traz texto dele que nomeie «Qohelet» (ausência não conferida nas edições impressas).')
C.pista(1, 'ori-siriaco', 'Isho`dad de Merv e Teodoro bar Koni comentam o Eclesiastes, mas fora da comunhão com Roma e fora do corpus: SÓ PISTA (não baixados).')
C.gravar_extras('ori-siriaco'); C.finalizar()
print(len(achados), achados)
G.registrar('ec-ori-siriaco', 'Digital Syriac Corpus: Dionísio bar Salibi, Comentário ao Eclesiastes (só pista) e menções', [1], 1, f'{len(achados)} textos como pista', grupo='ori')
