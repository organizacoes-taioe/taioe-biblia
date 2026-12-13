"""Pseudo-Jerônimo, Quaestiones Hebraicae in libros Regum: «In librum III Regum» (PL 23, 1345–1360), comentário contínuo a I Reis. Grupo `mod-jeronimo-quaest`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1rs-mod-jeronimo-quaestiones.py

Fonte: Corpus Corporum, idno 7140 (PL 23, ed. Migne; cache copiado do cache do Rute). A obra NÃO é de Jerônimo: Migne a atribui a um Hebraeus anônimo
(tradições judaicas, que Rábano Mauro cita); as primeiras linhas trazem a Admonitio de Martianay (omitida aqui). O trecho «IN LIBRUM III REGUM»
vai da linha «IN LIBRUM III REGUM.» à «IN LIBRUM I PARALIPOMENON.»; cada entrada começa com «[N]» + o lema da Vulgata. Capítulo de cada entrada: as notas de Migne «N: (Cap. XIII.--Vers. 1.)» (capítulo da Vulgata onde ele muda); as entradas sem nota herdam o capítulo anterior.
Capítulos sem entrada ficam como ausentes. APROXIMADO (conferir na fonte).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1reis_comum as C
import _1reis_mod_passagens as P

IDNO = 7140


def main():
    L = P.garantir(IDNO)
    ini = next(i for i, l in enumerate(L) if l.strip() == 'IN LIBRUM III REGUM.')
    fim = next(i for i, l in enumerate(L) if l.strip() == 'IN LIBRUM I PARALIPOMENON.')
    # entradas: linhas «[N]texto» fora dos blocos de nota
    ent = [i for i in range(ini, fim) if re.match(r'^\[\d+\]', L[i]) and not re.match(r'^\s*\d+: \(', L[i])]
    # a Admonitio fica antes da 1ª entrada de lema; começa na 1ª entrada cujo lema bate com 1 Rs 1,1
    caps = []
    prev = 1
    for k, i in enumerate(ent):
        m0 = re.match(r'^\[(\d+)\]', L[i])
        lim = (ent[k + 1] if k + 1 < len(ent) else fim)
        # as notas «N: (Cap. XIII.--Vers. 1.)» de Migne dizem o capítulo da Vulgata onde ele muda
        for j in range(i, min(lim + 40, fim)):
            m = re.match(r'^\s*' + m0.group(1) + r': \(Cap\. ([IVXL]+)\b(?:\.--Vers\. (\d+))?', L[j])
            if m:
                prev = P.converter(C.romano(m.group(1)), int(m.group(2)) if m.group(2) else None)
                break
        caps.append(prev)
    por = {}
    for k, i in enumerate(ent):
        b = (ent[k + 1] if k + 1 < len(ent) else fim) - 1
        por.setdefault(caps[k], []).append((i, b))
    print({c: len(v) for c, v in sorted(por.items())})
    n = 0
    for cap in C.CAPS:
        seg = por.get(cap)
        if not seg:
            C.ausente(cap, 'mod-jeronimo-quaest', f'pseudo-Jerônimo, Quaestiones Hebraicae in Reg.: nenhuma entrada atribuída a 1 Rs {cap} (a obra comenta só alguns versículos).')
            continue
        a, b = seg[0][0], seg[-1][1]
        corpo = C.cortar(L, a, b + 1)
        col0 = C.ultima_col(L, a)
        col1 = C.ultima_col(L, b)
        C.gravar(cap, 'pseudojeronimo-quaestiones-hebraicae-reg', f'Pseudo-Jerônimo, Quaestiones Hebraicae in libros Regum (In librum III Regum), sobre 1 Rs {cap}',
                 {'Autor': 'pseudo-Jerônimo (autor anônimo: um «Hebraeus» de tradição judaica, antes de Rábano Mauro; não é de Jerônimo)',
                  'Obra': 'Quaestiones Hebraicae in libros Regum et Paralipomenon: In librum III Regum',
                  'Passagem': f'1 Rs {cap}: {len(seg)} entrada(s) sobre versículos do capítulo (Vulgata «II Reg.»)',
                  'Edição': f'PL 23, {col0}–{col1}'.replace('PL 23, None–None', 'PL 23, 1345–1360'),
                  'Fonte': 'https://mlat.uzh.ch/browser?text=7140 (Corpus Corporum, PL 23; texto de Migne)',
                  'Cobre': f'1 Rs {cap}: as entradas do comentário que as notas de Migne situam neste capítulo (aproximado; conferir na fonte)',
                  'Oriental': 'não', 'Língua': 'la'}, corpo,
                 nota='Obra atribuída a Jerônimo por tradição editorial, mas de autor anônimo hebreu (tradições judaicas, não é da comunhão dos Padres): usar com a cautela de «pseudo». As notas «(Vers. N)» são de Migne.')
        n += 1
        print(f'1 Rs {cap:2d}: {len(seg)} entradas {len(corpo) // 1024} KB')
    C.gravar_extras('mod-jeronimo-quaest')
    C.finalizar()
    print(n, 'arquivos')


if __name__ == '__main__':
    main()
