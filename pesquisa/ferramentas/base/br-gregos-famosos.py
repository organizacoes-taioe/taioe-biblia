"""Versículos muito citados que a varredura por 4-gramas perde (a citação dos Padres difere de Rahlfs): Br 3,38 («foi visto sobre a
terra e conviveu com os homens»), Lm 4,20 («o sopro diante de nossa face, o ungido do Senhor») e Lm 1,12. Só as obras ainda sem trecho
nesse capítulo. Uso: python3 -I -X utf8 pesquisa/ferramentas/base/br-gregos-famosos.py (grava nos dois livros)."""
import glob, importlib, os, re, sys, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
H = importlib.import_module('lm-gregos-comum')
AQUI = os.path.dirname(os.path.abspath(__file__))
ALVOS = [('br', 3, '3,38 (vv. 36–38)', r'συνανεστραφη', 'Br 3,38', 12), ('lm', 4, '4,20', r'πνευμα (προ )?προσωπου', 'Lm 4,20', 8),
         ('lm', 1, '1,12', r'παντεσ οι παραπορευομενοι οδον', 'Lm 1,12', 8)]
for k, cap, v, rx, rot, teto in ALVOS:
    C, G = H.livro(k)
    ns = {'__file__': os.path.join(AQUI, f'{k}-gregos-citacoes.py'), '__name__': 'q'}
    src = C.ler(ns['__file__'])
    exec(src[:src.index("if sys.argv[1] == 'gravar':")], ns)
    usados = set()
    for f in glob.glob(os.path.join(C.JOS, f'{cap:03d}', 'base', '*-passagens.md')):
        usados |= set(re.findall(r'arquivo ([^\]]+)\]', C.ler(f)))
    por, vistos = {}, set()
    for nome, q in sorted(ns['arquivos']().items()):
        if nome in usados:
            continue
        if not re.search(rx, ' '.join(G.norm(C.ler(q)))):
            continue
        t = unicodedata.normalize('NFC', ' '.join(G.do_cache(os.path.relpath(q, os.path.join(C.RAIZ, 'cache')))))
        n = ''.join((C.sem_acento(ch) or ' ')[0].lower() for ch in t).replace('ς', 'σ')
        n = re.sub(r'[^α-ω]', ' ', n)
        m = re.search(rx.replace(' ', r'\s+').replace(r'(προ\s+)?', r'(?:προ\s+)?'), n)
        if not m:
            continue
        i, j = ns['jan'](t, m.start(), m.end(), 500)[:2]
        chave = ''.join(G.norm(t[max(0, m.start() - 200):m.end() + 100]))
        if chave in vistos:
            continue
        vistos.add(chave)
        aut, slug = ns['autor_de'](nome)
        if slug in ('a-conferir', 'evagrio', 'malalas', 'cronica-pascal', 'sincelo'):
            C.pista(cap, 'gregos-famosos', f'{aut}: cita {rot} em {nome} (não cortado).')
            continue
        por.setdefault((slug, aut), []).append(f'**[arquivo {nome}]**\n\n[…] {t[i:j].strip()} […]')
    n_arq = 0
    for (slug, aut), bl in sorted(por.items()):
        if len(bl) > teto:
            C.pista(cap, 'gregos-famosos', f'{aut}: mais {len(bl) - teto} obra(s) citam {rot} (fora do teto).')
        C.gravar(cap, f'{slug}-versiculo', f'{aut}: trechos que citam {rot}',
                 H.campos(aut, 'passagens de várias obras (ver cada bloco)', k, v, 'PG e afins (colunas a conferir; alguns textos em edição moderna: citação curta)',
                          'https://khazarzar.skeptik.net/pgm/PG_Migne/ (o nome do arquivo está em cada bloco)', 'só o trecho que cita o versículo, um por obra'),
                 '\n\n'.join(bl[:teto]), 'Achado pelas palavras próprias do versículo; contexto e autoria não conferidos. O mesmo autor pode ter outros trechos em *-passagens.md.')
        n_arq += 1
    C.gravar_extras('gregos-famosos')
    C.finalizar()
    H.registrar(f'br-gregos-famosos.py ({rot})', f'Citações de {rot}', k, [cap] if n_arq else [], n_arq)
    print(rot, n_arq, sum(map(len, por.values())))
