"""Os Padres latinos sobre o livro dos Paralipômenos como um todo (1 e 2 Cr juntos), por obra. Grupo `mod-livro`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1cr-mod-livro.py

Varre as mesmas obras dos scripts 1cr-mod-{agostinho,gregorio,ambrosio,jeronimo,padres,medievais} atrás de parágrafos que nomeiam o livro («Paralipomenon», «Paralipomena», «Paralip.») sem citação de capítulo
(as citações «I Par. N» já estão nos arquivos de cada capítulo): título do livro, «livro dos dias», o que ele guarda («epitome do Antigo Testamento», Jerônimo, Ep. 53), o cânon, as listas de nomes.
Grava no cap. 1 (início do livro) `padres-sobre-o-livro-dos-paralipomenos.md`. Máximo de 2 trechos por obra; corte por parágrafo (~2000 caracteres). APROXIMADO: o parágrafo pode tratar também de 2 Cr.
"""
import importlib.util, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import _1cronicas_comum as C
import _1cronicas_mod_passagens as P

G = 'mod-livro'
RX = re.compile(r'Paralipomen\w*|Paralipom\w+|libri? dierum|Verba dierum|Dabre Aiamim|Dibre Haiamim', re.I)


def obras():
    out = {}
    for k in ('agostinho', 'gregorio', 'ambrosio', 'jeronimo', 'padres', 'medievais'):
        sp = importlib.util.spec_from_file_location('m' + k, os.path.join(AQUI, f'1cr-mod-{k}.py'))
        m = importlib.util.module_from_spec(sp)
        sp.loader.exec_module(m)
        for i, v in m.OBRAS.items():
            out.setdefault(i, v)
    return out


if __name__ == '__main__':
    O = obras()
    partes, vols, ids = [], set(), set()
    n = 0
    for idno, (nome, vol) in O.items():
        L = P.garantir(idno)
        ach = []
        i = 0
        while i < len(L):
            if not L[i].strip():
                i += 1
                continue
            j = i
            while j + 1 < len(L) and L[j + 1].strip():
                j += 1
            blk = L[i:j + 1]
            if not (P.NOTA_RE.match(blk[0]) or P.NOTALIN.match(blk[0])):
                txt = re.sub(r'\s+', ' ', re.sub(r'\[col\. \w+\]', ' ', ' '.join(x.strip() for x in blk)))
                if RX.search(txt) and not P.CIT.search(txt):
                    a, b = P.chunk(L, i)
                    a, b = P.recorte(L, a, b, i, 2000)
                    ach.append((a, b))
            i = j + 1
        vistos = []
        for a, b in ach:
            if any(not (b < x or a > y) for x, y in vistos):
                continue
            vistos.append((a, b))
            if len(vistos) >= 2:
                break
        for a, b in vistos:
            col = C.ultima_col(L, a)
            partes.append((vol, idno, a, f'**[{nome}, PL {vol}' + (f', col. {col}' if col else '') + ']**\n\n' + C.cortar(L, a, b + 1)))
            vols.add(vol)
            ids.add(idno)
            n += 1
    partes.sort(key=lambda t: (str(t[0]), t[1], t[2]))
    C.gravar(1, 'padres-sobre-o-livro-dos-paralipomenos', 'Padres latinos: o que dizem do livro dos Paralipômenos (1 e 2 Cr)',
             {'Autor': 'Vários Padres e medievais latinos (Agostinho, Gregório, Ambrósio, Jerônimo, Tertuliano a Isidoro, Alcuíno a Pedro de Blois)', 'Obra': 'passagens que nomeiam o livro «Paralipomenon» sem citar capítulo',
              'Passagem': f'o livro dos Paralipômenos como um todo; {n} trecho(s)', 'Edição': ' e '.join(f'PL {v}' for v in sorted(vols, key=str)) + ' (Migne; texto do Corpus Corporum; colunas no rótulo)',
              'Fonte': 'https://mlat.uzh.ch/ (Corpus Corporum, PL): idno ' + ', '.join(str(x) for x in sorted(ids)),
              'Cobre': 'só parágrafos que nomeiam o livro dos Paralipômenos (título, cânon, o que guarda, listas de nomes), sem citação de capítulo', 'Oriental': 'não', 'Língua': 'la'},
             '\n\n'.join(p[3] for p in partes),
             nota='Corte APROXIMADO por palavra: o parágrafo pode tratar de 1 e 2 Cr juntos (os Padres chamam o livro de «Paralipomenon», um só) ou de outro assunto. Não é comentário a nenhum capítulo.')
    for cap in C.CAPS:
        if cap != 1:
            C.ausente(cap, G, 'Mencões ao livro como um todo ficam só no cap. 1 (padres-sobre-o-livro-dos-paralipomenos.md).')
    C.gravar_extras(G)
    C.finalizar()
    print(n, 'trechos de', len(ids), 'obras')
