"""Tobias na liturgia (Lecionário da Missa de 1981 e Liturgia das Horas): base por capítulo. Grupo `mod-liturgia`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/tb-mod-liturgia.py

Fonte dos locais: tabelas de Felix Just, S.J. (catholic-resources.org), no cache de II Reis (reaproveitado): `Index-Weekdays.htm`, `Index-Sundays.htm`, `1970USL-WeekdaysB.htm`, `OfficeOfReadings-Biblical-Index.html` («Neh»).
Tb 1–13 nas férias da 9ª semana do Tempo Comum, ano ímpar (nºs 353-358), e Tb 13 como salmo responsorial (nº 358 e 451). Antes: Ne 2,1-8 (4ª-feira) e 8,1-4a.5-6.7b-12 (5ª-feira) são a 1ª leitura das férias da 26ª semana do Tempo Comum, ano ímpar (nºs 457-458); Ne 8,2-4a.5-6.8-10 é a 1ª leitura do 3º domingo do Tempo Comum, ano C (nº 69-C). Esdras (Esd 1; 6; 9) NÃO é Tobias: fora.
Texto latino: Nova Vulgata de Tobias (vatican.va, via `C.vulgata()`), só os versículos lidos. Grava `liturgia.md` (locais e datas; texto da CNBB/LEV não copiado).
"""
import html, os, re, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _tobias_comum as C

G = 'mod-liturgia'
LIT = os.path.join(C.CACHE, 'modernos', 'liturgia')
ORIG = os.path.join(C.CACHES_OUTROS[2], 'modernos', 'liturgia')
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
    """'2 Kgs 9:1-4, 17-19; 10:1' -> [(cap, v)] (só 2 Kgs; letras de sub-versículo ignoradas)."""
    ref = re.sub(r'^Tob\s*', '', ref.strip())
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
            mx = re.match(r'^(?:(\d+):)?(\d+)[a-z]*\s*[—–-]\s*(\d+):(\d+)[a-z]*$', seg)  # 30—19:3
            if mx:
                if mx.group(1):
                    cap = int(mx.group(1))
                V = C.vulgata()
                out += [(cap, v) for v in sorted(V[cap]) if v >= int(mx.group(2))]
                cap = int(mx.group(3))
                out += [(cap, v) for v in sorted(V[cap]) if v <= int(mx.group(4))]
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
    for c, v in dict.fromkeys(versiculos(ref)):
        if c in V and v in V[c]:
            por.setdefault(c, []).append(f'{c},{v} {V[c][v]}')
    return por


def pt(x):
    x = re.sub(r'Ord\. Time, Week (\d+), (\w+)', lambda m: f'{SEM.get(m.group(2), m.group(2))} da {m.group(1)}ª semana do Tempo Comum', x)
    x = x.replace('Aug 15: Solemnity: Assumption of the BVMary, Vigil', '15 de agosto, solenidade da Assunção, Missa da Vigília').replace('Aug 15: Assumption of the BVMary, Vigil', '15 de agosto, Assunção, Missa da Vigília').replace('March 25: Annunciation', '25 de março, Anunciação do Senhor').replace('Common of the Blessed Virgin Mary (Advent/Christmas/Lent)', 'Comum de Nossa Senhora (Advento, Natal, Quaresma)')
    x = x.replace('Advent, Dec. 24 (morning Mass)', '24 de dezembro (Advento, Missa da manhã)').replace('March 19: Solemnity: St. Joseph, husband of the BVMary', '19 de março, solenidade de São José').replace('March 19: St. Joseph, Husband of the BVMary', '19 de março, solenidade de São José')
    x = x.replace('34th Sunday in Ord. Time: Christ the King', 'solenidade de Cristo Rei (34º domingo do Tempo Comum)').replace('4th Sunday of Advent', '4º domingo do Advento').replace('11th Sunday in Ordinary Time', '11º domingo do Tempo Comum')
    x = x.replace('Advent, Dec. 22', '22 de dezembro (Advento)').replace(' (resp. - note 2)', ' (como salmo responsorial)')
    x = x.replace('Sunday in Octave of Christmas: Holy Family (Opt. C)', 'Sagrada Família, ano C (opcional)').replace('2nd Sunday in Ordinary Time', '2º domingo do Tempo Comum')
    x = x.replace('4th Sunday of Lent', '4º domingo da Quaresma').replace('7th Sunday in Ordinary Time', '7º domingo do Tempo Comum')
    x = re.sub(r'(\d+)(?:st|nd|rd|th) Week in Ord\. Time, (\w+)', lambda m: f'{SEM.get(m.group(2), m.group(2).lower())} da {m.group(1)}ª semana do Tempo Comum', x)
    x = re.sub(r'(\d+)(?:st|nd|rd|th) Sunday in Ord(?:\.|inary) Time', r'\1º domingo do Tempo Comum', x)
    x = re.sub(r'Lent, Week (\d+), opt\. Mass', r'\1ª semana da Quaresma, Missa opcional (escrutínio)', x)
    x = re.sub(r'Lent, Week (\d+), (Mon|Tues|Wed|Thurs|Fri|Sat|Sun)', lambda m: f'{SEM.get(m.group(2), m.group(2))} da {m.group(1)}ª semana da Quaresma', x).replace(', opt. Mass', ', Missa opcional (escrutínio)')
    x = x.replace('Monday', 'segunda-feira').replace('Tuesday', 'terça-feira').replace('Wednesday', 'quarta-feira').replace('Thursday', 'quinta-feira').replace('Saturday', 'sábado').replace('Friday', 'sexta-feira')
    return x.replace('Ps ', 'Sl ').replace('Mark ', 'Mc ').replace('Luke ', 'Lc ').replace('Prov ', 'Pr ').replace('Tob ', 'Tb ').replace('Eph ', 'Ef ').replace('1 Cor ', '1Cor ').replace('Heb ', 'Hb ')


def main():
    reg = {c: [] for c in C.CAPS}  # cap -> [(rótulo, ref, {cap: textos})]

    def pôr(rot, ref):
        tl = texto_latino(ref)
        for c in tl:
            reg[c].append((rot, ref, tl[c]))

    # Lecionário, dias de semana (ano 2 = par), com salmo e Evangelho
    det = {}
    for r in linhas('1970USL-WeekdaysB.htm'):
        if len(r) >= 7 and r[2].startswith('Tob'):
            det[r[0]] = r
    for r in linhas('Index-Weekdays.htm'):
        if r and r[0].startswith('Tob'):
            ref, dia, ano, num = r[0], r[1], r[2], r[3]
            d2 = det.get(num)
            extra = f'; salmo responsorial {pt(d2[3])}; Evangelho {pt(d2[6])}' if d2 and 'resp' not in dia else ''
            pôr(f'Lecionário da Missa (1981), nº {num}, {pt(dia)}, ano {"par (II)" if ano == "2" else "ímpar (I)" if ano == "1" else "I e II" if "1+2" in ano else ano}{extra}', ref)
    # domingos
    for r in linhas('Index-Sundays.htm'):
        if r and r[0].startswith('Tob'):
            pôr(f'Lecionário dominical, ciclo {r[1]}: {pt(r[2])} («{r[3]}»)', r[0])
    # Ofício das Leituras
    for r in linhas('OfficeOfReadings-Biblical-Index.html'):
        if r and r[0].startswith('Tob'):
            pôr(f'Liturgia das Horas, Ofício das Leituras (vol. e pág. {r[2]}), {pt(r[1])}', r[0])
    extras = {8: 'Rito do Matrimônio e Missa ritual do matrimônio (Comum do Matrimônio no Lecionário, 1ª leitura opcional): Tb 8,4b-8 (a oração de Tobias e Sara), com Tb 7,6-14 (a leitura prolongada). Conferir no Lecionário da CNBB',
          13: 'Liturgia das Horas, Laudes: cântico de Tb 13,1-8 (3ª-feira da 1ª semana do Saltério, segundo a catequese de JP II de 25/07/2001) e Tb 13,8-11.13-14 (Laudes, catequese de 13/08/2003); conferir o dia no Saltério da CNBB. Textos da CNBB/LEV não copiados',
          12: 'Festa dos Santos Arcanjos Miguel, Gabriel e Rafael (29/9): Rafael aparece no Evangelho e nas orações, a 1ª leitura é Dn 7 ou Ap 12; Tb 12,6-13 era a Epístola da festa de São Rafael (24/10, calendário pré-1970); Tb 12,8-9 na esmola da Quaresma (conferir)'}
    n = 0
    for cap in C.CAPS:
        itens = reg[cap]
        if not itens and cap not in extras:
            C.ausente(cap, G, f'Liturgia: Tb {cap} não é lido na Missa (Lecionário de 1981, tabelas de Felix Just) nem no Ofício das Leituras (índice bíblico), nem como cântico das Laudes (Felix Just lista só Ne 2; 8 nas férias da 26ª semana, ano ímpar, e Ne 8 no 3º domingo, ano C).')
            continue
        corpo = []
        for rot, ref, tx in itens:
            corpo.append(f'**{rot}: {ref.replace("Tob", "Tb").replace(":", ",")}**\n\n' + '\n'.join(tx))
        if cap in extras:
            corpo.append(f'**{extras[cap]}** (só a indicação; texto da leitura como acima)')
        C.gravar(cap, 'liturgia', f'Liturgia: onde Tb {cap} é lido (Missa e Liturgia das Horas)',
                 {'Autor': 'Liturgia da Igreja', 'Obra': 'Lecionário da Missa (1981) e Liturgia das Horas (Ofício das Leituras)',
                  'Passagem': f'Tb {cap}: {len(itens)} leitura(s)', 'Edição': 'tabelas de Felix Just, S.J.; texto latino: Nova Vulgata (vatican.va)',
                  'Fonte': 'https://catholic-resources.org/Lectionary/ ; https://catholic-resources.org/LoH/OfficeOfReadings-Biblical-Index.html ; https://www.vatican.va/archive/bible/nova_vulgata/documents/nova-vulgata_vt_thobis_lt.html',
                  'Cobre': f'Tb {cap}: só os versículos lidos em cada ocasião (sub-versículos lidos inteiros); a leitura litúrgica pode cortar o versículo',
                  'Oriental': 'não', 'Língua': 'la (texto) e pt (rótulos traduzidos do inglês)'}, '\n\n'.join(corpo),
                 nota='Os dias são do Lecionário de 1981 (ano par = II; domingos A, B, C). Conferir no Lecionário e na Liturgia das Horas do Brasil (CNBB); o texto da tradução da CNBB tem direitos autorais: não copiado.',
                 uso='só base litúrgica (locais e datas de leitura; texto da Nova Vulgata)')
        n += 1
        print(f'Tb {cap:2d}: {len(itens)} leitura(s)')
    C.gravar_extras(G)
    C.finalizar()
    import _tobias_mod_passagens as P
    P.registrar(G, 'Liturgia (Lecionário e Horas)', [c for c in C.CAPS if reg[c]], f'{n} arquivos; só 3 leituras (Ne 2,1-8 e 8,1-12 nas férias da 26ª semana, ano ímpar; Ne 8,2-10 no 3º domingo, ano C); Ofício das Leituras sem Tobias; conferir no Lecionário da CNBB')
    print(n, 'arquivos')


if __name__ == '__main__':
    main()
