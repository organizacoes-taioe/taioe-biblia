"""Alusões curtas que a varredura por 4-gramas não apanha (a porta fechada, Ez 44,2; o sinal na fronte, 9,4; «não quero a morte», 33,11;
a água pura, 36,25; o livro comido, 3,1-3; os ossos, 37; o rio do templo, 47): busca por frase nos textos gregos do cache.
Só entra o autor que ainda não tem passagem no capítulo. Uso: python3 -I -X utf8 pesquisa/ferramentas/base/ez-gregos-alusoes.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _ezequiel_comum as C
G = importlib.import_module('ez-gregos-comum')
Z = importlib.import_module('ez-gregos-citacoes')  # tabela de autores e lista de arquivos

PAD = {44: [r'πυλ\w+ (\w+ ){0,4}κεκλεισμεν\w+', r'κεκλεισμεν\w+ (\w+ ){0,3}πυλ'],
       9: [r'σημειον (\w+ ){0,3}(επι τα μετωπα|εις τα μετωπα)', r'(ιεζεκιηλ) (\w+ ){0,12}μετωπ\w+'],
       33: [r'ου βουλομαι τον θανατον του (αμαρτωλου|ασεβους)'],
       36: [r'ρανω εφ υμας (\w+ )?υδωρ καθαρον', r'καρδιαν (την )?λιθινην'],
       3: [r'(ιεζεκιηλ) (\w+ ){0,12}κεφαλιδ\w+'],
       37: [r'οστα (\w+ )?(τα )?ξηρα (\w+ ){0,4}ακουσατε', r'(ιεζεκιηλ) (\w+ ){0,10}οστ(α|εων)\b'],
       47: [r'(ιεζεκιηλ) (\w+ ){0,15}ποταμ\w+ (\w+ ){0,10}ναου']}
rx = {c: re.compile('|'.join(f'(?:{p})' for p in ps)) for c, ps in PAD.items()}
if __name__ == '__main__':
    por = {}
    for nome, q in sorted(Z.arquivos().items()):
        rel = os.path.relpath(q, os.path.join(C.RAIZ, 'cache'))
        bruto = C.ler(q)
        if not re.search('πυλ|πύλ|μετω|μέτω|βούλομαι|βουλομαι|ῥανῶ|λιθίν|Ἰεζεκι', bruto):
            continue
        t = ' '.join(G.do_cache(rel))
        P = G.palavras(t)
        s = ' '.join(p for p, _ in P)
        off, n = [], 0
        for p, _ in P:
            off.append(n)
            n += len(p) + 1
        import bisect
        titulo = bruto.split('\n', 1)[0].strip() or nome
        aut, slug = Z.autor_de(nome)
        for c, r in rx.items():
            ult = -10 ** 9
            for m in r.finditer(s):
                i = P[bisect.bisect_right(off, m.start()) - 1][1]
                if i - ult < 1500:
                    continue
                if c == 44 and not re.search('ιεζεκ|παρθεν|θεοτοκ|μαρια', ' '.join(G.norm(t[max(0, i - 800):i + 800]))):
                    continue
                ult = i
                cols = [x.group(0) for x in re.finditer(r'(?<![\d.])(\d{2,3})\.(\d{2,4})(?![\d.])', t[max(0, i - 20000):i])]
                por.setdefault((c, slug, aut), []).append(f'**[{titulo}, ~col. {cols[-1] if cols else "?"} da PG; arquivo {nome}]**\n\n[…] {t[max(0, i - 500):i + 600].strip()} […]')
    import glob
    for q in glob.glob(os.path.join(C.JOS, '*', 'base', '*-alusoes.md')):
        if 'por pesquisa/ferramentas/base/ez-gregos-alusoes.py' in C.ler(q):
            os.remove(q)
    n, caps = 0, set()
    for (c, slug, aut), bl in sorted(por.items()):
        if slug in ('evagrio', 'a-conferir', 'malalas', 'cronica-pascal', 'sincelo'):
            C.pista(c, 'gregos-alusoes', f'{aut}: alude a Ez {c} ({len(bl)} lugar(es); não cortado).')
            continue
        if os.path.exists(os.path.join(C.pasta_base(c), f'{slug}-passagens.md')):
            continue
        if len(bl) > 6:
            C.pista(c, 'gregos-alusoes', f'{aut}: mais {len(bl) - 6} alusão(ões) a Ez {c}, fora do teto.')
        C.gravar(c, f'{slug}-alusoes', f'{aut}: alusões a Ez {c}',
                 G.campos(aut, 'alusões em várias obras (ver cada bloco)', f'Ez {c}', 'PG e afins (alguns em edição moderna: citação curta); colunas a conferir',
                          'https://khazarzar.skeptik.net/pgm/PG_Migne/ (PDFs já no cache; cada bloco traz o arquivo)', 'o trecho em torno da alusão'),
                 '\n\n'.join(bl[:6]), 'Achado por busca de frase; conferir se de fato comenta o versículo. Passagens do mesmo autor nos capítulos sem arquivo de citação longa.')
        n += 1
        caps.add(c)
    C.gravar_extras('gregos-alusoes')
    G.registrar('ez-gregos-alusoes.py', 'Alusões curtas (44,2; 9,4; 33,11; 36; 3; 37; 47)', caps, n)
    print(n, sorted(caps))
