"""II Macabeus na liturgia (Lecionário da Missa de 1981): base por capítulo. Grupo `mod-liturgia`.

    python3 -I -X utf8 pesquisa/ferramentas/base/2mc-mod-liturgia.py

Fonte dos locais: tabela de Felix Just, S.J. (catholic-resources.org), `Index-Deuterocanonicals.htm` (no cache de Judite, reaproveitado): 2 Mc 1,10-15.41-43.54-57.62-63 (2.ª-feira),
2,15-29 (5.ª), 4,36-37.52-59 (6.ª), 6,1-13 (sáb.) da 33.ª semana do Tempo Comum (anos ímpares e pares: a 1.ª leitura da Missa é a mesma), 2,49-52.57-64 (Missas diversas: pela Igreja perseguida),
4,52-59 (Dedicação do altar). Texto latino: Nova Vulgata (vatican.va, via `C.vulgata()`), só os versículos lidos. A Liturgia das Horas (
e a memória dos Sete Irmãos Macabeus, 1.º de agosto, que é de 2 Mc) NÃO foi varrida: indicações «conferir» (fora das tabelas). Grava `liturgia.md` (locais e datas; texto da CNBB/LEV não copiado).
"""
import html, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2macabeus_comum as C
import _2macabeus_mod_passagens as P

G = 'mod-liturgia'
URL = 'https://catholic-resources.org/Lectionary/Index-Deuterocanonicals.htm'


def linhas():
    p = C.baixar(URL, 'modernos/liturgia/Index-Deuterocanonicals.htm', minimo=1000)
    t = open(p, encoding='utf-8', errors='replace').read()
    for m in re.finditer(r'<tr[^>]*>(.*?)</tr>', t, re.S | re.I):
        yield [re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', c))).strip()
               for c in re.findall(r'<t[dh][^>]*>(.*?)</t[dh]>', m.group(1), re.S | re.I)]


def versiculos(ref):
    ref = re.sub(r'^(?:2 ?Macc?|2 Maccabees)\s*', '', re.sub(r'\(.*?\)', '', ref).strip())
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


PT = [('32nd Sunday in Ordinary Time', '32.º domingo do Tempo Comum (ano C)'), ('Masses for the Dead', 'Missas pelos defuntos (e Comemoração dos Fiéis Defuntos, 2 de novembro)'), ('Common of Martyrs', 'Comum dos mártires'), ('Ord. Time, Week 33, Mon', 'Tempo Comum, 33.ª semana, segunda-feira'), ('Ord. Time, Week 33, Tues', 'Tempo Comum, 33.ª semana, terça-feira'),
      ('Ord. Time, Week 33, Wed', 'Tempo Comum, 33.ª semana, quarta-feira'), ('Ord. Time, Week 33, Thurs', 'Tempo Comum, 33.ª semana, quinta-feira'),
      ('Ord. Time, Week 33, Fri', 'Tempo Comum, 33.ª semana, sexta-feira'), ('Ord. Time, Week 33, Sat', 'Tempo Comum, 33.ª semana, sábado'),
      ('Various: For the Holy Church: For Persecuted Christians', 'Missas diversas: pela santa Igreja: pelos cristãos perseguidos'), ('Rituals: Dedication of an Altar', 'Rituais: Dedicação de um altar')]


def pt(x):
    for a, b in PT:
        x = x.replace(a, b)
    return re.sub(r'\s+', ' ', x).strip()


def main():
    reg = {c: [] for c in C.CAPS}
    for r in linhas():
        if r and re.match(r'^2 Macc', r[0]) and len(r) >= 3:
            ref, num, dia = r[0], r[1], r[2] if not r[2].isdigit() else r[3]
            tl = texto_latino(ref)
            for c in tl:
                reg[c].append((f'Lecionário da Missa (1981), nº {num}, {pt(dia)}', ref, tl[c]))
    extras = {
        6: 'Liturgia das Horas: NÃO varrida; conferir o Ofício das Leituras da 33.ª semana (2 Mc 6,18-31, Eleazar) e a memória dos Santos Macabeus (1.º de agosto: sai do calendário romano atual, mas consta do Martirológio Romano); texto da CNBB/LEV não copiado',
        7: 'Liturgia das Horas: NÃO varrida; conferir a 33.ª semana do Tempo Comum (2 Mc 7,1.20-31, a mãe e os sete irmãos, na quarta-feira; 2 Mc 7,1-2.9-14 no 32.º domingo do Tempo Comum, ano C) e a memória dos Santos Macabeus (1.º de agosto; Martirológio Romano); homilias patrísticas no Ofício das Leituras',
        12: 'Liturgia das Horas e Missa dos Fiéis Defuntos (2 de novembro): 2 Mc 12,43-46 é uma das leituras propostas para a Comemoração; NÃO varridas as Horas: conferir',
        15: 'Liturgia das Horas: NÃO varrida; conferir o Comum dos mártires e as festas dos anjos e dos santos intercessores (2 Mc 15,12-16: Onias e Jeremias)'}
    n = 0
    for cap in C.CAPS:
        itens = reg[cap]
        if not itens and cap not in extras:
            C.ausente(cap, G, f'Liturgia: 2 Mc {cap} não é lido na Missa (Lecionário de 1981: só 2 Mc 1, 2, 4 e 6 na 33.ª semana do Tempo Comum e nas Missas rituais/diversas; Felix Just).')
            continue
        corpo = []
        for rot, ref, tx in itens:
            corpo.append(f'**{rot}: {ref.replace("2 Macc", "2 Mc").replace(":", ",")}**\n\n' + '\n'.join(tx))
        if cap in extras:
            corpo.append(f'**{extras[cap]}** (só a indicação)')
        C.gravar(cap, 'liturgia', f'Liturgia: onde 2 Mc {cap} é lido ou cantado (Missa e Liturgia das Horas)',
                 {'Autor': 'Liturgia da Igreja', 'Obra': 'Lecionário da Missa (1981) e Liturgia das Horas',
                  'Passagem': f'2 Mc {cap}: {len(itens)} leitura(s) pelas tabelas; indicações marcadas «conferir»' if itens else f'2 Mc {cap}: só indicação, a conferir',
                  'Edição': 'tabelas de Felix Just, S.J.; texto latino: Nova Vulgata (vatican.va)', 'Fonte': URL + ' ; ' + C.URL_NV,
                  'Cobre': f'2 Mc {cap}: só os versículos lidos em cada ocasião (sub-versículos lidos inteiros); a leitura litúrgica pode cortar o versículo',
                  'Oriental': 'não', 'Língua': 'la (texto) e pt (rótulos traduzidos do inglês)'}, '\n\n'.join(corpo),
                 nota='Os dias são do Lecionário de 1981. Conferir no Lecionário e na Liturgia das Horas do Brasil (CNBB); o texto da tradução da CNBB tem direitos autorais: não copiado.',
                 uso='só base litúrgica (locais e datas de leitura; texto da Nova Vulgata)')
        n += 1
        print(f'2 Mc {cap:2d}: {len(itens)} leitura(s)')
    C.gravar_extras(G)
    C.finalizar()
    P.registrar(G, 'Liturgia (Lecionário e Horas)', [c for c in C.CAPS if reg[c] or c in extras], f'{n} arquivos; Lecionário: 2 Mc 6, 7 (33.ª semana), 12 (Fiéis Defuntos) e missas diversas; Horas por indicação (conferir na CNBB)')
    print(n, 'arquivos')


if __name__ == '__main__':
    main()
