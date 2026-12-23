"""Jó na liturgia: Lecionário da Missa (1981) e Ofício dos Defuntos (Matutino). Grupo `mod-liturgia`.

    python3 -I -X utf8 pesquisa/ferramentas/base/jo-mod-liturgia.py

Fontes dos locais: tabelas de Felix Just, S.J. (catholic-resources.org): `Index-Weekdays.htm` (Jó 1; 3; 9; 19; 38 e 40; 42 na 26.ª semana do Tempo Comum, ano par) e `Index-Sundays.htm`
(Jó 7 no 5.º domingo do Tempo Comum, ano B; Jó 38 no 12.º domingo, ano B). Ofício dos Defuntos: as nove lições do Matutino (Breviário Romano), todas de Jó
(7,16-21; 10,1-7; 10,8-12; 13,23-28; 14,1-6; 14,13-16; 17,1-3.11-15; 19,20-27; 10,18-22), lidas do dia 2 de novembro e nas exéquias; indicadas pela tradição litúrgica, NÃO conferidas em edição do Breviário
(conferir; o rito da Liturgia das Horas depois do Concílio usa Jó 7,1-21; 10,1-22; 14,1-22; 17,1-16; 19,1-27 etc. no Ofício das Leituras dos defuntos: a conferir). O responsório «Credo quod Redemptor meus vivit»
(Jó 19,25-27, nas exéquias e na Missa de Requiem) e «Parce mihi, Domine» (Jó 7,16) vão como indicações.
Texto latino: Nova Vulgata (vatican.va, via `C.vulgata()`), só os versículos lidos. O texto da tradução da CNBB tem direitos autorais: não copiado. Grava `liturgia.md`.
"""
import html, os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jo_comum as C
_sp = importlib.util.spec_from_file_location("M", os.path.join(os.path.dirname(os.path.abspath(__file__)), "jo-mod-comum.py"))
M = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(M)

G = 'mod-liturgia'
BASE = 'https://catholic-resources.org/Lectionary/'
ARQ = {'Index-Weekdays': 'modernos/liturgia/Index-Weekdays.htm', 'Index-Sundays': 'modernos/liturgia/Index-Sundays.htm'}
PT = [('Ord. Time, Week 26, Mon', 'Tempo Comum, 26.ª semana, segunda-feira'), ('Ord. Time, Week 26, Tues', 'Tempo Comum, 26.ª semana, terça-feira'), ('Ord. Time, Week 26, Wed', 'Tempo Comum, 26.ª semana, quarta-feira'),
      ('Ord. Time, Week 26, Thurs', 'Tempo Comum, 26.ª semana, quinta-feira'), ('Ord. Time, Week 26, Fri', 'Tempo Comum, 26.ª semana, sexta-feira'), ('Ord. Time, Week 26, Sat', 'Tempo Comum, 26.ª semana, sábado'),
      ('5th Sunday in Ordinary Time', '5.º domingo do Tempo Comum (ano B)'), ('12th Sunday in Ordinary Time', '12.º domingo do Tempo Comum (ano B)')]
OFICIO = ['Job 7:16-21', 'Job 10:1-7', 'Job 10:8-12', 'Job 13:23-28', 'Job 14:1-6', 'Job 14:13-16', 'Job 17:1-3, 11-15', 'Job 19:20-27', 'Job 10:18-22']


def linhas(arq):
    t = open(C.baixar(BASE + arq + '.htm', ARQ[arq], minimo=1000), encoding='utf-8', errors='replace').read()
    for m in re.finditer(r'<tr[^>]*>(.*?)</tr>', t, re.S | re.I):
        yield [re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', c))).strip() for c in re.findall(r'<t[dh][^>]*>(.*?)</t[dh]>', m.group(1), re.S | re.I)]


def versiculos(ref):
    ref = re.sub(r'^Job\s*', '', ref.strip())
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
        if r and re.match(r'^Job\b', r[0]) and len(r) >= 4:
            for c, tx in texto_latino(r[0]).items():
                reg[c].append((f'Lecionário da Missa (1981), nº {r[3]}, {pt(r[1])} (anos pares; o ano ímpar lê outro livro)', r[0], tx))
    for r in linhas('Index-Sundays'):
        if r and re.match(r'^Job\b', r[0]) and len(r) >= 3:
            for c, tx in texto_latino(r[0]).items():
                reg[c].append((f'Lecionário da Missa (1981), nº {r[1]}, {pt(r[2])}', r[0], tx))
    for ref in OFICIO:
        for c, tx in texto_latino(ref).items():
            reg[c].append(('Ofício dos Defuntos, Matutino (lição das nove, Breviário Romano; indicação da tradição, a conferir)', ref, tx))
    extras = {7: 'Responsório «Parce mihi, Domine, nihil enim sunt dies mei» (Jó 7,16): 1.º responsório do Matutino dos Defuntos (indicação da tradição; conferir)',
              19: 'Responsório «Credo quod Redemptor meus vivit» (Jó 19,25-27): exéquias e Missa de Requiem; e Jó 19,1.23-27a como 1.ª leitura da Missa pelos defuntos e da Comemoração dos Fiéis Defuntos, 2 de novembro (Lecionário de 1981, Missas pelos defuntos: conferir o número e as leituras alternativas)',
              14: 'Jó 14,1-6 e 14,13-16: lições do Matutino dos Defuntos; Jó 14,1-3.5-6 também entre as leituras propostas para a Missa pelos defuntos (conferir no Lecionário de 1981)',
              10: 'Jó 10,1-12.18-22: três lições do Matutino dos Defuntos (conferir)',
              17: 'Jó 17,1-3.11-15: lição do Matutino dos Defuntos (conferir)',
              13: 'Jó 13,23-28: lição do Matutino dos Defuntos (conferir)'}
    n = 0
    for cap in C.CAPS:
        itens = reg[cap]
        if not itens and cap not in extras:
            C.ausente(cap, G, f'Liturgia: Jó {cap} não é lido na Missa dominical nem ferial (Lecionário de 1981: só Jó 1, 3, 7, 9, 19, 38, 40, 42 em 26.ª semana, 5.º e 12.º domingos B) nem no Matutino dos Defuntos (Jó 7, 10, 13, 14, 17, 19).')
            continue
        corpo = []
        for rot, ref, tx in itens:
            corpo.append(f'**{rot}: {ref.replace("Job ", "Jó ").replace(":", ",")}**\n\n' + '\n'.join(tx))
        if cap in extras:
            corpo.append(f'**{extras[cap]}** (só a indicação)')
        C.gravar(cap, 'liturgia', f'Liturgia: onde Jó {cap} é lido ou cantado (Missa e Ofício dos Defuntos)',
                 {'Autor': 'Liturgia da Igreja', 'Obra': 'Lecionário da Missa (1981) e Ofício dos Defuntos (Matutino)',
                  'Passagem': f'Jó {cap}: {len(itens)} leitura(s) pelas tabelas e pelo Ofício; indicações marcadas «conferir»',
                  'Edição': 'tabelas de Felix Just, S.J. (catholic-resources.org); texto latino: Nova Vulgata (vatican.va)', 'Fonte': BASE + 'Index-Weekdays.htm ; ' + BASE + 'Index-Sundays.htm ; ' + C.URL_NV,
                  'Cobre': f'Jó {cap}: só os versículos lidos em cada ocasião (sub-versículos lidos inteiros)', 'Oriental': 'não', 'Língua': 'la (texto) e pt (rótulos traduzidos do inglês)'},
                 '\n\n'.join(corpo),
                 nota='Os dias são do Lecionário de 1981 (as tabelas de Felix Just). O Ofício dos Defuntos e a Missa pelos defuntos vão como indicação da tradição (conferir no Breviário e no Lecionário do Brasil, CNBB); o texto da CNBB tem direitos autorais: não copiado.',
                 uso='só base litúrgica (locais e datas de leitura; texto da Nova Vulgata)')
        n += 1
        print(f'Jó {cap:2d}: {len(itens)} leitura(s)')
    C.gravar_extras(G)
    C.finalizar()
    M.registrar(G, 'Liturgia (Lecionário e Ofício dos Defuntos)', [c for c in C.CAPS if reg[c] or c in extras], f'{n} arquivos; Lecionário (26.ª semana ano par; 5.º e 12.º domingos B) e Matutino dos Defuntos (indicação, a conferir); Liturgia das Horas não varrida')
    print(n, 'arquivos')


if __name__ == '__main__':
    main()
