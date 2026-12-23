"""Sulpício Severo, Chronica II, 17–19 e adiante, até Matatias (PL 20, col. 0139C–): reconta o que corresponde a 2 Mc 3–5 (Seleuco, Onias, Jasão, Menelau, Antíoco Epífanes); de Matatias em diante é 1 Mc (fora). Grupo `mod-sulpicio`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2mc-mod-sulpicio.py

Corpus Corporum idno 7098 (já em cache). Corte: o texto de II, 18–26 em janelas de 4 linhas, atribuídas por sequência, e juntadas por capítulo (trechos inteiros, sem resumir); o capítulo de II Macabeus é atribuído pela sequência (C.atribuir_dp,
palavras-chave KW_LAT dos 16 capítulos; o capítulo nunca recua): APROXIMADO. Uma seção que cobre vários capítulos vai ao primeiro. Arquivo: sulpicio-chronica-ii.md.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2macabeus_comum as C
import _2macabeus_mod_passagens as P

G = 'mod-sulpicio'
if __name__ == '__main__':
    L = P.garantir(7098)
    i2 = next(i for i, x in enumerate(L) if 'LIBER SECUNDUS' in x)
    marcas = [(i, x.strip()) for i, x in enumerate(L) if i > i2 and re.fullmatch(r'\s+[IVXL]+\.\s*', x)]
    nums = {C.romano(m.rstrip('.')): i for i, m in marcas}
    ini = nums[17]
    fim = next(i for i in range(ini, nums[27]) if re.search(r'Matt?h?ath', L[i]))  # daqui em diante é 1 Mc (Matatias)
    kw = {c: v for c, v in C.KW_LAT.items() if 3 <= c <= 15}
    # janelas de 4 linhas de texto; o DP (capítulo nunca recua) atribui cada janela; janelas seguidas do mesmo capítulo formam um trecho
    idx = [i for i in range(ini, fim) if L[i].strip() and not C.COL_RE.match(L[i].strip())]
    jan = [idx[k:k + 4] for k in range(0, len(idx), 4)]
    caps = C.atribuir_dp([' '.join(L[i] for i in j) for j in jan], kw=kw, primeiro=3)
    por = {}
    for j, cap in zip(jan, caps):
        if por.get(cap) and j[0] - por[cap][-1][1] <= 6:
            por[cap][-1][1] = j[-1]
        else:
            por.setdefault(cap, []).append([j[0], j[-1]])
    print({c: [(a, b) for a, b in v] for c, v in por.items()})
    sec = None
    n_arq = 0
    for cap in C.CAPS:
        itens = por.get(cap)
        if not itens:
            C.ausente(cap, G, f'Sulpício Severo, Chronica II 18–26: nenhuma seção atribuída a 2 Mc {cap} (a narrativa resume o livro; ver os outros capítulos).')
            continue
        partes, cols = [], []
        for a, b in itens:
            col = C.ultima_col(L, a)
            cols.append(col)
            sn = max(n for n, i in nums.items() if i <= a)
            partes.append(f'**[Sulpício Severo, Chronica II, §{sn} (linha), PL 20, col. {col}]**\n\n' + C.cortar(L, a, b + 1))
        C.gravar(cap, 'sulpicio-severo-chronica-ii', f'Sulpício Severo, Chronica II: II Macabeus {cap}',
                 {'Autor': 'Sulpício Severo (c. 363–c. 425)', 'Obra': 'Chronica (Historia sacra), livro II, §17 e seguintes, até Matatias',
                  'Passagem': f'2 Mc {cap}: Chronica II, §' + ', '.join(sorted({str(max(n for n, i in nums.items() if i <= a)) for a, b in itens})),
                  'Edição': 'PL 20, col. 0139D–0144B (Migne; texto do Corpus Corporum)', 'Fonte': C.cc_url(7098),
                  'Cobre': f'2 Mc {cap}: seção(ões) inteira(s) da Chronica que reconta este trecho (atribuição por sequência e palavras-chave: aproximado; uma seção pode cobrir vários capítulos)',
                  'Oriental': 'não', 'Língua': 'la'}, '\n\n'.join(partes),
                 nota='Sulpício resume a história de Seleuco a Antíoco Epífanes (Onias, Jasão, Menelau), em parte de 2 Mc 3–5; o corte pára em Matatias (1 Mc). Atribuição do capítulo por sequência: APROXIMADA.')
        n_arq += 1
    C.gravar_extras(G)
    C.finalizar()
    P.registrar(G, 'Sulpício Severo, Chronica II', [c for c in C.CAPS if por.get(c)], f'{n_arq} arquivos; seções por sequência (APROXIMADO)')
