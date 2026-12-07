"""Tomás de Aquino, *Suma teológica*: o que cita o Levítico. Grupo `modernos-suma`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/lv-mod-suma.py

Fonte: Corpus Thomisticum (https://www.corpusthomisticum.org/sthNNNN.html; 85 páginas da Suma em latim, cache em cache/levitico/modernos/santos/;
a página 2098 traz I-II qq. 95–108). Cada peça (objeção, sed contra, corpo, resposta) tem rótulo «I-II q. 102 a. 3 ad 4». Procura «Levit. N» / «Lev. N» (capítulo
da Vulgata; 6 → NV 6, ver armadilha) em TODA a Suma:
  - I-II qq. 102–103 (cerimônias da Lei antiga e sua duração): as PEÇAS que citam o capítulo, cortadas por capítulo do Levítico, em `tomas-suma-i-ii-q102-103.md`
    (latim; texto da edição do Corpus Thomisticum — conferir direitos antes de levar ao site) e, em inglês (tradução dominicana de 1920, domínio público), os
    parágrafos de New Advent que citam «Leviticus N» em `tomas-suma-i-ii-q102-103-en.md`;
  - todas as outras questões: só pista por capítulo (rótulo + link para a página), em `_pistas-modernos-suma.md`.
"""
import html, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _levitico_comum as C

G = 'modernos-suma'
URL = 'https://www.corpusthomisticum.org/{}.html'
NA = 'https://www.newadvent.org/summa/{}.htm'
PARTES = {'I': 'Iª', 'I-II': 'Iª-IIae', 'II-II': 'IIª-IIae', 'III': 'IIIª'}
PECA = re.compile(r'<P TITLE="([^"]+)"><A NAME="(\d+)"><SPAN CLASS="ref">\[\d+\][^<]*</SPAN></A>(.*?)</P>', re.S)
LEV = re.compile(r'\bLev(?:it)?\.?\s+([IVXL]+)\b(?:\s*,\s*([\d]+))?')


def paginas():
    p = C.baixar('https://www.corpusthomisticum.org/iopera.html', 'modernos/santos/iopera.html', minimo=1000)
    pg = sorted(set(re.findall(r'sth(\d{4})\.html', C.ler(p, 'utf-8', ))))
    return [x for x in pg if not x.endswith('000')]


def texto(h):
    h = re.sub(r'<[^>]+>', '', h)
    return re.sub(r'\s+', ' ', html.unescape(h)).strip()


def cap_nv(romano, v):
    c = C.romano(romano)
    if c == 6:
        return 5 if (v and int(v) <= 7) else 6   # Vulgata 6,1-7 = NV 5,20-26
    return c


def pecas():
    """[(rotulo, pagina, texto, [capítulos NV citados])] de toda a Suma."""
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
            caps = []
            for mm in LEV.finditer(t):
                c = cap_nv(mm.group(1), mm.group(2))
                if 1 <= c <= 27 and c not in caps:
                    caps.append(c)
            if caps:
                out.append((m.group(1).replace('I-II', 'I-II').strip(), pg, t, caps))
    return out


def rot_sort(r):
    m = re.match(r'(\S+) q\. (\d+)(?: a\. (\d+))?', r)
    return (m.group(1), int(m.group(2)), int(m.group(3) or 0)) if m else (r, 0, 0)


def main():
    ps = pecas()
    print(len(ps), 'peças citam o Levítico')
    por_cap = {c: [] for c in C.CAPS}
    for rot, pg, t, caps in ps:
        q = re.match(r'I-II q\. (\d+)', rot)
        for c in caps:
            if q and int(q.group(1)) in (102, 103):
                por_cap[c].append((rot, pg, t))
            else:
                C.pista(c, G, f'Santo Tomás de Aquino, *Suma teológica* {rot}: cita «Levit.» (cap. {c} NV; a Vulgata numera igual, exceto 5,20–6,30) — {URL.format("sth" + pg)}')
    # inglês (New Advent): parágrafos que citam Leviticus N em I-II q.102 e q.103
    en = {c: [] for c in C.CAPS}
    for n in (2102, 2103):
        p = C.baixar(NA.format(n), f'modernos/santos/ST{n}.htm', minimo=1000)
        h = C.ler(p, 'utf-8')
        h = re.sub(r'(?is)<script.*?</script>', '', h)

        art = None
        for bloco in re.split(r'(?i)(?=<h3|<p>)', h):
            t = texto(bloco)
            ma = re.match(r'Article (\d+)', t)
            if ma and len(t) < 300:
                art = int(ma.group(1))
            for mm in re.finditer(r'Leviticus (\d+):(\d+)', t):
                c, v = int(mm.group(1)), int(mm.group(2))
                # New Advent cita a numeração da Douay/Vulgata (6 → NV 5/6)
                if c == 6:
                    c = 5 if v <= 7 else 6
                if 1 <= c <= 27 and (art, t) not in [(a, x) for a, x, _ in en[c]]:
                    en[c].append((art, t, n))
    n_lat = n_en = 0
    for cap in C.CAPS:
        L = sorted(por_cap[cap], key=lambda x: rot_sort(x[0]))
        if L:
            vistos, partes = set(), []
            for rot, pg, t in L:
                if rot in vistos:
                    continue
                vistos.add(rot)
                partes.append(f'**[{rot}]**\n\n{t}')
            C.gravar(cap, 'tomas-suma-i-ii-q102-103', f'Santo Tomás de Aquino, Suma teológica I-II qq. 102–103: peças que citam Lv {cap}',
                     {'Autor': 'Santo Tomás de Aquino (1225–1274)', 'Obra': 'Summa theologiae, Prima Secundae, qq. 102–103 (as cerimônias da Lei antiga e sua duração)',
                      'Passagem': f'Lv {cap}: {len(partes)} peça(s) (objeção, «sed contra», corpo ou resposta) que citam «Levit.» no capítulo da Vulgata',
                      'Edição': 'texto latino do Corpus Thomisticum (https://www.corpusthomisticum.org/); conferir os direitos da edição antes de levar ao site',
                      'Fonte': URL.format('sth' + L[0][1]) + ' (I-II qq. 95–108)',
                      'Cobre': f'Lv {cap}: só as peças de I-II qq. 102–103 que citam o capítulo; a peça inteira (cita também outros capítulos e livros); o capítulo é o da Vulgata (Lv 5,20–6,23: ver nota)',
                      'Oriental': 'não', 'Língua': 'la'}, '\n\n'.join(partes),
                     nota='Corte por peça: cada peça traz o capítulo citado («Levit. XIX», sem versículo); a Vulgata numera 5,20–26 como 6,1–7 e 6,1–23 como 6,8–30 (Tomás cita «Levit. VI» sem versículo: conferir).')
            n_lat += 1
        E = en[cap]
        if E:
            partes = [f"**[Suma, I-II q. {n - 2000}, {re.match(r'(Objection \d+|On the contrary|I answer that|Reply to Objection \d+)', t).group(1) if re.match(r'(Objection \d+|On the contrary|I answer that|Reply to Objection \d+)', t) else 'parágrafo'}]**\n\n{t}" for a, t, n in E]
            C.gravar(cap, 'tomas-suma-i-ii-q102-103-en', f'Santo Tomás de Aquino, Suma I-II qq. 102–103 (inglês): parágrafos que citam Lv {cap}',
                     {'Autor': 'Santo Tomás de Aquino (1225–1274), tradução dos Padres Dominicanos Ingleses (1920)',
                      'Obra': 'Summa theologiae, Prima Secundae, qq. 102–103', 'Passagem': f'Lv {cap}: {len(partes)} parágrafo(s) com «Leviticus {cap}»',
                      'Edição': 'Fathers of the English Dominican Province, 2ª ed., 1920 (domínio público)', 'Fonte': NA.format('2102') + ' e ' + NA.format('2103'),
                      'Cobre': f'Lv {cap}: só os parágrafos que trazem «Leviticus {cap}:v» (New Advent; numeração Douay/Vulgata)', 'Oriental': 'não', 'Língua': 'en (tradução antiga para conferir)'},
                     '\n\n'.join(partes))
            n_en += 1
        elif not L:
            C.ausente(cap, G, f'Suma I-II qq. 102–103 não cita Lv {cap}.')
    C.gravar_extras(G)
    C.finalizar()
    print('latim:', n_lat, 'capítulos; inglês:', n_en)


if __name__ == '__main__':
    main()
