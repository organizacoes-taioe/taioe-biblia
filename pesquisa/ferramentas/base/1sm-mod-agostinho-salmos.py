"""Santo Agostinho, Enarrationes in Psalmos sobre os salmos de título davídico que citam I Samuel. Grupo `mod-agostinho-sl`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1sm-mod-agostinho-salmos.py

Fonte: Corpus Corporum, idno 7329 (Sl 1–79) e 21385 (Sl 80–150), PL 36–37 (cache copiado dos livros de Salmos). Numeração dos salmos: Vulgata (a de Agostinho).
Corte: o salmo inteiro (todos os sermões), do «IN PSALMUM N ENARRATIO» ao título seguinte. Sl 33 (hebr. 34, 1 Sm 21,14), 51 (hebr. 52, Doeg, 1 Sm 22), 53 (hebr. 54, os zifeus, 1 Sm 23),
55 (hebr. 56, Gat, 1 Sm 21), 56 (hebr. 57, a caverna, 1 Sm 22/24), 58 (hebr. 59, a casa de Saul, 1 Sm 19), 141 (hebr. 142, a caverna, 1 Sm 22/24), 143 (hebr. 144, «contra Golias», 1 Sm 17).
Para as cavernas (Sl 56 e 141) grava no cap. 22 e anota pista no 24. Arquivos: agostinho-enarrationes-sl-<N>.md.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1samuel_comum as C
import _1samuel_mod_passagens as P

G = 'mod-agostinho-sl'
# (idno, nº do salmo na Vulgata, algarismo romano do título seguinte, capítulo, referência hebraica, texto do título)
SAL = [
    (7329, 33, 'XXXIII', 21, 'Sl 34 (hebr.)', '1 Sm 21,13-15 (Davi finge-se louco diante de Abimelec/Aquis)'),
    (7329, 51, 'LI', 22, 'Sl 52 (hebr.)', '1 Sm 22,9-10 (Doeg, o edomita)'),
    (7329, 53, 'LIII', 23, 'Sl 54 (hebr.)', '1 Sm 23,19 (os zifeus)'),
    (7329, 55, 'LV', 21, 'Sl 56 (hebr.)', '1 Sm 21,11-16 (Davi em Gat)'),
    (7329, 56, 'LVI', 22, 'Sl 57 (hebr.)', '1 Sm 22,1 / 24,4 (Davi na caverna)'),
    (7329, 58, 'LVIII', 19, 'Sl 59 (hebr.)', '1 Sm 19,11 (Saul manda vigiar a casa de Davi)'),
    (21385, 141, 'CXLI', 22, 'Sl 142 (hebr.)', '1 Sm 22,1 / 24,4 (Davi na caverna)'),
    (21385, 143, 'CXLIII', 17, 'Sl 144 (hebr.)', '1 Sm 17 («contra Golias», título da Vulgata)'),
]
CAB = re.compile(r'^\s*IN PSALMUM ([IVXLC]+)(?:\s+ENARRATIO)?\b')


def main():
    for idno, n, rom, cap, hebr, tit in SAL:
        L = P.garantir(idno)
        ini = next(i for i, l in enumerate(L) if CAB.match(l) and CAB.match(l).group(1) == rom)
        fim = next((i for i in range(ini + 1, len(L)) if CAB.match(L[i]) and CAB.match(L[i]).group(1) != rom), len(L))
        corpo = C.cortar(L, ini, fim)
        vol = 36 if idno == 7329 else 37
        edic = C.edicao_pl(vol, corpo)
        C.gravar(cap, f'agostinho-enarrationes-sl-{n}', f'Santo Agostinho, Enarrationes in Psalmos, Sl {n} (Vulgata; {hebr}), título sobre 1 Sm {cap}',
                 {'Autor': 'Santo Agostinho (354–430)', 'Obra': 'Enarrationes in Psalmos',
                  'Passagem': f'Sl {n} (Vulgata), o salmo inteiro; o título cita {tit}',
                  'Edição': edic + ' (Migne, Patrologia Latina; texto do Corpus Corporum)',
                  'Fonte': f'https://mlat.uzh.ch/browser?text={idno} (Corpus Corporum, Enarrationes in Psalmos)',
                  'Cobre': f'1 Sm {cap}: o comentário de Agostinho ao salmo cujo título refere este episódio; só o título e as citações de 1 Sm tratam do livro, o resto é do salmo',
                  'Oriental': 'não', 'Língua': 'la'}, corpo,
                 nota=f'A conexão com I Samuel é o título do salmo: {tit}. O texto é o salmo inteiro (inclusive sermões) para não cortar o raciocínio.')
        if n in (56, 141):
            C.pista(24, G, f'Santo Agostinho, Enarrationes in Psalmos, Sl {n} (Vulgata; {hebr}): o título fala da caverna, que pode ser a de En-Gedi (1 Sm 24); texto gravado no cap. 22 (1 Sm 22/base/agostinho-enarrationes-sl-{n}.md)')
        print(f'Sl {n} → 1 Sm {cap}: {len(corpo) // 1024} KB {edic}')
    C.gravar_extras(G)
    C.finalizar()


if __name__ == '__main__':
    main()
