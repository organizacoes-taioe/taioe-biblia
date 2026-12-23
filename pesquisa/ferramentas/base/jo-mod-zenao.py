"""São Zenão de Verona, Tractatus (PL 11, idno 6894 do Corpus Corporum): o Tratado XV, «De Job», e o VI, «De Patientia»; e São Máximo de Turim (PL 57). Grupo `mod`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/jo-mod-zenao.py

- Tratado XV «De Job» (Zenão, Livro I): cortado por blocos de página da PL (marca [col. …]), cada bloco no capítulo de Jó que as notas de Migne («(Job. I, 8)») ou a frase da
  Vulgata indicam; o bloco sem indício fica no último capítulo visto (o tratado segue o livro em ordem). Arquivo `zenao-tratado-15-de-job.md` (APROXIMADO).
- Tratado VI «De Patientia»: só os blocos com citação de Migne ou frase da Vulgata de Jó (a paciência de Jó é um exemplo entre outros). Arquivo `zenao-tratado-6-de-patientia.md`.
- Máximo de Turim: passagens por citação/frase (jo-mod-comum.py). Arquivo `maximo-de-turim-passagens-sobre-iob.md`.
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jo_comum as C
_sp = importlib.util.spec_from_file_location("M", os.path.join(os.path.dirname(os.path.abspath(__file__)), "jo-mod-comum.py"))
M = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(M)

G = 'mod-zenao'
IDNO = 6894
URL = 'https://mlat.uzh.ch/browser/cps_2.ZenVer.Tractat'


def blocos(L, a, b):
    """Divide L[a:b] em blocos de página: [(início, fim)]."""
    marcas = [i for i in range(a, b) if C.COL_RE.match(L[i].strip())]
    if not marcas or marcas[0] != a:
        marcas = [a] + marcas
    marcas.append(b)
    return [(marcas[k], marcas[k + 1]) for k in range(len(marcas) - 1) if marcas[k + 1] > marcas[k]]


def cap_do_bloco(L, a, b):
    txt = '\n'.join(L[a:b])
    caps = []
    for l in L[a:b]:
        if M.NOTALIN.match(l):
            m = M.CIT.search(l)
            if m:
                try:
                    caps.append(M.num(m.group(1)))
                except Exception:  # noqa
                    pass
    caps = [c for c in caps if c in C.CAPS]
    if caps:
        return caps[0], 'nota de Migne'
    r = M.por_vulgata(L[a:b])
    return (r[0], 'frase da Vulgata') if r else (None, '')


def gravar(L, por_cap, arquivo, titulo, passagem, cobre, nota):
    for cap in C.CAPS:
        trechos = por_cap.get(cap)
        if not trechos:
            C.ausente(cap, G, f'Zenão ({passagem}): nenhum bloco do tratado cai em Jó {cap}.')
            continue
        corpo = '\n\n'.join(f'**[Zenão, {passagem}, PL 11, col. {C.ultima_col(L, a) or "?"}; achado por {via}]**\n\n' + C.cortar(L, a, b) for a, b, via in trechos)
        C.gravar(cap, arquivo, f'{titulo}: Jó {cap}',
                 {'Autor': 'São Zenão de Verona (†c. 371)', 'Obra': f'Tractatus, {passagem}', 'Passagem': f'Jó {cap}: {len(trechos)} bloco(s) de página da PL',
                  'Edição': 'PL 11 (Migne; texto do Corpus Corporum); as colunas estão no rótulo de cada trecho', 'Fonte': f'{URL} (idno {IDNO})',
                  'Cobre': cobre, 'Oriental': 'não', 'Língua': 'la'}, corpo, nota=nota)
        print(f'  {arquivo} Jó {cap}: {len(trechos)} bloco(s)')


if __name__ == '__main__':
    L = C.cc_linhas(IDNO)
    ini = next(i for i, x in enumerate(L) if re.search(r'TRACTATUS XV\. De Job', x))
    fim = next(i for i, x in enumerate(L) if i > ini and re.search(r'TRACTATUS XVI\. De Susanna', x))
    t6 = next(i for i, x in enumerate(L) if re.search(r'TRACTATUS VI\. De Patientia', x))
    t7 = next(i for i, x in enumerate(L) if i > t6 and re.search(r'TRACTATUS VII\. De Humilitate', x))
    # XV: forward-fill
    por_cap, atual = {}, 1
    for a, b in blocos(L, ini, fim):
        c, via = cap_do_bloco(L, a, b)
        if c:
            atual = c
        else:
            via = 'sequência do tratado'
        por_cap.setdefault(atual, []).append((a, b, via))
    gravar(L, por_cap, 'zenao-tratado-15-de-job', 'São Zenão de Verona, Tratado XV, De Job', 'Tractatus I, 15 (De Job)',
           'Jó %s: o trecho do tratado (por blocos de página da PL; o bloco sem indício cai no capítulo anterior)'.replace('%s', 'do capítulo'),
           'Tratado inteiro sobre Jó (Livro I, 15; PL 11, 440–): cortado por blocos de página; o capítulo vem das notas de Migne «(Job. N, v)» ou da frase da Vulgata, e o bloco sem indício fica no último capítulo visto: APROXIMADO. Uma pista: Migne numera o tratado XV; a edição crítica (Löfstedt, CCSL 22) é I, 15.')
    n15 = len(por_cap)
    C.pista(2, G, 'Zenão, Tractatus I, 15 (De Job): o tratado todo gira em Jó 1–2 (a tentação, as perdas, as úlceras: «plaga inimici… ulceribus», Jó 2,7) e depois passa a Cristo no deserto (Mt 4); está inteiro em zenao-tratado-15-de-job.md do cap. 1 (o corte por blocos pôs tudo ali: as notas de Migne só citam Jó 1). Para Jó 2, ler o fim do arquivo do cap. 1.')
    por_cap6 = {}
    for a, b in blocos(L, t6, t7):
        c, via = cap_do_bloco(L, a, b)
        if c:
            por_cap6.setdefault(c, []).append((a, b, via))
    gravar(L, por_cap6, 'zenao-tratado-6-de-patientia', 'São Zenão de Verona, Tratado VI, De Patientia (passagens sobre Jó)', 'Tractatus I, 6 (De Patientia)',
           'Jó do capítulo: só os blocos de página do tratado com citação de Migne ou frase da Vulgata',
           'A paciência de Jó é um exemplo no tratado; só entram os blocos que citam Jó por nota de Migne ou frase da Vulgata (APROXIMADO).')
    C.gravar_extras(G)
    C.finalizar()
    M.registrar(G, 'São Zenão de Verona, Tractatus (XV De Job; VI De Patientia)', sorted(set(por_cap) | set(por_cap6)), f'XV: {n15} caps; VI: {len(por_cap6)} caps; cortes por blocos de página, APROXIMADO')
    print(sorted(por_cap), sorted(por_cap6))
    M.rodar('mod-maximo', 'maximo-de-turim-passagens-sobre-iob', 'São Máximo de Turim, passagens sobre Jó',
            'São Máximo de Turim (†c. 420) e pseudo-Máximo', 'Máximo', {7651: ('Expositiones de capitulis evangeliorum', 57), 7652: ('Homiliae', 57), 7653: ('Sermones', 57), 7648: ('[pseudo-Máximo] Sermones', 57)}, por_obra=10)
