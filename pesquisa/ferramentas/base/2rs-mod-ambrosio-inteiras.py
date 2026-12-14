"""Santo Ambrósio, obras com trechos exatos sobre II Reis: De Elia et jejunio (21358), De mysteriis (6971) e De sacramentis (6976). Grupo `mod-ambrosio-inteiras`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2rs-mod-ambrosio-inteiras.py

Diferente de I Reis, Ambrósio não tem tratado inteiro sobre II Reis. Estas três obras têm parágrafos numerados (§), e aqui se cortam exatamente os §§ que tratam de II Reis,

  - De mysteriis (PL 16, col. 389–410): Naamã no Jordão como figura do batismo (caput III, §§ 16–18; cap. 5);
  - De sacramentis (PL 16, col. 417–462): Naamã (cap. 5) e o machado de Eliseu (cap. 6), blocos por palavra-chave;
  - De Elia et ieiunio (PL 14, col. 697–728): Elias raptado no carro (§§ 3–4, cap. 2); Eliseu e as ervas amargas (§§ 18 e 40, cap. 4).
Cortes: parágrafos numerados escolhidos à mão (De Elia, De mysteriis) e blocos por palavra-chave (De sacramentis). Arquivo: ambrosio-<obra>-trechos.md.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2reis_comum as C
import _2reis_mod_passagens as P

G = 'mod-ambrosio-inteiras'
OBRAS = [
    (21358, 'ambrosio-de-elia-et-ieiunio', 'De Elia et ieiunio', 14, 'PL 14, 697–728', 'https://mlat.uzh.ch/browser/cps_2.AmbMed.DeElEtJ'),
    (6971, 'ambrosio-de-mysteriis', 'De mysteriis', 16, 'PL 16, 389–410', 'https://mlat.uzh.ch/browser?text=6971'),
    (6976, 'ambrosio-de-sacramentis', 'De sacramentis', 16, 'PL 16, 417–462', 'https://mlat.uzh.ch/browser?text=6976'),
]
NUM = re.compile(r'^\s*(\d+)\.\s*$')
CAPUT = re.compile(r'^\s*CAPUT ([IVXL]+)\.?')
NAAMAN = re.compile(r'Naaman|IV Reg\. V\b|puella .{0,30}captiv')
MACHADO = re.compile(r'ferrum natavit|ferrum de securi|ferrum securis|IV Reg\. VI, 6')
ELIAS_FOGO = re.compile(r'curru raptus|IV Reg\. II\b')


def paragrafos(L):
    """[(n, caput, a, b)]: § n, capítulo (caput) e linhas [a, b) do corpo (sem as notas de Migne ao pé)."""
    marcas, caput = [], ''
    for i, l in enumerate(L):
        m = CAPUT.match(l)
        if m:
            caput = m.group(1)
        m = NUM.match(l)
        if m:
            marcas.append((int(m.group(1)), caput, i))
    out = []
    for k, (n, c, i) in enumerate(marcas):
        e = marcas[k + 1][2] if k + 1 < len(marcas) else len(L)
        for j in range(i + 1, e):
            if re.match(r'^\s*_{5,}', L[j]) or CAPUT.match(L[j]):
                e = j
                break
        out.append((n, c, i, e))
    return out


def por_paragrafo(L, quais):
    """§§ dados como {(caput, n)}: [(rótulo, a, b)]."""
    return [(f'caput {c}, § {n}', a + 1, b) for n, c, a, b in paragrafos(L) if (c, n) in quais]


def por_regex(L, rx):
    """Blocos (entre linhas em branco) que casam rx; blocos a menos de 8 linhas se fundem."""
    blocos = []
    for i, l in enumerate(L):
        if rx.search(l) and not P.NOTA_RE.match(l) and not P.NOTALIN.match(l):
            a, b = P.chunk(L, i)
            if blocos and a - blocos[-1][1] < 8:
                blocos[-1] = (blocos[-1][0], max(b, blocos[-1][1]))
            elif not blocos or a > blocos[-1][1]:
                blocos.append((a, b))
    return [(f'linhas {a}–{b}', a, b + 1) for a, b in blocos]


# (idno, cap, seletor)
PLANO = [
    (21358, 2, lambda L: por_paragrafo(L, {('II', 3), ('III', 4)})),
    (21358, 4, lambda L: por_paragrafo(L, {('VI', 18), ('XI', 40)})),
    (6971, 5, lambda L: por_paragrafo(L, {('III', 16), ('III', 17), ('III', 18)})),
    (6976, 5, lambda L: por_regex(L, NAAMAN)),
    (6976, 6, lambda L: por_regex(L, MACHADO)),
    (6976, 2, lambda L: por_regex(L, ELIAS_FOGO)),
]
INFO = {o[0]: o for o in OBRAS}


def main():
    achados = {}
    for idno, cap, sel in PLANO:
        L = P.garantir(idno)
        tr = sel(L)
        print(INFO[idno][2], 'cap', cap, [t[0] for t in tr])
        if tr:
            achados.setdefault(cap, {})[idno] = tr
    nn = 0
    for cap in C.CAPS:
        d = achados.get(cap)
        if not d:
            C.ausente(cap, G, f'Ambrósio (De Elia et ieiunio, De mysteriis, De sacramentis): nenhum § trata de 2 Rs {cap}.')
            continue
        for idno, lst in d.items():
            _, arq, nome, vol, ed, url = INFO[idno]
            L = C.cc_linhas(idno)
            partes = []
            for rot, a, b in lst:
                col = C.ultima_col(L, a)
                partes.append(f'**[Ambrósio, {nome}, {rot}' + (f', col. {col}' if col else '') + ']**\n\n' + C.cortar(L, a, b))
            nn += 1
            C.gravar(cap, arq + '-trechos', f'Santo Ambrósio, {nome}: trechos sobre 2 Rs {cap}',
                     {'Autor': 'Santo Ambrósio de Milão (c. 340–397)', 'Obra': nome,
                      'Passagem': f'2 Rs {cap}: ' + '; '.join(r for r, *_ in lst),
                      'Edição': f'{ed} (Migne, Patrologia Latina; texto do Corpus Corporum; colunas no rótulo)',
                      'Fonte': f'{url} (Corpus Corporum, idno {idno})',
                      'Cobre': f'só os trechos da obra que tratam de 2 Rs {cap} (parágrafos numerados escolhidos à mão ou blocos achados por palavra-chave)',
                      'Oriental': 'não', 'Língua': 'la'}, '\n\n'.join(partes),
                     nota='Ambrósio cita a Vulgata «IV Reg.»; a numeração só difere da NV em 11,21–12,22. De Elia et ieiunio: o tratado é sobre o jejum e Elias/Eliseu entram como exemplo. De sacramentis: livros I–VI, numeração dos §§ reinicia a cada livro; blocos achados por palavra-chave (Naamã, o machado, o fogo de Elias), aproximados.')
            print(f'2 Rs {cap:2d}: {nome}: {len(lst)} trecho(s)')
    C.gravar_extras(G)
    C.finalizar()
    print(nn, 'arquivos')


if __name__ == '__main__':
    main()
