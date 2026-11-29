"""Crisóstomo e Gregório de Nissa sobre episódios de Josué: cortes claros e pistas (khazarzar, «Ψηφιακή Πατρολογία»).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/js-grc-pistas.py

Varri com palavras-chave de Josué («Ναυῆ», Ῥαάβ, Ἱεριχώ, Γαβαών, Ἄχαρ, κιβωτός…) o grego de: Crisóstomo, *In epistulam ad Hebraeos* (PG 63; hom. 26–27 =
Hb 11), *In Jordanem fluvium* (PG 61, 725 ss.; atribuição duvidosa), *In sanctam theophaniam*, *De baptismo Christi*; Gregório de Nissa, *De vita Mosis* e
*In diem luminum*. Só há trecho claro em:
- Hb hom. 27 (PG 63, 184–189): Hb 11,30 (os muros de Jericó) → Js 6; Hb 11,31 (Raab) → Js 2; e o «Στήτω ὁ ἥλιος κατὰ Γαβαών» com a lição sobre Josué
  → Js 10. (A hom. 26 só cita Raab de passagem, numa lista: pista.)
- pseudo-Crisóstomo(?) *In Jordanem fluvium*: a travessia do Jordão por Josué com a arca (Js 3), texto inteiro (9 KB).
Nada em Nissa (Vida de Moisés: nenhuma ocorrência de «Ναυῆ»; In diem luminum, só a arca de Moisés), nem nas homilias da Teofania de Crisóstomo.
Os PDFs (2 MB o de Hb) são apagados no fim; o texto extraído (.txt) fica no cache.
"""
import os, re, sys, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _josue_comum as C

PASTA = 'John Chrysostom_PG 47-64'
U_HEB = C.khazarzar_url(PASTA, 'In epistulam ad Hebraeos.pdf')
U_JOR = C.khazarzar_url(PASTA, 'In Jordanem fluvium.pdf')
RODAPE = re.compile(r'Ερευνητικό έργο.*?ελεύθερη χρήση[^\n]*\n\s*\d*\n?', re.S)
for u, n in ((U_HEB, 'cris-heb.pdf'), (U_JOR, 'cris-jord.pdf')):
    if not os.path.exists(C.caminho(n + '.txt')):
        C.baixar(u, n, minimo=500)


def grc(nome):
    t = unicodedata.normalize('NFC', RODAPE.sub('', C.pdf_texto(nome)))
    return t


def pg(t, vol):
    return re.sub(r'\b%d\.(\d{2,4})\b' % vol, r'[PG %d, \1]' % vol, t)


def corte(t, ini, fim, incl_fim=True):
    t = re.sub(r'[ \t]*\n[ \t]*', ' ', t)
    a = t.index(unicodedata.normalize('NFC', ini))
    b = t.index(unicodedata.normalize('NFC', fim), a) + (len(fim) if incl_fim else 0)
    return t[a:b].strip()


H = grc('cris-heb.pdf')
H = re.sub(r'\n\d{1,3}\n', '\n', H)
Ht = re.sub(r'[ \t]*\n[ \t]*', ' ', H)
EDI = 'PG 63, 184–189 (Hom. 27 sobre Hebreus; o PDF traz as colunas «63.NNN», aqui [PG 63, N])'
F_HEB = {
    6: ('Πίστει τὰ τείχη Ἱεριχὼ ἔπεσε, κυκλωθέντα ἐπὶ ἑπτὰ ἡμέρας. Οὐ γὰρ δὴ σαλπίγγων', 'ἀλλ' + "'" + ' ἡ πίστις πάντα δύναται.', 'Hb 11,30 (os muros de Jericó caíram pela fé)', 'Js 6'),
    2: ('Πίστει Ῥαὰβ ἡ πόρνη οὐ συναπώλετο τοῖς ἀπειθήσασιν, δεξαμένη κατασκόπους', "ἀλλ' ἀμφότερα ποιεῖ.", 'Hb 11,31 (Raab, a prostituta)', 'Js 2'),
    10: ('Ἐννόησον ὅσον ἐστὶν ὁ δίκαιος. Εἶπεν Ἰησοῦς ὁ τοῦ Ναυῆ', 'ἐὰν ἐθέλωμεν.', 'Hb 11,38 (o mundo não era digno deles): o «Pare, ó sol» de Josué, o nome de Jesus como figura', 'Js 10'),
}
# a frase de Raab da hom. 27 tem variantes («ἀπειθήσασι», «τὰς κατασκόπους»): achar pela primeira ocorrência do corpo (depois do índice do começo da homilia)
i27 = Ht.index('ΟΜΙΛΙΑ ΚΖʹ.')
cortes = {}
for cap, (ini, fim, ref, rot) in F_HEB.items():
    pos = Ht.find(unicodedata.normalize('NFC', ini), i27 if cap != 2 else Ht.index('Οὐκοῦν καὶ ἐνταῦθα παρὰ προσδοκίαν', i27))
    if pos < 0 and cap == 2:
        pos = Ht.index('Πίστει Ῥαὰβ ἡ πόρνη οὐ συναπώλετο τοῖς ἀπειθήσασι, δεξαμένη κατασκόπους', i27 + 3000)
    assert pos >= 0, cap
    end = Ht.index(unicodedata.normalize('NFC', fim), pos) + len(fim)
    cortes[cap] = (ref, Ht[pos:end])
# Js 6 e Js 10 pedem as colunas: pegar as marcas «63.N» dentro do trecho e a última antes dele
for cap, (ref, txt) in cortes.items():
    ant = re.findall(r'\b63\.(\d{2,4})\b', Ht[:Ht.index(txt[:60])])
    col0 = ant[-1] if ant else '184'
    corpo = f'[PG 63, {col0}] ' + pg(txt, 63)
    campos = {
        'Autor': 'São João Crisóstomo (c. 349–407)',
        'Obra': 'In epistulam ad Hebraeos, homilia 27',
        'Passagem': f'Js {cap}; {ref}',
        'Edição': EDI,
        'Fonte': U_HEB,
        'Cobre': 'só o trecho da homilia que comenta este episódio de Josué (corte por frase inicial e final; a homilia é bem mais longa)',
        'Oriental': 'sim',
        'Língua': 'grc',
    }
    C.gravar(cap, 'crisostomo-hebreus-hom27-josue', 'São João Crisóstomo, Homilia 27 sobre Hebreus (episódio de Josué)', campos,
             f'**[Crisóstomo, In Hebraeos hom. 27: {ref}]**\n\n' + corpo,
             'Corte do PDF da «Ψηφιακή Πατρολογία» (PG 63). Crisóstomo cita Hb 11,30-31 e comenta em seguida; a passagem de Js 10 é a lição sobre o «Στήτω ὁ ἥλιος» '
             '(hom. 27, §§ 3–4). Hom. 26 (PG 63, 180) só cita «Raab» numa lista.')
    print(f'Js {cap}: Hebreus hom. 27, {len(corpo)} car.')
C.pista(2, 'js-grc-pistas', 'Crisóstomo, In Hebraeos hom. 26, PG 63, 180: Raab citada de passagem entre «mulheres de baixa condição» (Hb 11,31); o comentário está na hom. 27 (corte em crisostomo-hebreus-hom27-josue.md).')
C.pista(2, 'js-grc-pistas', 'Crisóstomo, In Matthaeum hom. 3 (PG 57; Raab e Rute na genealogia, Mt 1,5): não conferido; ver o arquivo In Matthaeum.pdf no khazarzar (grande).')

# --- In Jordanem fluvium (atribuição duvidosa)
J = grc('cris-jord.pdf')
J = re.sub(r'\n\d{1,2}\n', '\n', J)
J = J.split('\n', 2)[2]
Jt = pg(re.sub(r'[ \t]*\n[ \t]*', ' ', J), 61).strip()
campos = {
    'Autor': 'pseudo-Crisóstomo (atribuição duvidosa; PG 61, entre os spuria)',
    'Obra': 'In Jordanem fluvium (Εἰς τὸν Ἰορδάνην ποταμόν)',
    'Passagem': 'Js 3; a travessia do Jordão por Josué com a arca (e Js 4,1-9: as doze pedras), lida como figura do batismo de Cristo',
    'Edição': 'PG 61, 725– (marcas «[PG 61, N]» no texto; o PDF não diz onde acaba)',
    'Fonte': U_JOR,
    'Cobre': 'a homilia inteira (9 KB); as menções a Josué estão no primeiro terço',
    'Oriental': 'sim',
    'Língua': 'grc',
}
C.gravar(3, 'pseudo-crisostomo-in-jordanem-js', 'pseudo-Crisóstomo, In Jordanem fluvium', campos,
         '**[pseudo-Crisóstomo, In Jordanem fluvium]**\n\n' + Jt,
         'Homilia da Teofania de atribuição duvidosa (nos spuria de Crisóstomo): usar só como testemunho patrístico anônimo/«atribuído». O texto cita Js 3,13-17 (a arca, o Jordão «voltou para trás») com o Sl 113,5.',
         uso='só pista (atribuição duvidosa; confirmar antes de citar)')
C.pista(4, 'js-grc-pistas', 'pseudo-Crisóstomo, In Jordanem fluvium (PG 61, 725 ss.): menciona de passagem Js 4,8-9 («doze pedras»); texto inteiro em josue/003/base/pseudo-crisostomo-in-jordanem-js.md.')
C.ausente(1, 'js-grc-pistas', 'Gregório de Nissa, Vida de Moisés (PG 44, 297–430), In diem luminum e as homilias da Teofania de Crisóstomo: sem passagem sobre Josué (conferido por palavras-chave: nenhuma ocorrência de «Ναυῆ»; só a arca de Moisés).')
for c in C.CAPS:
    if c not in (2, 6, 10):
        C.ausente(c, 'js-grc-pistas', 'Crisóstomo (In Hebraeos hom. 26–27) e Gregório de Nissa: nada sobre este capítulo.' if c not in (3, 4) else 'Crisóstomo (In Hebraeos) e Gregório de Nissa: nada sobre este capítulo (ver a pista do pseudo-Crisóstomo, In Jordanem).')
print('Jordanem:', len(Jt))
for n in ('cris-heb.pdf', 'cris-jord.pdf'):
    C.apagar(n)
C.gravar_extras('js-grc-pistas')
C.finalizar()
