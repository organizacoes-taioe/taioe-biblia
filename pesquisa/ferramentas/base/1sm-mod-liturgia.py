"""I Samuel na liturgia (Lecionário da Missa de 1981 e Liturgia das Horas): base por capítulo. Grupo `mod-liturgia`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1sm-mod-liturgia.py

Fonte dos locais: tabelas de Felix Just, S.J. (catholic-resources.org), no cache do Juízes copiado para `cache/1samuel/modernos/liturgia/`: `Index-Weekdays.htm`, `Index-Sundays.htm`
(Lecionário), `1970USL-WeekdaysB.htm` (salmo e Evangelho de cada dia), `OfficeOfReadings-Biblical-Index.html` (Ofício das Leituras), `2002USL-Masses-*.htm` e `2002USL-Sanctoral.htm` (Missas comuns, rituais, votivas).
Texto latino: Nova Vulgata de I Samuel (vatican.va, via `C.vulgata()`), só os versículos lidos (os sub-versículos «8abcd», «3b» entram inteiros: a leitura pode cortar o versículo).
Cântico de Ana: Liturgia das Horas, Laudes de quarta-feira da semana II (1 Sm 2,1-10), conferido no saltério (Diurnal_Salterio, catholic-resources.org, Laudes do miércoles II); texto: Nova Vulgata.
Grava `liturgia.md` (só base/pista: locais e datas; texto da CNBB/LEV tem direitos, não copiado) nos capítulos lidos. Tempo Comum: dias de semana do ano par (II) nas semanas 1–2.
"""
import html, os, re, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1samuel_comum as C

G = 'mod-liturgia'
LIT = os.path.join(C.CACHE, 'modernos', 'liturgia')
ORIG = os.path.expanduser('~/Geremias/Software MEU/taioe/biblia/pesquisa/cache/juizes/modernos/liturgia')
SEM = {'Monday': 'segunda-feira', 'Tuesday': 'terça-feira', 'Wednesday': 'quarta-feira', 'Thursday': 'quinta-feira', 'Friday': 'sexta-feira', 'Saturday': 'sábado', 'Mon': 'segunda-feira', 'Tues': 'terça-feira', 'Wed': 'quarta-feira', 'Thurs': 'quinta-feira', 'Fri': 'sexta-feira', 'Sat': 'sábado', 'Sun': 'domingo'}


def linhas(nome):
    p = os.path.join(LIT, nome)
    if not os.path.exists(p):
        os.makedirs(LIT, exist_ok=True)
        shutil.copy(os.path.join(ORIG, nome), p)
    t = open(p, encoding='utf-8', errors='replace').read()
    for m in re.finditer(r'<tr[^>]*>(.*?)</tr>', t, re.S | re.I):
        yield [re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', c))).strip()
               for c in re.findall(r'<t[dh][^>]*>(.*?)</t[dh]>', m.group(1), re.S | re.I)]


def versiculos(ref):
    """'1 Sam 9:1-4, 17-19; 10:1' -> [(cap, v)] (só 1 Sam; letras de sub-versículo ignoradas)."""
    ref = re.sub(r'^1 Sam\s*', '', ref.strip())
    ref = re.sub(r';\s*2 Sam.*$', '', ref)
    m = re.match(r'^(\d+):(\d+)[a-z]*\s*[—–-]\s*(\d+):(\d+)[a-z]*(?:,\s*(.*))?$', ref)  # 17:57—18:9, 20-30
    out, cap = [], None
    if m:
        c1, v1, c2, v2 = map(int, m.groups()[:4])
        V = C.vulgata()
        out += [(c1, v) for v in sorted(V[c1]) if v >= v1] + [(c2, v) for v in sorted(V[c2]) if v <= v2]
        cap, ref = c2, (m.group(5) or '')
    for parte in re.split(r';', ref):
        for seg in re.split(r',', parte):
            seg = seg.strip()
            if not seg:
                continue
            mm = re.match(r'^(?:(\d+):)?(\d+)[a-z]*(?:\s*[—–-]\s*(\d+)[a-z]*)?$', seg)
            if not mm:
                continue
            if mm.group(1):
                cap = int(mm.group(1))
            a = int(mm.group(2))
            b = int(mm.group(3) or a)
            out += [(cap, v) for v in range(a, b + 1)]
    return out


def texto_latino(ref):
    V = C.vulgata()
    por = {}
    for c, v in versiculos(ref):
        if c in V and v in V[c]:
            por.setdefault(c, []).append(f'{c},{v} {V[c][v]}')
    return por


def pt(x):
    x = re.sub(r'Ord\. Time, Week (\d+), (\w+)', lambda m: f'{SEM.get(m.group(2), m.group(2))} da {m.group(1)}ª semana do Tempo Comum', x)
    x = x.replace('Advent, Dec. 22', '22 de dezembro (Advento)').replace(' (resp. - note 2)', ' (como salmo responsorial)')
    x = x.replace('Sunday in Octave of Christmas: Holy Family (Opt. C)', 'Sagrada Família, ano C (opcional)').replace('2nd Sunday in Ordinary Time', '2º domingo do Tempo Comum')
    x = x.replace('4th Sunday of Lent', '4º domingo da Quaresma').replace('7th Sunday in Ordinary Time', '7º domingo do Tempo Comum')
    x = re.sub(r'(\d+)(?:st|nd|rd|th) Week in Ord\. Time, (\w+)', lambda m: f'{SEM.get(m.group(2), m.group(2).lower())} da {m.group(1)}ª semana do Tempo Comum', x)
    x = re.sub(r'(\d+)(?:st|nd|rd|th) Sunday in Ord\. Time', r'\1º domingo do Tempo Comum', x)
    x = x.replace('Monday', 'segunda-feira').replace('Tuesday', 'terça-feira').replace('Wednesday', 'quarta-feira').replace('Thursday', 'quinta-feira').replace('Saturday', 'sábado').replace('Friday', 'sexta-feira')
    return x.replace('Ps ', 'Sl ').replace('Mark ', 'Mc ').replace('Eph ', 'Ef ').replace('1 Cor ', '1Cor ').replace('Heb ', 'Hb ')


def main():
    reg = {c: [] for c in C.CAPS}  # cap -> [(rótulo, ref, {cap: textos})]

    def pôr(rot, ref):
        tl = texto_latino(ref)
        for c in tl:
            reg[c].append((rot, ref, tl[c]))

    # Lecionário, dias de semana (ano 2 = par), com salmo e Evangelho
    det = {}
    for r in linhas('1970USL-WeekdaysB.htm'):
        if len(r) >= 7 and r[2].startswith('1 Sam'):
            det[r[0]] = r
    for r in linhas('Index-Weekdays.htm'):
        if r and r[0].startswith('1 Sam') and not r[0].startswith('1 Samuel'):
            ref, dia, ano, num = r[0], r[1], r[2], r[3]
            d2 = det.get(num)
            extra = f'; salmo responsorial {pt(d2[3])}; Evangelho {pt(d2[6])}' if d2 and 'resp' not in dia else ''
            pôr(f'Lecionário da Missa (1981), nº {num}, {pt(dia)}, ano {"par (II)" if ano == "2" else "I e II" if "1+2" in ano else ano}{extra}', ref)
    # domingos
    for r in linhas('Index-Sundays.htm'):
        if r and r[0].startswith('1 Sam'):
            pôr(f'Lecionário dominical, ciclo {r[1]}: {pt(r[2])} («{r[3]}»)', r[0])
    # Ofício das Leituras
    for r in linhas('OfficeOfReadings-Biblical-Index.html'):
        if r and r[0].startswith('1 Sam'):
            pôr(f'Liturgia das Horas, Ofício das Leituras (vol. e pág. {r[2]}), {pt(r[1])}', r[0])
    # Cântico de Ana nos Laudes
    pôr('Liturgia das Horas, Laudes de quarta-feira da semana II: Cântico de Ana (1 Sm 2,1-10)', '1 Sam 2:1-10')
    # Missas comuns, rituais e votivas (Missal de 2002): pistas
    extras = {2: 'Missal Romano (3ª ed., 2002), Comum de Nossa Senhora, nº 709.1 (1 Sm 2,1.4-8, Cântico de Ana, como 1ª leitura ou salmo) e Missa do Imaculado Coração de Maria',
              3: 'Missal Romano (2002): Missa pelas vocações (nº 857.3), Consagração de virgens e profissão religiosa (nº 811.2): 1 Sm 3,1-10',
              16: 'Missal Romano (2002): Comum dos Pastores, nº 719.3: 1 Sm 16,1b.6-13a',
              26: 'Missal Romano (2002): Missa pelos opressores, nº 958.1: 1 Sm 26,2.7-9.12-13.22-23'}
    n = 0
    for cap in C.CAPS:
        itens = reg[cap]
        if not itens and cap not in extras:
            C.ausente(cap, G, f'Liturgia: 1 Sm {cap} não é lido na Missa (Lecionário de 1981, tabelas de Felix Just) nem no Ofício das Leituras ou nos Laudes (índice bíblico).')
            continue
        corpo = []
        for rot, ref, tx in itens:
            corpo.append(f'**{rot}: {ref.replace("1 Sam", "1 Sm").replace(":", ",")}**\n\n' + '\n'.join(tx))
        if cap in extras:
            corpo.append(f'**{extras[cap]}** (só a indicação; texto da leitura como acima)')
        C.gravar(cap, 'liturgia', f'Liturgia: onde 1 Sm {cap} é lido (Missa e Liturgia das Horas)',
                 {'Autor': 'Liturgia da Igreja', 'Obra': 'Lecionário da Missa (1981), Missal Romano (2002) e Liturgia das Horas (Ofício das Leituras e Laudes)',
                  'Passagem': f'1 Sm {cap}: {len(itens)} leitura(s)', 'Edição': 'tabelas de Felix Just, S.J.; texto latino: Nova Vulgata (vatican.va)',
                  'Fonte': 'https://catholic-resources.org/Lectionary/ ; https://catholic-resources.org/LoH/OfficeOfReadings-Biblical-Index.html ; https://www.vatican.va/archive/bible/nova_vulgata/documents/nova-vulgata_vt_i-samuelis_lt.html',
                  'Cobre': f'1 Sm {cap}: só os versículos lidos em cada ocasião (sub-versículos lidos inteiros); a leitura litúrgica pode cortar o versículo',
                  'Oriental': 'não', 'Língua': 'la (texto) e pt (rótulos traduzidos do inglês)'}, '\n\n'.join(corpo),
                 nota='Os dias são do Lecionário de 1981 (ano par = II; domingos A, B, C). Conferir no Lecionário e na Liturgia das Horas do Brasil (CNBB); o texto da tradução da CNBB tem direitos autorais: não copiado.',
                 uso='só base litúrgica (locais e datas de leitura; texto da Nova Vulgata)')
        n += 1
        print(f'1 Sm {cap:2d}: {len(itens)} leitura(s)')
    C.gravar_extras(G)
    C.finalizar()
    print(n, 'arquivos')


if __name__ == '__main__':
    main()
