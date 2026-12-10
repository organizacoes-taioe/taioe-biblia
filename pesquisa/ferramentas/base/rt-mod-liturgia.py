"""Rute na liturgia (Lecionário da Missa de 1981 e Ofício das Leituras): pistas por capítulo. Grupo `modernos-liturgia`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/rt-mod-liturgia.py

Fonte: tabelas de Felix Just, S.J. (catholic-resources.org), no cache `cache/juizes/modernos/liturgia/` (copiado para `cache/rute/modernos/liturgia/`):
`Index-Weekdays.htm`, `Index-Sundays.htm` (Lecionário), `1970USL-WeekdaysB.htm` (leituras e salmos de cada dia), `OfficeOfReadings-Biblical-Index.html`.
Rute no Lecionário: só na 20ª semana do Tempo Comum, sexta (Rt 1,1.3-6.14b-16.22; nº 423) e sábado (Rt 2,1-3.8-11; 4,13-17; nº 424), anos ímpares (ano 1).
Mt 1,1-17 (genealogia com Rute, Mt 1,5): 17 de dezembro, Vigília do Natal (25/12) e Natividade de Maria (8/9): pista no Rt 4.
Ofício das Leituras (1971): nenhuma leitura de Rute no índice bíblico (de Juízes vai direto a 1 Samuel). Grava `liturgia.md` (só pista) nos capítulos 1, 2 e 4.
"""
import html, os, re, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _rute_comum as C

G = 'modernos-liturgia'
LIT = os.path.join(C.CACHE, 'modernos', 'liturgia')
ORIG = os.path.join(C.RAIZ, 'cache', 'juizes', 'modernos', 'liturgia')
SEM = {'Fri': 'sexta-feira', 'Sat': 'sábado'}


def linhas(nome):
    p = os.path.join(LIT, nome)
    if not os.path.exists(p):
        os.makedirs(LIT, exist_ok=True)
        shutil.copy(os.path.join(ORIG, nome), p)
    t = open(p, encoding='utf-8', errors='replace').read()
    for m in re.finditer(r'<tr[^>]*>(.*?)</tr>', t, re.S | re.I):
        yield [re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', c))).strip()
               for c in re.findall(r'<t[dh][^>]*>(.*?)</t[dh]>', m.group(1), re.S | re.I)]


def pt(x):
    x = x.replace('Ps ', 'Sl ').replace('Matt ', 'Mt ').replace(':', ',')
    x = x.replace('Sept 8, Nativity of the BVMary', '8 de setembro, Natividade de Nossa Senhora').replace('Advent, Dec. 17', '17 de dezembro (Advento)')
    x = x.replace('Dec. 25, Christmas, Vigil Mass', 'Missa da Vigília do Natal (24/25 de dezembro)').replace(' or ', ' ou ')
    return x


def main():
    por = {1: [], 2: [], 4: []}
    # Lecionário de dias de semana: Rute (ano 1 = ímpar)
    det = {}
    for r in linhas('1970USL-WeekdaysB.htm'):
        if len(r) >= 7 and r[2].startswith('Ruth'):
            det[r[0]] = r
    for r in linhas('Index-Weekdays.htm'):
        if r and r[0].startswith('Ruth'):
            ref, dia, ano, num = r[0], r[1], r[2], r[3]
            m = re.match(r'Ord\. Time, Week (\d+), (\w+)', dia)
            d = f'{SEM[m.group(2)]} da {m.group(1)}ª semana do Tempo Comum' if m else dia
            d2 = det.get(num)
            extra = f'; salmo responsorial {pt(d2[3])}; Evangelho {pt(d2[6])}' if d2 else ''
            ptref = 'Rt ' + ref[5:].replace(':', ',').replace(', ', '.')
            linha = f'Lecionário da Missa (1981), nº {num}, {d}, ano ímpar: {ptref}{extra}'
            caps = [1] if ref.startswith('Ruth 1') else [2, 4]
            for c in caps:
                por[c].append(linha)
    # Mt 1,1-17 (genealogia, Mt 1,5 cita Rute)
    gen = []
    for r in linhas('Index-Weekdays.htm'):
        if r and re.match(r'Matt 1:1-1[67]', r[0]):
            gen.append(f'Lecionário: {pt(r[1])} (nº {r[3]}): Mt {pt(r[0][5:])}' + ' — a genealogia de Cristo nomeia «Booz [...] de Rute» (Mt 1,5)')
    for r in linhas('Index-Sundays.htm'):
        if r and r[0].startswith('Matt 1:1-25'):
            gen.append(f'Lecionário: {pt(r[2])}: Mt {pt(r[0][5:])} — a genealogia nomeia Rute (Mt 1,5)')
    por[4].extend(gen)
    # Ofício das Leituras
    oficio = sum(1 for r in linhas('OfficeOfReadings-Biblical-Index.html') if r and r[0].startswith('Ruth'))
    print('Ofício das Leituras: leituras de Rute:', oficio)
    for cap in C.CAPS:
        if not por.get(cap):
            C.ausente(cap, G, f'Liturgia: nenhuma leitura de Rute {cap} no Lecionário da Missa (1981) nem no Ofício das Leituras (índices de Felix Just).')
            continue
        corpo = '\n'.join('- ' + l for l in por[cap])
        corpo += ('\n- Ofício das Leituras (Liturgia das Horas, 1971): nenhuma leitura de Rute no índice bíblico (de Jz 16 vai direto a 1 Sm 16).\n\n'
                  'Tabelas de Felix Just (catholic-resources.org): numeração do Lecionário de 1981 (ano 1 = ímpar). Conferir o Lecionário e a Liturgia das Horas do Brasil (CNBB); '
                  'o texto da tradução da CNBB tem direito autoral: não copiar.')
        C.gravar(cap, 'liturgia', f'Liturgia: onde Rt {cap} é lido (Missa e Ofício das Leituras)',
                 {'Autor': 'Liturgia da Igreja', 'Obra': 'Lecionário da Missa (1981) e Liturgia das Horas (Ofício das Leituras)', 'Passagem': f'Rt {cap}',
                  'Edição': 'tabelas de Felix Just, S.J.',
                  'Fonte': 'https://catholic-resources.org/Lectionary/ e https://catholic-resources.org/LoH/OfficeOfReadings-Biblical-Index.html',
                  'Cobre': f'Rt {cap}', 'Oriental': 'não', 'Língua': 'pt (rótulos traduzidos do inglês)'}, corpo, uso='só pista (locais de leitura)')
    C.gravar_extras(G)
    C.finalizar()


if __name__ == '__main__':
    main()
