"""As sinopses gregas dos Doze: pseudo-Atanásio e pseudo-Crisóstomo, o resumo de cada profeta no cap. 1 do livro.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/dz-gregos-sinopses.py"""
import importlib, os, re, sys, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
G = importlib.import_module('dz-gregos-comum')
C = G.C
NOMES = {'oseias': 'ωση[ε]?', 'joel': 'ιωηλ', 'amos': 'αμως', 'abdias': 'α[β]διου?', 'jonas': 'ιωνας', 'miqueias': 'μιχαιας', 'naum': 'ναουμ',
         'habacuc': 'α[μ]?βακουμ', 'sofonias': 'σοφονιας', 'ageu': 'αγγαιος', 'zacarias': 'ζαχαριας', 'malaquias': 'μαλαχιας'}


def sem(s):  # sem acentos, mesmo comprimento
    return ''.join(unicodedata.normalize('NFD', ch)[0] for ch in s).lower()


def fatiar(rel, a0, b0, rx):
    L = [l.replace('\f', '') for l in C.ler(os.path.join(C.RAIZ, 'cache', rel)).split('\n')[a0 - 1:b0]
         if l.strip() and not l.strip().startswith(C.RODAPE_KH) and not re.fullmatch(r'\s*\d{1,4}\s*', l)]
    t = unicodedata.normalize('NFC', '\n'.join(L)).replace('∆', 'Δ')
    s = sem(t)
    pos = {}
    for p, n in NOMES.items():
        m = re.search(rx % n, s)
        if m:
            pos[p] = m.start(1)
    return t, pos


res = []
for rel, a, b, rx, autor, obra, arq, ed, pasta in (
        ('cantico/ath-synopsis.pdf.txt', 1476, 1559, r'(?:^|[\s.»])(%s)\b[^,.]{0,25}, ?[α-ιϛς]{0,2}\s?\S\.', 'Pseudo-Atanásio (séc. V–VI?)', 'Pseudo-Atanásio', 'ps-atanasio-sinopse', 'PG 28, 283–438', 'Athanasius the Great of Alexandria_ PG 25-28'),
        ('sabedoria/crys-synopsis.pdf.txt', 2944, 3027, r'(?:^|[\s.])(%s)\.\s', 'Pseudo-Crisóstomo (séc. VI?)', 'Pseudo-Crisóstomo', 'ps-crisostomo-sinopse', 'PG 56 (colunas a conferir)', 'John Chrysostom_PG 47-64')):
    t, pos = fatiar(rel, a, b, rx)
    ordem = sorted(pos, key=pos.get)
    feitos = []
    for k, p in enumerate(ordem):
        seg = t[pos[p]:pos[ordem[k + 1]] if k + 1 < len(ordem) else len(t)].strip()
        G.gravar(p, 1, arq, f'{obra}, Synopsis scripturae sacrae ({G.NOME[p]})',
                 G.campos(autor, 'Synopsis scripturae sacrae', f'{G.SIGLA[p]} (o livro inteiro)', ed, G.fonte(pasta, 'Synopsis scripturae sacrae.pdf'), 'o resumo do livro'),
                 seg, 'Resumo do livro inteiro; vai no cap. 1. Se o profeta seguinte não tem título próprio no texto, o resumo dele vem junto.')
        feitos.append((p, 1))
    falta = [G.SIGLA[p] for p in G.ORDEM if p not in pos]
    print(obra, len(feitos), falta)
    res.append((obra, feitos, falta))
G.finalizar()
for obra, f, falta in res:
    G.registrar(f'dz-gregos-sinopses.py ({obra})', f'Sinopse {obra}', f, len(f), f'sem título próprio: {falta}' if falta else '')
