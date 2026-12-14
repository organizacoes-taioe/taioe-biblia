"""Ruperto de Deutz, De Trinitate et operibus eius, «In libros Regum» L. V caput 16–38 (PL 167; = 2 Reis), por capítulo.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2rs-lat-ruperto.py

Texto 10873 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.RupTui.DeTrOp; o mesmo de 1 Rs). O «IN LIBROS REGUM LIBER QUINTUS» do Corpus (continuação do III Reg.) tem 38 caput: 1–15 são 1 Rs 11–21 (ver 1rs-lat-ruperto.py);
16–37 são Elias e Eliseu (2 Rs 1–6 e 13) e o 38 começa em Atalia (2 Rs 11). Faixas lidas nos títulos dos caput: 16 = Elias levado ao céu e os quinquagenários (1–2); 17–22 = a passagem do Jordão, o pedido do espírito duplo, o carro de fogo, o manto, o sal em Jericó, os meninos e os ursos (2);
23 = o salmista (3,15); 24–28 = o óleo, o filho da sunamita, a colocíntida, os pães (4); 29–31 = Naamã e Giezi (5); 32 = o ferro (6,1-7); 33 = os sírios cegos (6); 34 = o cerco de Samaria (6,24–7); 35–36 = a flecha, os ossos de Eliseu (13); 37 = o espírito duplo comprovado
(resumo; 2); 38 = Atalia (11). Nada para 8–10, 12, 14–25 além disso. Corte exato pelos «CAPUT».
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2reis_comum as C

URL = 'https://mlat.uzh.ch/browser/cps_2.RupTui.DeTrOp'
GRUPO = 'lat-ruperto'
L = C.cc_linhas(10873)
v0 = next(i for i, l in enumerate(L) if re.match(r'^\s+IN LIBROS REGUM LIBER QUINTUS', l))
fim = next(i for i, l in enumerate(L) if i > v0 and re.match(r'^\s+IN ISAIAM PROPHETAM', l))
capv = [i for i in range(v0, fim) if re.match(r'^\s+CAPUT\.? ', L[i])]
assert len(capv) == 38 and 'Helias est levatus' in ' '.join(L[capv[15]:capv[15] + 3]) and 'Athalia' in ' '.join(L[capv[37]:capv[37] + 3]), len(capv)
segv = {k: (a, b) for k, (a, b) in enumerate(zip(capv, capv[1:] + [fim]), 1)}
GV = {1: [[16]], 2: [[16, 17, 18, 19, 20, 21, 22], [37]], 3: [[23]], 4: [[24, 25, 26, 27, 28]], 5: [[29, 30, 31]], 6: [[32, 33, 34]], 7: [[34]], 11: [[38]], 13: [[35, 36]]}
for cap in C.CAPS:
    grupos = [(segv, g) for g in GV.get(cap, [])]
    if not grupos:
        C.ausente(cap, GRUPO, f'Ruperto de Deutz, De Trinitate, In libros Regum (L. V, caput 16–38): nenhum trecho próprio sobre 2 Rs {cap} (cobre só 1–7, 11 e 13; o L. V acaba em Atalia).')
        continue
    pedacos, rotulos = [], []
    for sg_, ks in grupos:
        pedacos.append(C.cortar(L, sg_[ks[0]][0], sg_[ks[-1]][1]))
        rotulos.append(f'L. V, caput {ks[0]}' + (f'–{ks[-1]}' if len(ks) > 1 else ''))
    corpo = '\n\n[…]\n\n'.join(pedacos)
    campos = {
        'Autor': 'Ruperto de Deutz (c. 1075–1129)',
        'Obra': 'De Trinitate et operibus eius, In libros Regum (L. V, caput 16–38)',
        'Passagem': f'2 Rs {cap}; ' + '; '.join(rotulos),
        'Edição': C.edicao_pl(167, corpo),
        'Fonte': URL,
        'Cobre': 'a leitura mística (Cristo e a Igreja) do capítulo (' + '; '.join(rotulos) + '); corte exato pelos «CAPUT», atribuição ao capítulo bíblico pelos títulos' + ('; o caput 34 trata do cerco de Samaria, de 6,24 a 7,20' if cap in (6, 7) else '') + ('; dois trechos separados por […]' if len(grupos) > 1 else ''),
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(cap, 'ruperto-de-trinitate-in-libros-regum-v', 'Ruperto de Deutz, De Trinitate et operibus eius, In libros Regum (IV Reg.)', campos, corpo,
             'Os «caput» de Ruperto seguem a história de Elias e Eliseu, não os capítulos da Bíblia; no Corpus o trecho se chama «liber quintus» (continuação de 1 Rs). Texto da PL revisto no Corpus Corporum, com colunas «[col. …]».')
    print('2 Rs', cap, rotulos)
C.pista(25, GRUPO, 'Ruperto de Deutz, In libros Regum: o L. V acaba em Atalia (2 Rs 11); os reis posteriores (Ezequias, Josias, o exílio) ele não comenta: «De Trinitate» passa a Isaías.')
C.gravar_extras(GRUPO)
C.finalizar()
