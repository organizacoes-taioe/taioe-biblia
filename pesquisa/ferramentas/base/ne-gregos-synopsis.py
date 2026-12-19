"""Pseudo-Atanásio, Synopsis scripturae sacrae (PG 28, ~328–332): o resumo de «Βιβλίον ιβʹ, Ἔσδρας αʹ καὶ βʹ» e a frase do índice dos livros («Ἔσδρας πρῶτος καὶ δεύτερος, εἰς ἓν ἀριθμούμενοι βιβλίον»), na parte que toca Neemias (Neemias nomeado entre os construtores; Esdras lê a Lei, o jejum e as Tendas; o juramento e a expulsão das mulheres).

    python3 -I -X utf8 ne-gregos-synopsis.py

Texto extraído em pesquisa/cache/2samuel/g-synopsis-scripturae-sacrae.pdf.txt (khazarzar, Wayback). A Synopsis chama «Esdras 1» o apócrifo e «Esdras 2» o canônico (Esd-Ne); o resumo mistura os dois e é curto: Neemias aparece nomeado duas vezes (frases 3 e 16 e 20). As frases do «segundo livro» (Ne 8–10) são mapeadas à mão. O resumo é dividido por frases, mapeadas à mão sobre o conteúdo.
"""
import os, re, sys, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _neemias_gregos as G, _neemias_comum as C

SYN = os.path.join(C.RAIZ, 'cache', '2samuel', 'g-synopsis-scripturae-sacrae.pdf.txt')
URL = C.khazarzar_url('Athanasius the Great of Alexandria_ PG 25-28', 'Synopsis scripturae sacrae.pdf') + ' (fora do ar em 12/2026; Wayback: http://web.archive.org/web/2024id_/http://khazarzar.skeptik.net/pgm/PG_Migne/Athanasius%20the%20Great%20of%20Alexandria_%20PG%2025-28/Synopsis%20scripturae%20sacrae.pdf)'
t = unicodedata.normalize('NFC', re.sub(r'\s+', ' ', C.ler(SYN)))
t = re.sub(r'\d+ Ερευνητικό έργο.*?Επιτρέπεται η ελεύθερη χρήση του υλικού µε αναφορά στην πηγή προέλευσής του\.', '', t)
i0 = t.index('Βιβλίον ιβʹ, Ἔσδρας')
i1 = t.index('Βιβλίον ιγʹ, Ψαλτήριον', i0)
sec = t[i0:i1]
SS = [s.strip() for s in re.split(r'(?<=[.;·])\s+', sec) if s.strip()]
print(len(SS), 'frases')
# índice: frase sobre Esdras 1 e 2
mi = re.search(r'Ἔσδρας πρῶτος καὶ δεύτερος.*?Περσῶν\.', t[:5000])
assert mi, 'índice'
# mapa de frases -> capítulos, lido do conteúdo (frases achadas por regex): título e matéria (1); três soldados = Esdras A (pista); número dos que voltaram (2); construtores (3, 5, 6); a Lei (7); Páscoa/jejum (6, 8); mulheres (9, 10); restauração dos livros (7)
def acha(rx):
    return next(k for k, s in enumerate(SS) if re.search(rx, s))


k_tit = acha(r'ἐν χειρὶ Ἰησοῦ')
k_constr = acha(r'οἰκοδομοῦντες ἦσαν')
k_lei = acha(r'ὁ δὲ Ἔσδρας,\s*εὐφυὴς')
k_seg = acha(r'δευτέρῳ λόγῳ')
k_neem = acha(r'πλείω δὲ ἐξηγεῖται περὶ Νεεμίου')
k_leit = acha(r'Ἔσδρας ἀναγινώσκων διέστελλεν')
k_tend = acha(r'ἑβδόμῳ μηνὶ ἐποίησαν τὴν νηστείαν')
k_mulh = acha(r'ἑωρακὼς ἐπιμιγείσας')
k_fim = acha(r'ηὐφράνθησαν')
k_livros = acha(r'Ἱστορεῖ\s*ται δὲ καὶ τοῦτο')
print('índices', k_tit, k_constr, k_lei, k_seg, k_neem, k_leit, k_tend, k_mulh, k_fim, k_livros)
join = lambda a, b: ' '.join(SS[a:b])
FR = [([1], 'o índice dos livros: «Ἔσδρας πρῶτος καὶ δεύτερος, εἰς ἓν ἀριθμούμενοι βιβλίον» (Esdras e Neemias contados num só livro)', mi.group(0)),
      ([1, 2], 'o título do livro: a volta «ἐν χειρὶ Ἰησοῦ τοῦ Ἰωσεδὲκ, καὶ Ἔσδρα, καὶ Ζοροβάβελ, καὶ Νεεμία εὐνούχου Ἰουδαίου» (Neemias, o «eunuco» = copeiro do rei)', SS[k_tit]),
      ([2, 3], 'os construtores: «Ζοροβάβελ, Ἰησοῦς ὁ τοῦ Ἰωσεδὲκ, καὶ Νεεμίας» (a reconstrução)', SS[k_constr]),
      ([8, 13], 'Esdras, hábil na Lei, que traz o livro, lê, ordena o serviço e faz expulsar as mulheres estrangeiras (Ne 8; 13,23-27; Esd 9–10)', join(k_lei, k_lei + 2)),
      ([1, 2], 'o «segundo livro»: o mais é sobre Neemias, o «eunuco», que também pediu a reconstrução (Ne 1–2)', join(k_seg, k_leit)),
      ([8], 'Esdras lê a Lei, Josué, Bani e Abias instruem o povo, o povo entende e celebra (Ne 8,1-12)', join(k_leit, k_tend)),
      ([8, 9], 'o jejum e a festa das Tendas no 7.º mês, «não fizeram assim desde os dias de Josué filho de Num» (Ne 8,13-18; 9,1)', SS[k_tend] + ' ' + SS[k_tend + 1].split(' Ἔσδρας δὲ')[0]),
      ([10, 13], 'Esdras vê as mulheres estrangeiras misturadas aos hebreus, chora, faz o povo prometer guardar a Lei, expulsa as mulheres e todos juram (Ne 10,29-30; 13,23-27; Esd 9–10)', SS[k_mulh] + ' ' + join(k_mulh + 1, k_fim)),
      ([8, 12], 'o povo santificado e purificado «se alegrou» e voltou cada um para sua casa (Ne 8,12.18; 12,43)', SS[k_fim]),
      ([8], 'a história de que Esdras reuniu e reeditou os livros perdidos no cativeiro (tradição de 4 Esd 14), relacionada à leitura da Lei de Ne 8', SS[k_livros])]
POR = {}
for caps, rot, tx in FR:
    for cap in caps:
        POR.setdefault(cap, []).append((rot, tx))
for cap, itens in sorted(POR.items()):
    campos = {'Autor': 'Pseudo-Atanásio (obra atribuída a Santo Atanásio, de autoria incerta)', 'Obra': 'Synopsis scripturae sacrae (Σύνοψις τῆς θείας Γραφῆς), Βιβλίον ιβʹ: Ἔσδρας αʹ καὶ βʹ',
              'Passagem': f'Ne {cap}: ' + '; '.join(r for r, _ in itens), 'Edição': 'PG 28, ~328–332 (marcas «28.332» no texto)', 'Fonte': URL,
              'Cobre': 'o resumo do livro (síntese de poucas linhas, não comentário)', 'Oriental': 'sim', 'Língua': 'grc'}
    C.gravar(cap, 'pseudo-atanasio-synopsis-neemias', 'Pseudo-Atanásio, Synopsis scripturae sacrae: Neemias (resumo)', campos, '\n\n'.join(f'**[{r}]**\n\n{tx}' for r, tx in itens),
             'A Synopsis chama «Esdras 1» o apócrifo (Esdras A) e «Esdras 2» o canônico; o resumo funde os dois e traz matéria de Neemias em poucas frases (o nome em duas; Ne 8–10 e 13 sem o nome). Fronteiras por capítulo aproximadas (frases mapeadas à mão).')
    print(f'Ne {cap}: Synopsis ({len(itens)})')
GR = 'gregos-synopsis'
C.pista(8, GR, 'Esdras A (1 Esdr 9,37-55 = Ne 8,1-12): a Synopsis mistura os dois livros; o paralelo em 1 Esdras é do apócrifo (não de Ne).')
C.gravar_extras(GR)
C.finalizar()
caps = sorted(POR)
G.registrar('ne-gregos-synopsis', 'Pseudo-Atanásio, Synopsis scripturae sacrae: Βιβλίον ιβʹ, Ἔσδρας αʹ καὶ βʹ (parte de Neemias)', caps, [f'{c:03d}/base/pseudo-atanasio-synopsis-neemias.md' for c in caps],
            'resumo curto, frases mapeadas à mão; poucas frases tratam de Neemias; mistura Esdras 1 e 2')
