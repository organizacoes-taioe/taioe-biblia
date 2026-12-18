"""Pseudo-Atanásio, Synopsis scripturae sacrae (PG 28, ~328–332): o resumo de «Βιβλίον ιβʹ, Ἔσδρας αʹ καὶ βʹ» e a frase do índice dos livros («Ἔσδρας πρῶτος καὶ δεύτερος, εἰς ἓν ἀριθμούμενοι βιβλίον»).

    python3 -I -X utf8 esd-gregos-synopsis.py

Texto extraído em pesquisa/cache/2samuel/g-synopsis-scripturae-sacrae.pdf.txt (khazarzar, Wayback). A Synopsis chama «Esdras 1» o apócrifo (começa em 2 Cr 35,1 = Esdras A) e «Esdras 2» o canônico (começa em Esd 1,1); o resumo mistura os dois:
a história dos três guardas de Dario (Zorobabel, «a verdade vence») é do Esdras A e vai só como pista; o resto é de Esd 1–10 e Ne. O resumo é dividido por frases, mapeadas à mão sobre o conteúdo.
"""
import os, re, sys, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _esdras_gregos as G, _esdras_comum as C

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


k_titulo = acha(r'εὐνούχου Ἰουδαίου|ἐν χειρὶ Ἰησοῦ')
k_pretexto = acha(r'πρόφασις τῆς ἐπανόδου')
k_num = acha(r'Εἰσὶ δὲ οἱ ἀναβάντες')
k_constr = acha(r'οἰκοδομοῦντες ἦσαν')
k_lei = acha(r'ὁ δὲ Ἔσδρας,\s*εὐφυὴς')
k_pascha = acha(r'ἐποίησαν τὸ Πάσχα νομίμως')
k_mulh = acha(r'Ἔσδρας δὲ, ἑωρακὼς')
k_livros = acha(r'Ἱστορεῖ\s*ται δὲ καὶ τοῦτο')
print('índices', k_titulo, k_pretexto, k_num, k_constr, k_lei, k_pascha, k_mulh, k_livros)
join = lambda a, b: ' '.join(SS[a:b])
FR = [([1], 'o título «Ἔσδρας αʹ καὶ βʹ», o autor (o sacerdote e leitor Esdras) e a matéria dos dois livros: a volta da Pérsia a Jerusalém', join(0, k_pretexto)),
      ([1], 'o índice dos livros: «Ἔσδρας πρῶτος καὶ δεύτερος, εἰς ἓν ἀριθμούμενοι βιβλίον» e o começo do segundo (Esd 1,1: o 1.º ano de Ciro, o cumprimento da palavra de Jeremias)', mi.group(0)),
      ([2], 'os que voltaram do cativeiro (Judá, Benjamim e Levitas; criados, cantores, camelos, jumentos; Esd 2)', join(k_num, k_constr)),
      ([3, 5, 6], 'os construtores: Zorobabel e Josué filho de Josedec (Esd 3, 5–6)', SS[k_constr]),
      ([7], 'Esdras, hábil na Lei, que traz o livro, lê e organiza o serviço do templo e dos levitas (Esd 7)', SS[k_lei]),
      ([9, 10], 'a expulsão das mulheres estrangeiras e a purificação do povo (Esd 9–10)', SS[k_lei] + ' ' + SS[k_pascha]),
      ([6, 8], 'a Páscoa e o jejum (Esd 6,19-22; 8,21-23)', SS[k_pascha]),
      ([9, 10], 'Esdras, ao ver as mulheres misturadas aos hebreus, chora, faz jurar a guarda da Lei e expulsa as mulheres (Esd 9–10; o trecho vem do «segundo livro»)', join(k_mulh, k_livros)),
      ([7], 'a história de que Esdras reuniu e reeditou os livros perdidos no cativeiro (tradição de 4 Esd 14)', join(k_livros, k_livros + 1))]
A_TXT = join(k_pretexto, k_num)
POR = {}
for caps, rot, tx in FR:
    for cap in caps:
        POR.setdefault(cap, []).append((rot, tx))
for cap, itens in sorted(POR.items()):
    campos = {'Autor': 'Pseudo-Atanásio (obra atribuída a Santo Atanásio, de autoria incerta)', 'Obra': 'Synopsis scripturae sacrae (Σύνοψις τῆς θείας Γραφῆς), Βιβλίον ιβʹ: Ἔσδρας αʹ καὶ βʹ',
              'Passagem': f'Esd {cap}: ' + '; '.join(r for r, _ in itens), 'Edição': 'PG 28, ~328–332 (marcas «28.332» no texto)', 'Fonte': URL,
              'Cobre': 'o resumo do livro (síntese de poucas linhas, não comentário)', 'Oriental': 'sim', 'Língua': 'grc'}
    C.gravar(cap, 'pseudo-atanasio-synopsis-esdras', 'Pseudo-Atanásio, Synopsis scripturae sacrae: Esdras (resumo)', campos, '\n\n'.join(f'**[{r}]**\n\n{tx}' for r, tx in itens),
             'A Synopsis chama «Esdras 1» o apócrifo (Esdras A) e «Esdras 2» o canônico; o resumo funde os dois e traz também matéria de Neemias (Ne 8–9 e 12). Fronteiras por capítulo aproximadas (frases mapeadas à mão).')
    print(f'Esd {cap}: Synopsis ({len(itens)})')
GR = 'gregos-synopsis'
C.pista(2, GR, f'Esdras A (1 Esdr 3–4): a Synopsis conta a «causa da volta»: os três guardas de Dario, Zorobabel, o vinho, o rei, as mulheres e «sobretudo a verdade», e o pedido de reconstruir Jerusalém. É do apócrifo (não de Esd). Texto: «{A_TXT[:700]}…»')
C.gravar_extras(GR)
C.finalizar()
caps = sorted(POR)
G.registrar('esd-gregos-synopsis', 'Pseudo-Atanásio, Synopsis scripturae sacrae: Βιβλίον ιβʹ, Ἔσδρας αʹ καὶ βʹ', caps, [f'{c:03d}/base/pseudo-atanasio-synopsis-esdras.md' for c in caps],
            'resumo curto, frases mapeadas à mão; Esdras A (três guardas) só como pista no cap. 2; mistura Esdras 1 e 2')
