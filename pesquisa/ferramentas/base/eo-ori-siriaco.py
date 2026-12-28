"""Eclesiástico, orientais: Digital Syriac Corpus (cache/2samuel/orientais/sc). Corta os dois parágrafos do Liber Graduum (memre 7 e 19) que
citam «Bar Sira»; Dionísio bar Salibi (Comentário ao Ben Sira, texto 258) fica só como pista (siro-ortodoxo); Efrém, Afraates, Tiago de Sarug
e Narek: pistas e ausências.

    python3 -I -X utf8 pesquisa/ferramentas/base/eo-ori-siriaco.py"""
import os, sys, re, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _eclesiastico_comum as C
_s = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eo-gregos-comum.py'))
G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)

SC = os.path.join(C.RAIZ, 'cache', '2samuel', 'orientais', 'sc', 'data', 'tei')
PONTOS = re.compile('[\u0730-\u074a\u0307\u0308\u0323\u0324\u0330\u0331]')
# (capítulo do Eclo, texto do corpus, memrá, o que cita)
CORTES = [(38, 194, 7, 'Deus deu os remédios, as ervas «que nos curam, como diz Bar Sira» (cf. Eclo 38,4)'),
          (2, 206, 19, '«Bar Asira» sobre afastar a alma do que há na terra e as provações de quem se entrega ao temor de Deus (cf. Eclo 2,1-5; citação livre)')]
arqs, caps = 0, set()
for cap, n, memra, oque in CORTES:
    t = C.ler(os.path.join(SC, f'{n}.xml'))
    blocos = re.findall(r'<(ab|p)\b[^>]*>(.*?)</\1>', t[t.find('<body'):], re.S)
    limpos = [re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', b)).strip() for _, b in blocos]
    achados = [x for x in limpos if re.search('ܒܪ ?ܐ?ܣܝܪܐ', PONTOS.sub('', x))]
    if not achados:
        print('não achado', n)
        continue
    C.gravar(cap, 'liber-graduum-passagens', f'Liber Graduum (anônimo siríaco), memrá {memra}: cita o Eclesiástico {cap}',
             G.campos('Anônimo siríaco (Liber Graduum, séc. IV)', f'Liber Graduum, memrá {memra}', f'Eclo {cap}', 'Ed. M. Kmosko, Patrologia Syriaca III (1926), pelo Digital Syriac Corpus: conferir colunas',
                      f'https://syriaccorpus.org/{n}', f'só o trecho que cita: {oque}', lingua='syr'), '\n\n'.join(achados),
             nota='Obra anônima, anterior aos cismas orientais; há quem a ligue ao messalianismo: conferir antes de usar no site. Versículo identificado pela leitura do siríaco, não medido.')
    arqs += 1; caps.add(cap)
    print(cap, len(achados), [len(x) for x in achados])
for c in C.CAPS:
    C.pista(c, 'ori', 'Dionísio bar Salibi (†1171), *Comentário ao livro de Ben Sira* (comentário corrido; Digital Syriac Corpus, texto 258, https://syriaccorpus.org/258): SÓ PISTA (siro-ortodoxo, fora da comunhão com Roma; não vai ao site). Não cortado.')
    C.ausente(c, 'ori', 'Santo Efrém, Afraates, São Tiago de Sarug: não se conhece comentário seu ao Eclesiástico; no Digital Syriac Corpus o nome «Bar Sira» só aparece no Liber Graduum (memre 7 e 19) e em Bar Salibi. Citações sem o nome do livro não foram procuradas.')
    C.pista(c, 'ori', 'Santo Efrém, Afraates, São Tiago de Sarug: alusões sem nome do livro não varridas. São Gregório de Narek, *Livro das Lamentações*: sem índice por versículo (archive.org/details/narekaghtitsham00awetgoog, OCR armênio fraco); não varrido.')
C.gravar_extras('ori'); C.finalizar()
G.registrar('eo-ori-siriaco', 'Digital Syriac Corpus: Liber Graduum (2 trechos); Bar Salibi e outros como pista', caps, arqs, 'alusões sem nome não procuradas', grupo='gregos')
