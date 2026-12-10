"""Tomás de Aquino, *Suma teológica*: o que cita Rute. Grupo `modernos-suma`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/rt-mod-suma.py

Fonte: Corpus Thomisticum (https://www.corpusthomisticum.org/sthNNNN.html; Suma em latim, cache em cache/rute/modernos/santos/, copiado do cache do Juízes).
Cada peça (objeção, sed contra, corpo, resposta) tem rótulo «III q. 31 a. 3 ad 3». Procura «Ruth N» e os nomes (Ruth, Noemi, Booz, Orpha) em TODA a Suma;
as peças vão por capítulo em `tomas-suma-pecas-que-citam-rute.md` (latim; texto do Corpus Thomisticum: conferir direitos antes do site).
"""
import html, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _rute_comum as C

G = 'modernos-suma'
URL = 'https://www.corpusthomisticum.org/{}.html'
PECA = re.compile(r'<P TITLE="([^"]+)"><A NAME="(\d+)"><SPAN CLASS="ref">\[\d+\][^<]*</SPAN></A>(.*?)</P>', re.S)
REF = re.compile(r'\bRuth\.?\s+([IVXL]+)\b(?:\s*,\s*(\d+))?')
NOMES = [(1, r'\bNoemi\b|\bOrpha\b|\bElimelech'), (4, r'\bBooz\b|\bBoos\b'), (1, r'\bRuth\b(?!\.?\s+[IVXL]+\b)')]


def paginas():
    p = C.baixar('https://www.corpusthomisticum.org/iopera.html', 'modernos/santos/iopera.html', minimo=1000)
    pg = sorted(set(re.findall(r'sth(\d{4})\.html', C.ler(p, 'utf-8'))))
    return [x for x in pg if not x.endswith('000')]


def texto(h):
    h = re.sub(r'<[^>]+>', '', h)
    return re.sub(r'\s+', ' ', html.unescape(h)).strip()


def pecas():
    out = []
    for pg in paginas():
        try:
            p = C.baixar(URL.format('sth' + pg), f'modernos/santos/sth{pg}.html', minimo=5000)
        except Exception as e:  # noqa
            print('  falhou sth' + pg, e)
            continue
        h = C.ler(p, 'utf-8')
        for m in PECA.finditer(h):
            t = texto(m.group(3))
            ref, nom = [], []
            for mm in REF.finditer(t):
                c = C.romano(mm.group(1))
                if 1 <= c <= 4 and c not in ref:
                    ref.append(c)
            for c, rx in NOMES:
                if re.search(rx, t) and c not in nom and c not in ref:
                    nom.append(c)
            if ref or nom:
                out.append((m.group(1).strip(), pg, t, ref, nom))
    return out


def rot_sort(r):
    m = re.match(r'(\S+) q\. (\d+)(?: a\. (\d+))?', r)
    return ({'I': 1, 'I-II': 2, 'II-II': 3, 'III': 4}.get(m.group(1), 9), int(m.group(2)), int(m.group(3) or 0)) if m else (9, 0, 0)


def main():
    ps = pecas()
    print(len(ps), 'peças citam Rute (referência ou nome)')
    por_cap = {c: [] for c in C.CAPS}
    for rot, pg, t, ref, nom in ps:
        for c in ref:
            por_cap[c].append((rot, pg, t))
        for c in nom:
            if c == 1 and re.search(r'Booz|Boos|Obed|Bethsabee|Rahab|Thamar|Salmon', t):
                c = 4  # Rute na genealogia de Cristo (Mt 1,5): vai ao capítulo 4
            if rot not in [x[0] for x in por_cap[c]]:
                por_cap[c].append((rot, pg, t))
    n = 0
    for cap in C.CAPS:
        L = sorted(por_cap[cap], key=lambda x: rot_sort(x[0]))
        if not L:
            C.ausente(cap, G, f'Suma: nenhuma peça da Suma cita «Ruth N» nem nomeia Rute, Noemi ou Booz para Rt {cap}.')
            continue
        vistos, partes = set(), []
        for rot, pg, t in L:
            if rot in vistos:
                continue
            vistos.add(rot)
            partes.append(f'**[{rot}]**\n\n{t}')
        C.gravar(cap, 'tomas-suma-pecas-que-citam-rute', f'Santo Tomás de Aquino, Suma teológica: peças que citam Rt {cap}',
                 {'Autor': 'Santo Tomás de Aquino (1225–1274)', 'Obra': 'Summa theologiae (todas as partes)',
                  'Passagem': f'Rt {cap}: {len(partes)} peça(s) (objeção, «sed contra», corpo ou resposta) que citam «Ruth N» ou nomeiam Rute/Noemi/Booz (nome sem versículo: Rute vai ao Rt 4 se há Booz, Obed ou genealogia, senão ao Rt 1; conferir)',
                  'Edição': 'texto latino do Corpus Thomisticum (https://www.corpusthomisticum.org/); conferir os direitos da edição antes de levar ao site',
                  'Fonte': URL.format('sth' + L[0][1]) + ' (e as outras páginas dos rótulos)',
                  'Cobre': f'Rt {cap}: só as peças que citam o capítulo; a peça inteira (cita também outros capítulos e livros)',
                  'Oriental': 'não', 'Língua': 'la'}, '\n\n'.join(partes),
                 nota='Corte por peça: cada peça traz o capítulo citado («Judic. XI»); a numeração da Vulgata de Rute coincide com a da NV; versículo a conferir.')
        n += 1
    C.gravar_extras(G)
    C.finalizar()
    print('capítulos com peças:', n)


if __name__ == '__main__':
    main()
