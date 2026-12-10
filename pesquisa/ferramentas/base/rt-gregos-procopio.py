"""Procópio de Gaza, Commentarii in Octateuchum (PG 87/1): passagens que citam Rute, em outros livros, por capítulo de Rute (NV).

    python3 -I -X utf8 pesquisa/ferramentas/base/rt-gregos-procopio.py

O volume PG 87/1 do archive.org (OCR «patrologiaecurs267unkngoog_djvu.txt», 5 MB; cache: proc_lat_djvu.txt, copiado de cache/juizes) NÃO tem comentário a Rute: depois de
Juízes (fim: «ΕΙΣ ΤΗΝ ΠΡΩΤΗΝ ΤΩΝ ΒΑΣΙΛΕΙΩΝ», linha 66289) vem direto 1 Reis; a catena de Procópio a Rute não foi impressa por Migne. A busca por «Ruth»/«Ῥοὺθ» no volume inteiro
acha quatro lugares (cortes por linha do OCR, aproximados; o OCR intercala o grego e o latim de Clauser e erra letras):
- Gn 11 (genealogia de Sem; «como fez também com Rute», linhas 21888–21908) → Rt 4 (Rt 4,18-22);
- Lv 19,34 («como o natural será o estrangeiro»; «como Rute, honrada por Booz», linhas 45806–45848) → Rt 2 (Rt 2,10-13);
- Dt 23,3-8 (o decreto contra os moabitas «terminou com Rute, mulher moabita», linhas 55432–55452) → Rt 1 e 4 (Rt 1,4; 4,10);
- Dt 25,5-10 (o levirato: Booz «tomando Rute»; a sandália, a porta, linhas 55956–55990) → Rt 4.
Colunas da PG não determinadas (OCR sem numeração segura); Deuteronômio é c. ~950–960.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _rute_comum as C

URL = 'https://archive.org/details/patrologiaecurs267unkngoog'
OCR = 'https://archive.org/download/patrologiaecurs267unkngoog/patrologiaecurs267unkngoog_djvu.txt'
L = C.ler(C.baixar(OCR, 'proc_lat_djvu.txt', minimo=100000)).split('\n')
J = [  # (arquivo-id, caps, obra, passagem, a, b)
    ('gn11', [4], 'Commentarii in Genesin', 'Gn 11,10-26 (a genealogia de Sem, «como também fez com Rute»)', 21888, 21908),
    ('lv19', [2], 'Commentarii in Leviticum', 'Lv 19,34 (o estrangeiro como o natural; «como Rute, honrada por Booz»)', 45806, 45848),
    ('dt23', [1, 4], 'Commentarii in Deuteronomium', 'Dt 23,3-8 (os amonitas e moabitas; «o decreto terminou em Rute, a moabita»)', 55432, 55452),
    ('dt25', [4], 'Commentarii in Deuteronomium', 'Dt 25,5-10 (o levirato; Booz toma Rute; a sandália na porta)', 55956, 55990)]
por = {c: [] for c in C.CAPS}
for k, caps, obra, ass, a, b in J:
    txt = re.sub(r'\n{3,}', '\n\n', '\n'.join(l.rstrip() for l in L[a - 1:b])).strip()
    assert re.search(r'Ruth|Ῥοὺ|Ῥούθ|Βοὺζ|Moabit', txt), (k, txt[:200])
    for c in caps:
        por[c].append((k, obra, ass, txt))
n_arq = 0
for cap in C.CAPS:
    if not por[cap]:
        C.ausente(cap, 'gregos-procopio', 'Procópio de Gaza: não há Commentarii in Ruth em PG 87/1 (de Juízes passa a 1 Reis) e nenhuma menção a este capítulo nos outros livros do volume.')
        continue
    corpo = '\n\n'.join(f'**[Procópio, {o}: {a}]**\n\n{t}' for k, o, a, t in por[cap])
    campos = {
        'Autor': 'Procópio de Gaza (c. 465–528)',
        'Obra': 'Commentarii in Octateuchum (passagens sobre Rute em Gênesis, Levítico e Deuteronômio)',
        'Passagem': f'Rt {cap}; ' + '; '.join(a for k, o, a, t in por[cap]),
        'Edição': 'PG 87/1 (Gênesis, Levítico e Deuteronômio); colunas não determinadas (OCR)',
        'Fonte': URL,
        'Cobre': 'só os parágrafos que citam Rute (corte por linhas do OCR, aproximado), grego e latim de Clauser intercalados',
        'Oriental': 'sim',
        'Língua': 'grc',
    }
    nota = ('OCR do archive.org (' + OCR + '): grego (escólios) e latim (Clauser) intercalados; o latim sai legível, o grego com acentos e letras trocados. Procópio é catena '
            '(Orígenes, Cirilo, Teodoreto, Nissa…): conferir o autor original. Procópio não tem comentário a Rute impresso em Migne; estes são os únicos lugares do volume que a citam.')
    C.gravar(cap, 'procopio-passagens-sobre-rute', 'Procópio de Gaza, Commentarii in Octateuchum (passagens sobre Rute)', campos, corpo, nota)
    n_arq += 1
    print(f'Rt {cap}: {[k for k, *_ in por[cap]]}')
C.pista(1, 'gregos-procopio', 'Catena de Procópio sobre Rute: não impressa por Migne; estaria em manuscritos da catena do Octateuco (a conferir; cf. Nicéforo Teotoques, Leipzig 1772, que vai de Gênesis a Rute).')
print(n_arq, 'arquivos')
C.gravar_extras('gregos-procopio')
C.finalizar()
