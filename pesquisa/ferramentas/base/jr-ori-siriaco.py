"""Orientais de Jeremias no Digital Syriac Corpus (cache/2samuel/orientais/sc): os parágrafos das Demonstrações de Afraates que citam
Jeremias pelo nome e tratam de um versículo dele, e o trecho de Tiago de Sarug (memrá sobre a estrela) sobre Raquel (Jr 31,15).
Capítulo dado pela leitura do siríaco, não medido. Uso: python3 -I -X utf8 pesquisa/ferramentas/base/jr-ori-siriaco.py"""
import importlib, os, re, sys, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jeremias_comum as C
G = importlib.import_module('jr-gregos-comum')
SC = os.path.join(C.RAIZ, 'cache', '2samuel', 'orientais', 'sc', 'data', 'tei')
# capítulo -> [(demonstração, §, versículos)]
AF = {2: [(11, 1, '2,21'), (21, 7, '2,10-11')], 3: [(7, 9, '3,14.22')], 4: [(11, 11, '4,4')], 5: [(14, 36, '5,22')], 6: [(16, 2, '6,16 (e 44,16)'), (19, 3, '6,30 e 2,x')],
      7: [(1, 3, '7,4-5')], 9: [(5, 2, '9,22-23'), (11, 5, '9,24-25'), (14, 29, '9,22-23')], 12: [(12, 4, '12,7-9 e 6,16'), (19, 5, '12,7 e 2,21'), (15, 7, '6,30 e 12,7')],
      15: [(23, 5, '15,1'), (23, 6, '15,1')], 16: [(16, 1, '16,19'), (18, 7, '16,2')], 18: [(2, 10, '18,7-10'), (7, 10, '18,7-8')], 20: [(5, 8, '20,9 (e 5,14; 23,29)')],
      25: [(21, 6, '25,15-29 (taça das nações)')], 27: [(17, 6, '27,8 (e 7,4)'), (23, 64, '27,12'), (23, 65, '27,12 e 38,17')], 29: [(3, 15, '29,10 (setenta anos)'), (19, 8, '29 (carta à Babilônia; setenta anos)')],
      31: [(12, 11, '31,31-32')], 38: [(2, 18, '38 (os que o lançaram no poço)'), (16, 6, '38 (Ebed-Melec)'), (14, 45, '38 (perseguições; a cisterna)'), (21, 22, '38 (perseguido, figura de Jesus)'), (21, 21, '38 (diante de Sedecias)'), (23, 54, '38')],
      44: [(19, 12, '44,16')], 51: [(5, 11, '51,7')]}
pos = lambda t: re.sub(r'<note\b.*?</note>|<!--.*?-->', ' ', t[t.find('<body'):], flags=re.S)


def secao(n, s):
    b = pos(C.ler(os.path.join(SC, f'{n}.xml')))
    for m in re.finditer(r'<div[^>]*\bn="%d"[^>]*>(.*?)</div>' % s, b, re.S):
        x = re.sub(r'<head.*?</head>', ' ', m.group(1), flags=re.S)
        return ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', x)).split())
    raise SystemExit(f'sem § {s} em {n}')


feitos = []
for c, l in sorted(AF.items()):
    blocos = [f'**[Demonstração {d}, § {s}: Jr {v}]**\n\n{secao(d, s)}' for d, s, v in l[:8]]
    C.gravar(c, 'afraates-demonstrationes-passagens', f'Afraates, Demonstrações: passagens sobre Jr {c}',
             G.campos('Afraates, o Sábio Persa (c. 270–c. 345)', 'Demonstrações (Taḥwyāṯā)', G.passagem(c), 'J. Parisot, Patrologia Syriaca I (1894–1907), pelo Digital Syriac Corpus: colunas a conferir',
                      'https://syriaccorpus.org/<n.º da demonstração> (textos 1–23)', 'os parágrafos inteiros que citam o profeta sobre o capítulo', 'syr'),
             '\n\n'.join(blocos), 'Versículos identificados pela leitura do siríaco (Afraates cita a Peshitta, às vezes de memória); não medidos.')
    feitos.append(c)
# Tiago de Sarug, memrá sobre a estrela: Raquel chora (Jr 31,15)
b = pos(C.ler(os.path.join(SC, '345.xml')))
limpo = ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', b)).split())
pts = re.compile('[\u0730-\u074a\u0307\u0308\u0323\u0324\u0330\u0331]')
m = re.search(''.join(ch + '[\u0730-\u074a\u0307\u0308\u0323\u0324\u0330\u0331]*' for ch in 'ܐܪܡܝܐ'), limpo)
a, z = limpo.rfind(' ', 0, max(0, m.start() - 1500)), limpo.find(' ', m.end() + 2500)
C.gravar(31, 'tiago-de-sarug-estrela-dos-magos', 'São Tiago de Sarug, memrá sobre a estrela dos magos: Raquel chora (Jr 31,15)',
         G.campos('São Tiago (Jacó) de Sarug (c. 451–521)', 'Memrá sobre a estrela que os magos viram', 'Jr 31,15 (LXX 38,15)', 'Ed. P. Bedjan, pelo Digital Syriac Corpus: conferir páginas',
                  'https://syriaccorpus.org/345', 'só o trecho em torno da citação', 'syr'), '[…] ' + limpo[a:z].strip() + ' […]')
C.pista(31, 'ori-siriaco', 'São Gregório de Narek, Livro das Lamentações: não há texto no cache; não varrido.')
C.pista(31, 'ori-siriaco', 'Narsai (fora da comunhão com Roma: só pista): nomeia Jeremias nos textos 28, 51 e 58 do Digital Syriac Corpus; não cortado.')
C.gravar_extras('ori-siriaco')
C.finalizar()
G.registrar('jr-ori-siriaco.py', 'Afraates e Tiago de Sarug (Digital Syriac Corpus)', feitos + [31], len(feitos) + 1)
print(feitos, z - a)
