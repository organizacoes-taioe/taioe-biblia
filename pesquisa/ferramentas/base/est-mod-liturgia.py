"""Ester na liturgia (Lecionário da Missa de 1981 e Liturgia das Horas): base por capítulo. Grupo `mod-liturgia`.

    python3 -I -X utf8 pesquisa/ferramentas/base/est-mod-liturgia.py

Fonte dos locais: tabela de Felix Just, S.J. (catholic-resources.org), `Index-Deuterocanonicals.htm` (cache de Judite): Esther C:12,14-16,23-25 (Quaresma, 1ª semana, 5ª-feira,
nº 227), Esth 4,17b-17e.17i-17l (Missas Várias: pela Santa Igreja, pelos cristãos perseguidos, em necessidades públicas) e Esth 4,17b-17g.17l (Comum dos santos). Todas caem
no NOSSO cap. 4 (a oração de Mardoqueu e a de Ester, 4,17a-17kk; Vg 13,8–14,19). Mais as indicações, só marcadas «conferir»: a antífona de entrada «In voluntate tua, Domine,
omnia sunt posita» (Est 13,9-11 Vg = NV 4,17c-17e), Ester como figura de Maria (Comum de N. S.; Glórias de Maria, de S. Afonso: só pista) e a Liturgia das Horas (não consultada).
Texto latino: Nova Vulgata (vatican.va, via `C.vulgata()`), só os versículos lidos. Grava `liturgia.md` (locais e datas; texto da CNBB/LEV não copiado).
"""
import html, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _ester_comum as C
import _ester_mod_passagens as P

G = 'mod-liturgia'
URL = 'https://catholic-resources.org/Lectionary/Index-Deuterocanonicals.htm'
ORDEM = ['17a', '17b', '17c', '17d', '17e', '17f', '17g', '17h', '17i', '17k', '17l', '17m', '17n', '17o', '17p', '17q', '17r', '17s', '17t', '17u', '17v', '17x', '17y', '17z',
         '17aa', '17bb', '17cc', '17dd', '17ee', '17ff', '17gg', '17hh', '17ii', '17kk']


def faixa(a, b):
    return ORDEM[ORDEM.index(a):ORDEM.index(b) + 1]


def linhas():
    p = C.baixar(URL, 'modernos/liturgia/Index-Deuterocanonicals.htm', minimo=1000)
    t = open(p, encoding='utf-8', errors='replace').read()
    for m in re.finditer(r'<tr[^>]*>(.*?)</tr>', t, re.S | re.I):
        yield [re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', c))).strip()
               for c in re.findall(r'<t[dh][^>]*>(.*?)</t[dh]>', m.group(1), re.S | re.I)]


def latim(vs):
    V = C.vulgata()[4]
    return [f'4,{v} {V[v]}' for v in vs if v in V]


PT = [('Lent, Week 1, Thurs', 'Quaresma, 1ª semana, quinta-feira'), ('Various: For the Holy Church: For Persecuted Christians Various: For Public Needs: For the Country, etc. Various Public Circumstances: In Time of Earthquake, etc.',
      'Missas Várias: pela Santa Igreja, pelos cristãos perseguidos; em necessidades públicas (pela pátria, em tempo de terremoto etc.)'),
      ('Common of Holy Men and Women', 'Comum dos santos e santas')]


def pt(x):
    for a, b in PT:
        x = x.replace(a, b)
    return x


if __name__ == '__main__':
    itens = []
    for r in linhas():
        if not r or len(r) < 3 or not re.match(r'^(?:Esth|Esther)\b', r[0]):
            continue
        ref, num, dia = r[0], r[1], r[2]
        if ref.startswith('Esther C:12'):
            vs = ['17q'] + faixa('17bb', '17ff')[:3] + ['17gg', '17hh']  # aproximado: C 12 = 17q; C 14-16 = 17bb-17dd; C 23-25 = 17gg-17hh
            aviso = ' (Felix Just numera pelo grego/NAB: C 12,14-16,23-25; os versículos latinos abaixo são APROXIMADOS: C 12 = 4,17q «Domine mi, qui rex noster es solus»; C 14-16 = 4,17bb-17dd «adiuva me solitariam»; C 23-25 = 4,17gg-17hh; conferir no Lecionário)'
        elif '17b-17e' in ref:
            vs, aviso = faixa('17b', '17e') + ['17i', '17k', '17l'], ''
        else:
            vs, aviso = faixa('17b', '17g') + ['17l'], ''
        itens.append((f'Lecionário da Missa (1981), nº {num}, {pt(dia)}', ref + aviso, latim(vs)))
    itens.append(('Indicação, a conferir: antífona de entrada «In voluntate tua, Domine, omnia sunt posita, et non est qui possit resistere voluntati tuae…» (Est 13,9-11 Vg; introito do 21º domingo depois de Pentecostes no Missal de 1962; conferir o uso no Missal atual)',
                  'Est 4,17c-17e (NV)', latim(['17c', '17d', '17e'])))
    corpo = [f'**{rot}: {ref}**\n\n' + '\n'.join(tx) for rot, ref, tx in itens]
    corpo.append('**Indicação, a conferir:** a Igreja aplica a Ester (que se apresenta ao rei sem ser chamada e é ouvida) a Maria, intercessora: Comum de Nossa Senhora, antífonas e responsórios marianos (ver as pistas); '
                 'Liturgia das Horas: não consultada nesta rodada (conferir os responsórios e o Ofício das Leituras da CNBB). Textos da CNBB/LEV não copiados.')
    C.gravar(4, 'liturgia', 'Liturgia: onde Est 4,17 (orações de Mardoqueu e de Ester) é lido ou cantado (Missa e Liturgia das Horas)',
             {'Autor': 'Liturgia da Igreja', 'Obra': 'Lecionário da Missa (1981), Missal Romano e Liturgia das Horas',
              'Passagem': f'Est 4,17a-17kk (Vg 13,8–14,19): {len(itens) - 1} leitura(s) pelas tabelas + 1 indicação (a conferir)',
              'Edição': 'tabelas de Felix Just, S.J.; texto latino: Nova Vulgata (vatican.va)',
              'Fonte': URL + ' ; ' + C.URL_NV,
              'Cobre': 'Est 4: só os versículos lidos em cada ocasião; a leitura litúrgica pode cortar o versículo',
              'Oriental': 'não', 'Língua': 'la (texto) e pt (rótulos traduzidos do inglês)'}, '\n\n'.join(corpo),
             nota='Os dias são do Lecionário de 1981. Conferir no Lecionário e na Liturgia das Horas do Brasil (CNBB); o texto da tradução da CNBB tem direitos autorais: não copiado. Ester só é lida na Missa neste trecho.',
             uso='só base litúrgica (locais e datas de leitura; texto da Nova Vulgata)')
    for cap in C.CAPS:
        if cap != 4:
            C.ausente(cap, G, f'Liturgia: Est {cap} não é lido na Missa (Lecionário de 1981: só Est 4,17 = Vg 13,8–14,19 e C 12-25, na Quaresma, nas Missas Várias e no Comum dos santos; Felix Just).')
    C.pista(5, G, 'Liturgia/devoção: Ester diante do rei (Vg 15, nosso 5,2a-2p) como figura de Maria, intercessora; ver Santo Afonso de Ligório, Glórias de Maria (pista), e Comum de Nossa Senhora; conferir os textos marianos na Liturgia das Horas (CNBB).')
    C.gravar_extras(G)
    C.finalizar()
    P.registrar(G, 'Liturgia (Lecionário e Horas)', [4], '1 arquivo; Lecionário só Est 4,17 (Quaresma, Missas Várias, Comum); Liturgia das Horas não consultada')
    print('1 arquivo; cap. 4;', len(itens), 'itens')
