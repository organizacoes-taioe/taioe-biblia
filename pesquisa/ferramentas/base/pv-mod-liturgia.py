"""Provérbios na liturgia: Lecionário da Missa (1981) e Ofício das Leituras. Grupo `mod-liturgia`.

    python3 -I -X utf8 pesquisa/ferramentas/base/pv-mod-liturgia.py

Fontes dos locais: tabelas de Felix Just, S.J. (catholic-resources.org): `Index-Weekdays.htm` (Pr 3,27-34; 21,1-6.10-13; 30,5-9 na 25.ª semana do Tempo Comum, ano par), `Index-Sundays.htm`
(Pr 8,22-31 Santíssima Trindade C; Pr 9,1-6 20.º domingo B; Pr 31,10-31 33.º domingo A) e `OfficeOfReadings-Biblical-Index.html` (Ofício das Leituras, tomo 3 da Liturgia das Horas, por livro).
Texto latino: Nova Vulgata (vatican.va, via `C.vulgata()`), só os versículos lidos. O texto da CNBB tem direitos autorais: não copiado. Grava `liturgia.md`.
"""
import html, os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _proverbios_comum as C
_sp = importlib.util.spec_from_file_location("M", os.path.join(os.path.dirname(os.path.abspath(__file__)), "pv-mod-comum.py"))
M = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(M)

G = 'mod-liturgia'
BASE = 'https://catholic-resources.org/Lectionary/'
ARQ = {'Index-Weekdays': 'modernos/liturgia/Index-Weekdays.htm', 'Index-Sundays': 'modernos/liturgia/Index-Sundays.htm'}
OOR = 'modernos/liturgia/OfficeOfReadings-Biblical-Index.html'
PT = [('Ord. Time, Week 25, Mon', 'Tempo Comum, 25.ª semana, segunda-feira'), ('Ord. Time, Week 25, Tues', 'Tempo Comum, 25.ª semana, terça-feira'), ('Ord. Time, Week 25, Wed', 'Tempo Comum, 25.ª semana, quarta-feira'),
      ('Sunday after Pentecost: Holy Trinity', 'Santíssima Trindade (domingo depois de Pentecostes)'), ('20th Sunday in Ordinary Time', '20.º domingo do Tempo Comum'), ('33rd Sunday in Ordinary Time', '33.º domingo do Tempo Comum')]


def linhas(arq):
    t = open(C.baixar(BASE + arq + '.htm', ARQ[arq], minimo=1000), encoding='utf-8', errors='replace').read()
    for m in re.finditer(r'<tr[^>]*>(.*?)</tr>', t, re.S | re.I):
        yield [re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', c))).strip() for c in re.findall(r'<t[dh][^>]*>(.*?)</t[dh]>', m.group(1), re.S | re.I)]


def versiculos(ref):
    ref = re.sub(r'^Prov\s*', '', ref.strip())
    cap, out = None, []
    for seg in re.split(r'[;,]', ref):
        seg = seg.strip()
        mm = re.match(r'^(?:(\d+):)?(\d+)[a-z]*(?:\s*[—–-]\s*(\d+)[a-z]*)?$', seg)
        if not mm:
            continue
        if mm.group(1):
            cap = int(mm.group(1))
        a = int(mm.group(2))
        out += [(cap, v) for v in range(a, int(mm.group(3) or a) + 1)]
    return out


def texto_latino(ref):
    V = C.vulgata()
    por = {}
    for c, v in dict.fromkeys(versiculos(ref)):
        if c in V and v in V[c]:
            por.setdefault(c, []).append(f'{c},{v} {V[c][v]}')
    return por


def pt(x):
    for a, b in PT:
        x = x.replace(a, b)
    return x


def main():
    reg = {c: [] for c in C.CAPS}
    for r in linhas('Index-Weekdays'):
        if r and re.match(r'^Prov\b', r[0]) and len(r) >= 4:
            for c, tx in texto_latino(r[0]).items():
                reg[c].append((f'Lecionário da Missa (1981), nº {r[3]}, {pt(r[1])} (anos pares; o ano ímpar lê outro livro)', r[0], tx))
    for r in linhas('Index-Sundays'):
        if r and re.match(r'^Prov\b', r[0]) and len(r) >= 3:
            for c, tx in texto_latino(r[0]).items():
                reg[c].append((f'Lecionário da Missa (1981), nº {r[1]}, {pt(r[2])}', r[0], tx))
    t = open(C.baixar('https://catholic-resources.org/Lectionary/OfficeOfReadings-Biblical-Index.html', OOR, minimo=1000), encoding='utf-8', errors='replace').read()
    L = [l.strip() for l in html.unescape(re.sub(r'<[^>]+>', '\n', t)).split('\n') if l.strip()]
    for i, l in enumerate(L):
        if re.match(r'^Prov\b', l) and i + 1 < len(L):
            for c, tx in texto_latino(l).items():
                reg[c].append((f'Liturgia das Horas, Ofício das Leituras (tomo/página {L[i - 1]} da tabela de Felix Just), {L[i + 1]}', l, tx))
    extras = {8: 'Pr 8,22-35 como leitura facultativa de Missas de Nossa Senhora (Comum da Virgem Maria; 8 de dezembro, Imaculada Conceição, na tradição) e o texto do Ofício; Pr 8,22-31 na Santíssima Trindade C (acima): indicação da tradição, A CONFERIR no Lecionário do Brasil (CNBB)',
              9: 'Pr 9,1-6 também na tradição da Eucaristia (Corpus Christi, antigo uso; conferir)',
              31: 'Pr 31,10-13.19-20.30-31 no 33.º domingo A; Pr 31,10-31 no Comum das Santas Mulheres (Missa, leitura facultativa) e em 8 de maio: indicação, A CONFERIR'}
    n = 0
    for cap in C.CAPS:
        itens = reg[cap]
        if not itens and cap not in extras:
            C.ausente(cap, G, f'Liturgia: Pr {cap} não é lido no Lecionário dominical/ferial de 1981 nem no Ofício das Leituras (tabelas de Felix Just: só Pr 1, 3, 8, 9, 10, 15–17, 21, 30, 31).')
            continue
        corpo = []
        for rot, ref, tx in itens:
            corpo.append(f'**{rot}: {ref.replace("Prov ", "Provérbios ").replace(":", ",")}**\n\n' + '\n'.join(tx))
        if cap in extras:
            corpo.append(f'**{extras[cap]}** (só a indicação)')
        C.gravar(cap, 'liturgia', f'Liturgia: onde Pr {cap} é lido ou cantado (Missa e Ofício das Leituras)',
                 {'Autor': 'Liturgia da Igreja', 'Obra': 'Lecionário da Missa (1981) e Ofício das Leituras',
                  'Passagem': f'Pr {cap}: {len(itens)} leitura(s) pelas tabelas e pelo Ofício; indicações marcadas «conferir»',
                  'Edição': 'tabelas de Felix Just, S.J. (catholic-resources.org); texto latino: Nova Vulgata (vatican.va)', 'Fonte': BASE + 'Index-Weekdays.htm ; ' + BASE + 'Index-Sundays.htm ; ' + C.URL_NV,
                  'Cobre': f'Pr {cap}: só os versículos lidos em cada ocasião (sub-versículos lidos inteiros)', 'Oriental': 'não', 'Língua': 'la (texto) e pt (rótulos traduzidos do inglês)'},
                 '\n\n'.join(corpo),
                 nota='Os dias são do Lecionário de 1981 (as tabelas de Felix Just). As linhas «indicação» (Imaculada, Comuns, antigo uso) vão como indicação da tradição (conferir no Breviário e no Lecionário do Brasil, CNBB); o texto da CNBB tem direitos autorais: não copiado.',
                 uso='só base litúrgica (locais e datas de leitura; texto da Nova Vulgata)')
        n += 1
        print(f'Provérbios {cap:2d}: {len(itens)} leitura(s)')
    C.gravar_extras(G)
    C.finalizar()
    M.registrar(G, 'Liturgia (Lecionário e Ofício das Leituras)', [c for c in C.CAPS if reg[c] or c in extras], f'{n} arquivos; Lecionário (25.ª semana ano par; Trindade C; 20.º dom. B; 33.º dom. A) e Ofício das Leituras (tabela de Felix Just); Missas de Nossa Senhora/Comuns só indicação, a conferir; texto latino NV')
    print(n, 'arquivos')


if __name__ == '__main__':
    main()
