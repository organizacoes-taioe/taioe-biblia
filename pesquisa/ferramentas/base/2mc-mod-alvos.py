"""Passagens dirigidas de II Macabeus em Agostinho, Ambrósio, Cipriano e Gaudêncio (PL e CSEL, Corpus Corporum em cache). Grupo `mod-alvos`.

    python3 -I -X utf8 pesquisa/ferramentas/base/2mc-mod-alvos.py

Ao contrário de 2mc-mod-agostinho.py etc. (que varrem a obra inteira por palavra-chave), aqui o trecho é conhecido (sermões sobre os Macabeus, De cura pro mortuis 1, 3,
Contra Gaudentium I, 31, Ep. 204, Enchiridion 110, De civitate Dei XVIII, 36 e 45, De Iacob II, 10–12, De officiis I, 41, Cipriano Ad Fortunatum 11, Gaudêncio sermão 15)
e é cortado do cabeçalho (SERMO, CAPUT, número) ao seguinte: corte EXATO, quando o marcador foi achado. Cada obra, um arquivo `<autor>-<obra>.md` no capítulo de 2 Mc que ela trata.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2macabeus_comum as C
import _2macabeus_mod_passagens as P

G = 'mod-alvos'
# (cap, arquivo, idno, vol, autor, obra, passagem, [inicio], fim, nota)
#  inicio: regex da linha de começo (primeira ocorrência depois de `apos`); fim: regex da linha que fecha (primeira depois do início) ou None = até `max` linhas
ALVOS = [
    (7, 'agostinho-sermoes-300-301', 7333, 38, 'Santo Agostinho (354–430)', 'Sermones de Sanctis, 300 e 301 (na solenidade dos Macabeus)', 'Sermões 300 e 301, os sete irmãos e a mãe (2 Mc 7); o 302 de Migne é sobre S. Lourenço',
     r'SERMO CCC\.', r'SERMO CCCII\.', 'Os sermões 300 e 301 são inteiros, do título ao seguinte. O sermão 302 da edição de Migne é de São Lourenço (não de 2 Mc); há ainda o 301A (Denis) fora da PL.'),
    (12, 'agostinho-de-cura-pro-mortuis-1', 7397, 40, 'Santo Agostinho (354–430)', 'De cura pro mortuis gerenda, cap. 1 (§1–3)', 'cap. 1 inteiro, com § 3: «In Machabaeorum libris legimus oblatum pro mortuis sacrificium» (2 Mc 12,43-46)',
     r'CAPUT PRIMUM\.', r'CAPUT II\.', 'O § 3 é a citação de 2 Mc 12,43-46 contra a ideia de que o enterro junto a um santo só aproveita ao morto; o resto do capítulo é a pergunta de Paulino.'),
    (14, 'agostinho-contra-gaudentium-i-31', 7458, 43, 'Santo Agostinho (354–430)', 'Contra Gaudentium Donatistarum episcopum, livro I, cap. 31–32 (§36–41)', 'Razias (2 Mc 14,37-46) e o cânon dos Macabeus (I, 31, §36–40)',
     r'CAPUT XXXI\.', r'CAPUT XXXIII\.', 'Agostinho responde aos donatistas que se matavam citando Razias: ele é louvado, mas não imitável; diz que a Igreja recebe os livros dos Macabeus por causa dos mártires.'),
    (14, 'agostinho-epistola-204', 14954, 'CSEL 57', 'Santo Agostinho (354–430)', 'Epistola 204, a Dulcício', 'Ep. 204 inteira: o suicídio e o caso de Razias (2 Mc 14,37-46)',
     r'CCIV\. DOMINO EXIMIO', r'CCV\. DILECTISSIMO', 'Carta a Dulcício sobre os donatistas e o suicídio (Razias); texto de edição crítica (CSEL).'),
    (12, 'agostinho-enchiridion-110', 7406, 40, 'Santo Agostinho (354–430)', 'Enchiridion de fide, spe et caritate, cap. 109–110', 'cap. 109–110: as almas dos mortos e o sacrifício do altar e as esmolas por eles (cf. 2 Mc 12,43-46)',
     r'CAPUT CIX\.', r'CAPUT CXI\.', 'O Enchiridion 110 não cita 2 Mc pelo nome nesta edição; é a doutrina dos sufrágios que ele apoia em 12,43-46 (conferir).'),
    (7, 'agostinho-de-civitate-dei-xviii-36', 21364, 41, 'Santo Agostinho (354–430)', 'De civitate Dei XVIII, 36 («De Esdra et libris Machabaeorum»)', 'XVIII, 36 (Esdras e os livros dos Macabeus: o cânon e os mártires, 2 Mc 6–7)',
     r'CAPUT XXXVI\.-- De Esdra et libris Machabaeorum', r'CAPUT XXXVII\.', 'Agostinho diz que a Igreja, e não os judeus, recebe os livros dos Macabeus pelos martírios (2 Mc 6–7); XVIII, 45 (o fim dos profetas) está no mesmo arquivo, quando existe.'),
    (6, 'ambrosio-de-iacob-ii-10', 6950, 14, 'Santo Ambrósio (c. 340–397)', 'De Iacob et vita beata, livro II, cap. 10 (Eleazar)', 'II, 10: o velho Eleazar diante de Antíoco (2 Mc 6,18-31)',
     r'CAPUT X\.', r'CAPUT XI\.', None),
    (7, 'ambrosio-de-iacob-ii-11-12', 6950, 14, 'Santo Ambrósio (c. 340–397)', 'De Iacob et vita beata, livro II, cap. 11–12 (os sete irmãos e a mãe)', 'II, 11–12: os sete irmãos Macabeus e a sua mãe (2 Mc 7)',
     r'CAPUT XI\.', None, None),
    (7, 'ambrosio-de-officiis-i-41', 6974, 16, 'Santo Ambrósio (c. 340–397)', 'De officiis ministrorum, livro I, cap. 41', 'I, 41: os sete irmãos e a mãe (2 Mc 7,1ss; notas de Migne «II Machab. VII»), depois da morte de Judas (1 Mc 9: pista)',
     r'CAPUT XLI\.', r'CAPUT XLII\.', 'O começo do cap. 41 é de 1 Mc (Judas, Nicanor e a morte em 1 Mc 9); a partir de «de superbo rege Antiocho Machabaei pueri» trata dos sete irmãos (2 Mc 7). Cortado inteiro.'),
    (7, 'cipriano-ad-fortunatum-11', 14783, 'CSEL 3,1', 'São Cipriano (c. 200–258)', 'Ad Fortunatum (Exhortatio ad martyrium), cap. 11', 'cap. 11: os exemplos de mártires do AT, entre eles os sete irmãos (2 Mc 7) e Eleazar (2 Mc 6,18-31)',
     r'ANTE PRAEDICTVM ESSE QVOD NOS MVNDVS', r'QVAE SPES ET MERCES MANEAT IVSTOS', 'Longa paráfrase de 2 Mc 6–7 (Eleazar e os sete irmãos); vale também para o cap. 6 (Eleazar).'),
    (7, 'gaudencio-sermao-15', 7088, 20, 'São Gaudêncio de Bréscia (†c. 410)', 'Sermones, 15 («Die natali Machabaeorum»)', 'sermão 15 inteiro: no natal dos Macabeus (2 Mc 6–7)',
     r'SERMO XV\. DE DIVERSIS', r'SERMO XVI\. DE DIVERSIS', None),
]
TRILHO = {'cipriano-ad-fortunatum-11': 6}


def achar(L, ini, fim, apos=0):
    a = next((i for i in range(apos, len(L)) if re.search(ini, L[i])), None)
    if a is None:
        return None
    b = None
    if fim:
        b = next((i for i in range(a + 1, len(L)) if re.search(fim, L[i])), None)
    return a, b


def main():
    feitos, falhas = [], []
    por_cap = {}
    for cap, arq, idno, vol, autor, obra, passagem, ini, fim, nota in ALVOS:
        try:
            L = P.garantir(idno)
        except Exception as e:  # noqa
            falhas.append(f'{obra} (idno {idno}): {str(e)[:60]}')
            continue
        if idno == 14954:
            ini2 = ini
        ini2 = ini
        r = achar(L, ini2, fim)
        if r is None:
            falhas.append(f'{obra}: marcador «{ini}» não achado')
            continue
        a, b = r
        if b is None:
            if arq.startswith('ambrosio-de-iacob-ii-11'):
                b = next((i for i in range(a + 1, len(L)) if re.search(r'CAPUT XIII\.|LIBER (?:PRIMUS|TERTIUS)', L[i])), min(len(L), a + 400))
            else:
                b = min(len(L), a + 500)
        if idno == 7333 or idno == 7088 or idno == 21364:
            pass
        corpo = C.cortar(L, a, b)
        extra = ''
        if arq == 'agostinho-de-civitate-dei-xviii-36':
            r2 = achar(L, r'CAPUT XLV\.-- Quod post instaurationem templi', r'CAPUT XLVI\.')
            if r2:
                corpo += '\n\n**[De civitate Dei XVIII, 45]**\n\n' + C.cortar(L, r2[0], r2[1])
                extra = ' e XVIII, 45'
        if arq == 'agostinho-contra-gaudentium-i-31' and False:
            pass
        edic = f'PL {vol}' if isinstance(vol, int) else vol
        if isinstance(vol, int):
            edic = C.edicao_pl(vol, corpo)
        C.gravar(cap, arq, f'{autor.split(" (")[0]}, {obra}',
                 {'Autor': autor, 'Obra': obra, 'Passagem': passagem + extra, 'Edição': edic + (' (Migne; texto do Corpus Corporum)' if isinstance(vol, int) else ' (edição crítica; texto do Corpus Corporum)'),
                  'Fonte': C.cc_url(idno), 'Cobre': 'o trecho inteiro, do título ao seguinte (corte pelo marcador de capítulo ou sermão: exato)',
                  'Oriental': 'não', 'Língua': 'la'}, corpo, nota=nota)
        por_cap.setdefault(cap, []).append(arq)
        feitos.append(arq)
        print(f'2 Mc {cap}: {arq} ({len(corpo) // 1024} KB, linhas {a}-{b})')
        if arq in TRILHO:
            C.pista(TRILHO[arq], G, f'{autor.split(" (")[0]}, {obra}: texto no cap. {cap} ({arq}.md); Eleazar (2 Mc 6,18-31) está nele.')
    C.pista(6, G, 'Ambrósio, De officiis I, 40 (Eleazar, o do elefante, é de 1 Mc 6,43-46, NÃO o velho de 2 Mc 6,18-31) e I, 41 início (Judas, 1 Mc 9): É DE 1 Mc; o I, 41 sobre os sete irmãos está em ambrosio-de-officiis-i-41.md (cap. 7).')
    C.pista(7, G, 'Agostinho, De civitate Dei XVIII, 36 e 45: tratam do cânon (os Macabeus): ver também o cap. 1 (introdução ao livro).')
    C.pista(1, G, 'Agostinho, De civitate Dei XVIII, 36 («De Esdra et libris Machabaeorum») e Contra Gaudentium I, 31: o cânon dos Macabeus; arquivos nos caps. 7 e 14.')
    C.pista(7, G, 'Leão Magno, sermão 84: NÃO é sobre os Macabeus (o 84 de Migne, In octavis apostolorum, e os de nº 82–85 são de Pedro e Paulo e S. Lourenço); em PL 54 há só uma nota de Quesnel dizendo que o «sermo de Machabaeis» atribuído a Leão é de Agostinho (os sermões 300–301). Conferir o que o Gere tinha em mente.')
    for cap in C.CAPS:
        if cap not in por_cap:
            C.ausente(cap, G, 'Passagens dirigidas (sermões 300–301 de Agostinho, De cura pro mortuis, Contra Gaudentium, Ep. 204, Enchiridion 110, Ambrósio, Cipriano, Gaudêncio): nenhuma é deste capítulo.')
    C.gravar_extras(G)
    C.finalizar()
    P.registrar(G, 'Passagens dirigidas (Agostinho, Ambrósio, Cipriano, Gaudêncio)', sorted(por_cap), f'{len(feitos)} arquivos; falhas: ' + ('; '.join(falhas) or 'nenhuma'))
    print(len(feitos), 'arquivos; falhas:', falhas)


if __name__ == '__main__':
    main()
