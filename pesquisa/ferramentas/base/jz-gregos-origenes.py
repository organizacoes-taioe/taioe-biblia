"""Orígenes, textos GREGOS sobre Juízes (khazarzar, «Ψηφιακή Πατρολογία»), por capítulo de Juízes (NV): dois escritos pequenos.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/jz-gregos-origenes.py

Baixa UMA vez de https://khazarzar.skeptik.net/pgm/PG_Migne/Origenes_PG%2011-17/ (cache: origenes-{adn,sel}-jz.pdf; pequenos; ficam):
- «Adnotationes in Judices» (PG 17, 37 e 40; 1,7 KB): três escólios com «ΚΕΦ. Xʹ. Στίχ. yʹ.»: Jz 15,19 (a fonte na queixada), Jz 20,21 (por que Benjamim vence
  Israel) e Jz 21,20-21 (o rapto das moças de Silo; é a mesma resposta de Teodoreto, q. XXVIII).
- «Selecta in Judices» (PG 12, 949–952; 2 KB): glosas de cadeia, cortadas pelos lemas: Jz 11,30 (voto de Jefté), 12,6 (Chibolet), 13,2.5 (a estéril; o nazireu),
  16,17 (o ferro na cabeça: o cabelo de Sansão), 17,5 (efod e terafim) e 20,21 (os filhos de Benjamim).
Não há «Homiliae in Judices» em grego no khazarzar (404): o texto completo das nove homilias é o latim de Rufino (grupo dos latinos); a catena de Procópio
(`jz-gregos-procopio.py`) traz Orígenes em partes. Escólios de cadeia: atribuição incerta. Orígenes não é santo: escrever «Orígenes».
"""
import os, re, sys, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _juizes_comum as C

PASTA = 'Origenes_PG 11-17'
U_ADN = C.khazarzar_url(PASTA, 'Adnotationes in Judices.pdf')
U_SEL = C.khazarzar_url(PASTA, 'Selecta in Judices.pdf')
C.baixar(U_ADN, 'origenes-adn-jz.pdf', minimo=500)
C.baixar(U_SEL, 'origenes-sel-jz.pdf', minimo=500)
RODAPE = re.compile(r'Ερευνητικό έργο.*?ελεύθερη χρήση[^\n]*\n?', re.S)


def limpo(nome):
    t = RODAPE.sub('', C.pdf_texto(nome))
    t = re.sub(r'\n\d{1,2}\s*$', '', t.strip())
    return re.sub(r'\s+', ' ', unicodedata.normalize('NFC', t)).strip()


por = {c: [] for c in C.CAPS}  # cap -> [(obra, ref, texto)]

A = limpo('origenes-adn-jz.pdf')
A = A.split('ΕΚΛΟΓΑΙ ΕΙΣ ΤΟΥΣ ΚΡΙΤΑΣ.', 1)[1].strip()
m = [x.start() for x in re.finditer(r'ΚΕΦ\.', A)]
assert len(m) == 3, m
ADN = [([15], 'ΚΕΦ. ΙΕʹ, Στίχ. ιθʹ (Jz 15,19: Deus abre a fonte na queixada)'), ([20], 'ΚΕΦ. Κʹ, Στίχ. καʹ (Jz 20,21: por que Israel é vencido justamente)'),
       ([21], 'ΚΕΦ. ΚΑʹ, Στίχ. κʹ, καʹ (Jz 21,20-21: o rapto das moças de Silo)')]
for (caps, ref), a, b in zip(ADN, m, m[1:] + [len(A)]):
    txt = re.sub(r'^\s*17\.\d+\s*', '', A[a:b].strip())
    txt = re.sub(r'\s*17\.\d+\s*$', '', txt)  # marca de coluna da PG 17 no fim
    for cap in caps:
        por[cap].append(('Adnotationes in Judices (PG 17, 37 e 40)', ref, txt))

S = limpo('origenes-sel-jz.pdf')
S = re.sub(r'^.*?ΕΚΛΟΓΑΙ ΕΙΣ ΤΟΥΣ ΚΡΙΤΑΣ\.\s*(12\.949\s*)?', '', S)
SEL = [('Καὶ εὔξατο Ἰεφθάε', [11], 'Jz 11,30 (o voto de Jefté e o Espírito do Senhor)'), ('Εἱπὸν δὴ στάχυς', [12], 'Jz 12,6 (Chibolet: «espiga»)'),
       ('Καὶ γυνὴ αὐτοῦ στεῖρα', [13], 'Jz 13,2 (a mulher de Manoé «estéril»)'),
       ('Σίδηρος οὐκ ἀνέβη', [13, 16], 'Jz 13,5 e 16,17 (nazireu: o ferro na cabeça; os cabelos de Sansão; «Naziraion» em siríaco)'),
       ('Καὶ ἐποίησεν Ἐφὼδ', [17], 'Jz 17,5 (efod e terafim de Micas)'), ('Καὶ ἐξῆλθον οἱ υἱοὶ Βενιαμίν', [20], 'Jz 20,21 (por que Benjamim vence)')]
pos = []
for ini, caps, ref in SEL:
    i = S.find(unicodedata.normalize('NFC', ini))
    assert i >= 0, ini
    pos.append(i)
assert pos == sorted(pos), pos
for (ini, caps, ref), a, b in zip(SEL, pos, pos[1:] + [len(S)]):
    txt = S[a:b].strip()
    for cap in caps:
        por[cap].append(('Selecta in Judices (PG 12, 949–952)', ref, txt))

n_arq = 0
for cap in C.CAPS:
    ps = por[cap]
    if not ps:
        C.ausente(cap, 'gregos-origenes', 'Orígenes (grego): Adnotationes e Selecta in Judices não têm nada deste capítulo (as homilias gregas não se conservaram; ver o latim de Rufino).')
        continue
    corpo = '\n\n'.join(f'**[Orígenes, {o}: {r}]**\n\n{t}' for o, r, t in ps)
    campos = {
        'Autor': 'Orígenes (c. 185–c. 253), escólios de cadeia',
        'Obra': 'Adnotationes e Selecta in Judices',
        'Passagem': f'Jz {cap}; ' + '; '.join(r for o, r, t in ps),
        'Edição': 'PG 17, 37 e 40 (Adnotationes); PG 12, 949–952 (Selecta)',
        'Fonte': f'{U_SEL} ; {U_ADN}',
        'Cobre': 'os escólios gregos que tratam deste capítulo (atribuição de capítulo pelo lema)',
        'Oriental': 'sim',
        'Língua': 'grc',
    }
    nota = ('Texto grego da «Ψηφιακή Πατρολογία» (Univ. do Egeu, 2006; uso livre com a fonte indicada). Glosas de cadeia: a atribuição a Orígenes é incerta '
            '(a Adnotatio de Jz 21 coincide com Teodoreto, q. XXVIII). Os números «17.37», «12.949» do PDF são coluna/página da PG. '
            'O texto completo de Orígenes sobre Juízes é o latim de Rufino (9 homilias; outro script, grupo dos latinos).')
    C.gravar(cap, 'origenes-escolios-gregos-juizes', 'Orígenes, escólios gregos sobre Juízes', campos, corpo, nota)
    n_arq += 1
    print(f'Jz {cap:2d}: {[r[:22] for o, r, t in ps]}  {sum(len(t) for o, r, t in ps)} car.')
print(n_arq, 'arquivos')
C.gravar_extras('gregos-origenes')
C.finalizar()
