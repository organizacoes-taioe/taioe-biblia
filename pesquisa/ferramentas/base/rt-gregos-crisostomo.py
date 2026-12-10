"""São João Crisóstomo, passagens sobre Rute (Rt 1–4), por capítulo de Rute (NV).

    python3 -I -X utf8 pesquisa/ferramentas/base/rt-gregos-crisostomo.py

Fontes (khazarzar, «Ψηφιακή Πατρολογία»; textos .txt extraídos em outros cadeados e copiados: cache/rute/cris-mt.txt = In Matthaeum, 4,4 MB, de
/home/geremias/.cache/taioe-cont-ex6-10/gregos/crisos/In_Matthaeum.txt; os demais textos de Crisóstomo (399 obras) foram varridos lá por «Ῥούθ», «Βοὸζ», «Νοεμίν»,
«Ὠβήδ»…). Achados:
- In Matthaeum, hom. 1 (PG 57, 21–22): por que Mateus põe na genealogia só Tamar, Raab, Rute e a mulher de Urias → Rt 4 (Rt 4,13-22; Mt 1,5).
- In Matthaeum, hom. 3 (PG 57, 35–37): Tamar e Farés; «por isso também menciona Rute e Raab»; Rute, estrangeira e pobre, que deixou pai e casa, e Booz que não a desprezou
  (Rt 1,16; 2,10-12; 4,13), figura de Cristo e da Igreja; Rute mãe de reis → Rt 1, 2 e 4 (peça única, entra inteira nos três; cortar à mão).
- In Matthaeum, hom. 70 (PG 58, 655 ss.), sobre Mt 22,23-28 (os sete irmãos): o levirato; «Rute, a moabita, foi dada a um parente mais distante» → Rt 3 e 4.
- (Pseudo-)Crisóstomo, Synopsis scripturae sacrae (PG 56, 313–386; espúria, autor desconhecido): resumo de Rute («Σύνοψις τῆς Ῥούθ») e lugar de Rute na ordem
  dos livros → Rt 1–4 (curto).
- (Pseudo-)Crisóstomo, In Psalmos 101–107 [Sp.], Sl 107(108),8: menção de Rute («Moab, caldeira da minha esperança»; leitura de «um hebreu») → só pista (Rt 1).
Sem Rute: as outras 396 obras do cache de Crisóstomo (inclusive In Hebraeos, In Genesim, In Acta, De Anna, De Davide et Saule, Adversus Judaeos).
Os cortes são por âncora de texto (a primeira e a última frase estão no código), aproximados.
"""
import os, re, sys, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _rute_comum as C

CR = '/home/geremias/.cache/taioe-cont-ex6-10/gregos/crisos/'
MT = C.caminho('cris-mt.txt')
if not os.path.exists(MT):
    import shutil
    shutil.copy(CR + 'In_Matthaeum.txt', MT)
RODAPE = re.compile(r'^(Ερευνητικό έργο|Εργαστήριο|Χρηµατοδότηση|Χρηματοδότηση|Πανεπιστήµιο|Επιτρέπεται)')


def linhas(nome):
    out = []
    for l in C.ler(nome if os.path.isabs(nome) else C.caminho(nome)).split('\n'):
        s = l.strip()
        if not s or RODAPE.match(s) or re.fullmatch(r'\d{1,3}', s):
            continue
        out.append(unicodedata.normalize('NFC', s.replace('∆', 'Δ').replace('µ', 'μ')))
    return ' '.join(out)


def corta(t, ini, fim, extra=0):
    a = t.index(unicodedata.normalize('NFC', ini))
    b = t.index(unicodedata.normalize('NFC', fim), a) + len(fim) + extra
    return t[a:b].strip()


M = linhas(MT)
# hom. 1: das mulheres da genealogia
h1 = corta(M, 'Μετὰ τούτων ἄξιον κἀκεῖνο ζητῆσαι, τί δήποτε διὰ τῶν ἀνδρῶν', 'Εἴδετε πόσης ἡμῖν δεῖ προσοχῆς ἐν τοῖς προοιμίοις εὐθέως.')
# hom. 3: a Rute e Raab, a Igreja que deixa os costumes paternos
a = M.index('Ὁρᾷς ὡς οὐκ ὀλίγων οὐδὲ μικρῶν')
b = M.index('τήν τε γενεαλογίαν συνέθηκε', a)
b = M.index('.', b) + 1
h3 = M[a:b].strip()
# hom. 70: o levirato
h70 = corta(M, 'Εἰ γὰρ καὶ ἀπὸ κακουργίας προσῆλθον', 'κλέψαι σπέρμα κατηναγκάζετο.')
for nome, tx in (('hom1', h1), ('hom3', h3), ('hom70', h70)):
    print(nome, len(tx), 'LXX', sorted(C.pontuar(tx).items(), key=lambda x: -x[1])[:3])

SY = linhas(CR + 'Synopsis_scripturae_sacrae.txt')
a = SY.index('Σύνοψις τῆς Ῥούθ.')
b = SY.index('Σύνοψις τοῦ Τετραβασιλείου', a)
sr = SY[a:b].strip()
a = SY.index('Εἶτα Ῥοὺθ, βιβλίον βραχὺ')
sr0 = SY[a:a + 220].strip()
sr0 = re.sub(r'\s*Μετ\' ?56\.\d+.*$', '', sr0)

CAMPOS = {'Oriental': 'sim', 'Língua': 'grc'}
URLMT = C.khazarzar_url('John Chrysostom_PG 47-64', 'In Matthaeum.pdf')
URLSY = C.khazarzar_url('John Chrysostom_PG 47-64', 'Synopsis scripturae sacrae.pdf')
nota_mt = ('Texto grego da «Ψηφιακή Πατρολογία» (Univ. do Egeu; uso livre com a fonte). Números como «57.22» no texto são coluna da PG. Corte por âncora de texto: '
           'conferir as pontas na obra.')
por = {1: [], 2: [], 3: [], 4: []}
por[4].append(('hom1', 'In Matthaeum, hom. 1 (PG 57, 21–22): por que Mateus nomeia só Tamar, Raab, Rute e a de Urias', 'Rt 4,13-22 (Rute na genealogia, Mt 1,5)',
               'PG 57, 21–22 (hom. 1, §§ 6–7)', h1))
for c, ass in ((1, 'Rt 1,16 e 2,11 (Rute deixa pai, pátria e parentes; «como a Igreja»)'), (2, 'Rt 2,10-12 (Booz vê a estrangeira pobre e não a despreza)'),
               (4, 'Rt 4,13-17 (Rute, mãe de reis; Booz e Cristo)')):
    por[c].append(('hom3', 'In Matthaeum, hom. 3 (PG 57, 35–37): Rute e Raab; a Igreja de entre os gentios', ass, 'PG 57, 35–37 (hom. 3, §§ 3–4)', h3))
for c, ass in ((3, 'Rt 3 e 4,1-12 (o levirato; Rute entregue a um parente mais distante)'), (4, 'Rt 4,1-12 (o levirato)')):
    por[c].append(('hom70', 'In Matthaeum, hom. 70 (Mt 22,23-28): os sete irmãos e o levirato', ass, 'PG 58, 655 ss. (hom. 70)', h70))

n_arq = 0
for cap in C.CAPS:
    ps = por[cap]
    if ps:
        corpo = '\n\n'.join(f'**[Crisóstomo, {t}]**\n\n{tx}' for k, t, ass, ed, tx in ps)
        campos = dict(CAMPOS, Autor='São João Crisóstomo (c. 349–407)', Obra='Homiliae in Matthaeum', Passagem=f'Rt {cap}; ' + '; '.join(f'{ass} ({k})' for k, t, ass, ed, tx in ps),
                      Edição='; '.join(sorted({ed for *_, ed, tx in ps})), Fonte=URLMT,
                      Cobre='só os parágrafos que tratam de Rute (corte por âncora, aproximado)' + ('; a hom. 3 entra inteira em Rt 1, 2 e 4' if any(k == 'hom3' for k, *_ in ps) else ''))
        C.gravar(cap, 'crisostomo-in-matthaeum-rute', 'São João Crisóstomo, Homiliae in Matthaeum (passagens sobre Rute)', campos, corpo, nota_mt)
        n_arq += 1
    # pseudo
    campos = dict(CAMPOS, Autor='(Pseudo-)Crisóstomo (anônimo grego, atribuído a São João Crisóstomo)', Obra='Synopsis scripturae sacrae',
                  Passagem=f'Rt 1–4 (resumo do livro de Rute)', Edição='PG 56, 313–386 (o resumo de Rute, c. 341)', Fonte=URLSY,
                  Cobre='o resumo de Rute inteiro («Σύνοψις τῆς Ῥούθ», 8 linhas) e, no capítulo 1, a frase da lista dos livros')
    corpo = '**[Pseudo-Crisóstomo, Synopsis, Σύνοψις τῆς Ῥούθ]**\n\n' + sr
    if cap == 1:
        corpo += '\n\n**[Pseudo-Crisóstomo, Synopsis, o lugar de Rute na ordem dos livros]**\n\n' + sr0
    C.gravar(cap, 'pseudo-crisostomo-synopsis-rute', 'Pseudo-Crisóstomo, Synopsis scripturae sacrae (resumo de Rute)', campos, corpo,
             'Obra espúria (autor desconhecido, depois de Crisóstomo): vale como testemunho grego da leitura de Rute; só um resumo, cobre o livro todo (o mesmo texto vai a Rt 1–4). Números «56.341» etc. são colunas da PG.')
    n_arq += 1
C.pista(1, 'gregos-crisostomo', '(Pseudo-)Crisóstomo, In Psalmos 101–107 [Sp.], Sl 107(108),8 «Moab, caldeira da minha esperança»: menciona a moabita Rute, de quem vem Davi e Cristo '
        '(leitura que o autor ouviu de «um hebreu»); PG 55, ~c. 636 ss. Texto: khazarzar «John Chrysostom_PG 47-64/In Psalmos 101_107.pdf» (espúrio).')
for cap in C.CAPS:
    C.ausente(cap, 'gregos-crisostomo', 'Crisóstomo: nada mais sobre Rute nas 399 obras do cache (varredura por Ῥούθ, Βοὸζ, Νοεμίν, Ὠβήδ): só In Matthaeum e a Synopsis espúria; sem homilia própria sobre Rute.')
print(n_arq, 'arquivos')
C.gravar_extras('gregos-crisostomo')
C.finalizar()
