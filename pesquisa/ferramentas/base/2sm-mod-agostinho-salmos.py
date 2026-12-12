"""Santo Agostinho, Enarrationes in Psalmos sobre os salmos ligados a II Samuel (Sl 3, 7, 17, 50, 59, 88, 131, 142). Grupo `mod-agostinho-sl`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2sm-mod-agostinho-salmos.py

Fonte: Corpus Corporum, idno 7329 (Sl 1–79) e 21385 (Sl 80–150), PL 36–37 (cache do I Samuel). Numeração dos salmos: Vulgata (a de Agostinho). Corte: o salmo inteiro (todos os sermões).
Arquivos: agostinho-enarrationes-sl-<N>.md.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2samuel_comum as C
import _2samuel_mod_passagens as P

G = 'mod-agostinho-sl'
# (idno, nº do salmo na Vulgata, algarismo romano do título seguinte, [capítulos onde grava], referência hebraica, texto do título/assunto, [capítulos só com pista])
SAL = [
    (7329, 3, 'III', [15], 'Sl 3 (hebr.)', '2 Sm 15,13–17,29 (Davi foge de Absalão)', [16, 17, 18]),
    (7329, 7, 'VII', [16, 17], 'Sl 7 (hebr.)', '2 Sm 15,32-37; 16,15–17,23 (Cusai, filho de Jemini, lê-se «Chusai o arquita»; o título: «por causa das palavras de Cusai»)', [15, 18]),
    (7329, 17, 'XVII', [22], 'Sl 18 (hebr.)', '2 Sm 22 (o cântico de Davi é o mesmo Sl 17 Vg/18 hebr.; «no dia em que o Senhor o livrou da mão de todos os seus inimigos e da mão de Saul»)', []),
    (7329, 50, 'L', [11, 12], 'Sl 51 (hebr.)', '2 Sm 11–12 (o «Miserere»: «quando Natã veio a ele, depois que entrou em Betsabé»)', []),
    (7329, 59, 'LIX', [8], 'Sl 60 (hebr.)', '2 Sm 8,13; 10,15-19 (guerra contra a Mesopotâmia da Síria e Soba; Joab fere Edom no vale das Salinas)', [10]),
    (21385, 88, 'LXXXVIII', [7], 'Sl 89 (hebr.)', '2 Sm 7 (a aliança com Davi: «jurei a Davi meu servo»)', []),
    (21385, 131, 'CXXXI', [6, 7], 'Sl 132 (hebr.)', '2 Sm 6 e 7 («Lembrai-vos, Senhor, de Davi»: a arca e o propósito de edificar a casa)', []),
    (21385, 142, 'CXLII', [15], 'Sl 143 (hebr.)', '2 Sm 15–18 (título da Vulgata: «quando o perseguia Absalão, seu filho»)', [16, 17, 18]),
]
CAB = re.compile(r'^\s*IN PSALMUM ([IVXLC]+)(?:\s+ENARRATIO)?\b')


def main():
    for idno, n, rom, caps, hebr, tit, pistas in SAL:
        L = P.garantir(idno)
        ini = next(i for i, l in enumerate(L) if CAB.match(l) and CAB.match(l).group(1) == rom)
        fim = next((i for i in range(ini + 1, len(L)) if CAB.match(L[i]) and CAB.match(L[i]).group(1) != rom), len(L))
        corpo = C.cortar(L, ini, fim)
        vol = 36 if idno == 7329 else 37
        edic = C.edicao_pl(vol, corpo)
        for cap in caps:
            C.gravar(cap, f'agostinho-enarrationes-sl-{n}', f'Santo Agostinho, Enarrationes in Psalmos, Sl {n} (Vulgata; {hebr}), sobre 2 Sm {cap}',
                     {'Autor': 'Santo Agostinho (354–430)', 'Obra': 'Enarrationes in Psalmos',
                      'Passagem': f'Sl {n} (Vulgata), o salmo inteiro; liga-se a {tit}',
                      'Edição': edic + ' (Migne, Patrologia Latina; texto do Corpus Corporum)',
                      'Fonte': f'https://mlat.uzh.ch/browser?text={idno} (Corpus Corporum, Enarrationes in Psalmos)',
                      'Cobre': f'2 Sm {cap}: o comentário de Agostinho ao salmo ligado a este episódio; só o título e as citações de 2 Sm tratam do livro, o resto é do salmo',
                      'Oriental': 'não', 'Língua': 'la'}, corpo,
                     nota=f'A conexão com III Samuel é o título ou o assunto do salmo: {tit}. O texto é o salmo inteiro (inclusive sermões) para não cortar o raciocínio.')
        for cap in pistas:
            C.pista(cap, G, f'Santo Agostinho, Enarrationes in Psalmos, Sl {n} (Vulgata; {hebr}): {tit}; texto gravado em 2 Sm {caps[0]} (2 Sm {caps[0]}/base/agostinho-enarrationes-sl-{n}.md)')
        print(f'Sl {n} → 2 Sm {caps}: {len(corpo) // 1024} KB {edic}')
    C.pista(12, G, 'Santo Agostinho, Enarrationes in Psalmos, Sl 31 (Vulgata; hebr. 32, «Beati quorum remissae sunt iniquitates»): salmo da penitência de Davi, ligado a 2 Sm 12,13 por Paulo (Rm 4,6-8) e pela tradição; conferir se cita Betsabé ou Natã (não gravado).')
    C.pista(7, G, 'Santo Agostinho, Enarrationes in Psalmos, Sl 29 (Vulgata; hebr. 30; título «cântico da dedicação da casa de Davi»): relacionado com 2 Sm 5–7 e 24 (altar na eira de Areúna); não gravado.')
    C.pista(17, G, 'Santo Agostinho, Enarrationes in Psalmos, Sl 54 (Vulgata; hebr. 55, «tu vero homo unanimis»): lido como Judas; a tradição liga Aquitofel (2 Sm 15–17, o enforcado) a Judas; conferir no texto (não gravado).')
    C.gravar_extras(G)
    C.finalizar()


if __name__ == '__main__':
    main()
