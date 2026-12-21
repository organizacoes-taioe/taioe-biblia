"""Judite na liturgia (Lecionário da Missa de 1981 e Liturgia das Horas): base por capítulo. Grupo `mod-liturgia`.

    python3 -I -X utf8 pesquisa/ferramentas/base/jdt-mod-liturgia.py

Fonte dos locais: tabela de Felix Just, S.J. (catholic-resources.org), `Index-Deuterocanonicals.htm` (baixada para o cache de Judite): Jdt 8,2-8 (Comum dos santos: viúvas, nº 737.9)
e Jdt 13,18bcde.19 (salmo responsorial: N. S. de Lourdes, Dedicação de Santa Maria Maior, N. S. de Guadalupe, Comum de N. S., Maria Mãe da Igreja). Judite NÃO é lida nos domingos
nem nos dias de semana (nota 1 do índice de Felix Just). Mais as indicações, só marcadas «conferir» (fora das tabelas): o cântico de Jdt 16,1-2a.13-15 nas Laudes
(catequese de João Paulo II, 29/08/2001) e a antífona «Tu gloria Ierusalem» (Jdt 15,9-10, festas de Maria; liturgia mariana). Texto latino: Nova Vulgata (vatican.va, via `C.vulgata()`),
só os versículos lidos. Grava `liturgia.md` (locais e datas; texto da CNBB/LEV não copiado).
"""
import html, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _judite_comum as C
import _judite_mod_passagens as P

G = 'mod-liturgia'
URL = 'https://catholic-resources.org/Lectionary/Index-Deuterocanonicals.htm'


def linhas():
    p = C.baixar(URL, 'modernos/liturgia/Index-Deuterocanonicals.htm', minimo=1000)
    t = open(p, encoding='utf-8', errors='replace').read()
    for m in re.finditer(r'<tr[^>]*>(.*?)</tr>', t, re.S | re.I):
        yield [re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', c))).strip()
               for c in re.findall(r'<t[dh][^>]*>(.*?)</t[dh]>', m.group(1), re.S | re.I)]


def versiculos(ref):
    ref = re.sub(r'^(?:Jdt|Judith)\s*', '', re.sub(r'\(.*?\)', '', ref).strip())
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


PT = [('Our Lady of Lourdes', 'N. S. de Lourdes (11 de fevereiro)'), ('Dedication of Basilica of Mary Major in Rome', 'Dedicação da Basílica de Santa Maria Maior (5 de agosto)'),
      ('Our Lady of Guadalupe', 'N. S. de Guadalupe (12 de dezembro)'), ('Common of the Blessed Virgin Mary', 'Comum de Nossa Senhora'),
      ('Monday after Pentecost: BVM, Mother of the Church', 'segunda-feira depois de Pentecostes, Maria Mãe da Igreja'),
      ('Common of Holy Men and Women: For Widows', 'Comum dos santos e santas: para as viúvas'), ('Feb. 11:', ''), ('Aug. 5:', ''), ('Dec. 12:', '')]


def pt(x):
    for a, b in PT:
        x = x.replace(a, b)
    return re.sub(r'\s+', ' ', x).replace(' ; ', '; ').strip()


def main():
    reg = {c: [] for c in C.CAPS}

    def pôr(rot, ref):
        tl = texto_latino(ref)
        for c in tl:
            reg[c].append((rot, ref, tl[c]))

    for r in linhas():
        if r and re.match(r'^(?:Jdt|Judith)\b', r[0]) and len(r) >= 3:
            ref, num, dia = r[0], r[1], r[2]
            pôr(f'Lecionário da Missa (1981), nº {num}, {pt(dia)}', ref)
    pôr('Indicação, a conferir: antífona «Tu gloria Ierusalem…» aplicada a Maria nas festas marianas (Liturgia das Horas)', 'Jdt 15:9-10')
    pôr('Indicação, a conferir: cântico das Laudes (Liturgia das Horas; catequese de João Paulo II, 29/08/2001: Jdt 16,1-2a.13-15)', 'Jdt 16:1-2, 13-15')
    extras = {
        13: 'Jdt 13,18-19 é lido só como salmo responsorial nas celebrações de Nossa Senhora listadas acima; a Igreja aplica a bênção de Ozias a Judite («Benedicta tu es, filia, a Deo excelso…») a Maria: antífonas e responsórios marianos da Liturgia das Horas (conferir os textos na CNBB)',
        15: 'Jdt 15,9-10 («Tu gloria Ierusalem, tu laetitia Israel, tu honorificentia populi nostri»): a Igreja o aplica a Maria (antífonas e responsórios de festas marianas na Liturgia das Horas e no Comum de N. S.); só a indicação, conferir a festa e o dia no Ofício da CNBB',
        16: 'Liturgia das Horas, Laudes: cântico de Jdt 16,1-2a.13-15 (leitura citada pela catequese de João Paulo II de 29/08/2001); conferir o dia do Saltério da CNBB. Textos da CNBB/LEV não copiados',
        8: 'Comum dos santos e santas, para as viúvas: Jdt 8,2-8 (1ª leitura opcional, ver acima)'}
    n = 0
    for cap in C.CAPS:
        itens = reg[cap]
        if not itens and cap not in extras:
            C.ausente(cap, G, f'Liturgia: Jdt {cap} não é lido na Missa (Lecionário de 1981: só Jdt 8,2-8 e 13,18-19, em celebrações marianas e do Comum das viúvas; Felix Just) nem figura no cântico das Laudes (Jdt 16).')
            continue
        corpo = []
        for rot, ref, tx in itens:
            corpo.append(f'**{rot}: {ref.replace("Judith", "Jdt").replace(":", ",")}**\n\n' + '\n'.join(tx))
        if cap in extras:
            corpo.append(f'**{extras[cap]}** (só a indicação; texto da leitura como acima, se houver)')
        C.gravar(cap, 'liturgia', f'Liturgia: onde Jdt {cap} é lido ou cantado (Missa e Liturgia das Horas)',
                 {'Autor': 'Liturgia da Igreja', 'Obra': 'Lecionário da Missa (1981) e Liturgia das Horas',
                  'Passagem': f'Jdt {cap}: {len(itens)} leitura(s) pelas tabelas; indicações marcadas «conferir»' if itens else f'Jdt {cap}: só indicação, a conferir',
                  'Edição': 'tabelas de Felix Just, S.J.; texto latino: Nova Vulgata (vatican.va)',
                  'Fonte': URL + ' ; https://www.vatican.va/content/john-paul-ii/pt/audiences/2001/documents/hf_jp-ii_aud_20010829.html ; ' + C.URL_NV,
                  'Cobre': f'Jdt {cap}: só os versículos lidos em cada ocasião (sub-versículos lidos inteiros); a leitura litúrgica pode cortar o versículo',
                  'Oriental': 'não', 'Língua': 'la (texto) e pt (rótulos traduzidos do inglês)'}, '\n\n'.join(corpo),
                 nota='Os dias são do Lecionário de 1981. Conferir no Lecionário e na Liturgia das Horas do Brasil (CNBB); o texto da tradução da CNBB tem direitos autorais: não copiado.',
                 uso='só base litúrgica (locais e datas de leitura; texto da Nova Vulgata)')
        n += 1
        print(f'Jdt {cap:2d}: {len(itens)} leitura(s)')
    C.gravar_extras(G)
    C.finalizar()
    P.registrar(G, 'Liturgia (Lecionário e Horas)', [c for c in C.CAPS if reg[c] or c in extras], f'{n} arquivos; Lecionário só Jdt 8,2-8 (viúvas) e 13,18-19 (Maria); Jdt 15 e 16 por indicação (conferir na CNBB)')
    print(n, 'arquivos')


if __name__ == '__main__':
    main()
