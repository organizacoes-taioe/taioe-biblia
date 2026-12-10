"""Santo Isidoro, Quaestiones in Vetus Testamentum, cap. IX «De Ruth» (PL 83, 390–392), cortado por capítulo de Rute.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/rt-lat-isidoro.py

Usa o texto 21433 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.IsiHis.QuInVeT; já baixado para Juízes). O «CAPUT IX. De Ruth» tem 7 parágrafos numerados:
§§1–2 = Rt 1,16-17 (o «Quocumque perrexeris»), §§3–7 = Rt 4 (o parente que se descalça, Booz, os dez anciãos). O capítulo inteiro (7 §§) é curto e entra
inteiro em Rt 1 e em Rt 4 (o corte por § é só a indicação do «Passagem»).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _rute_comum as C

URL = 'https://mlat.uzh.ch/browser/cps_2.IsiHis.QuInVeT'
GRUPO = 'lat-isidoro'
L = C.cc_linhas(21433)
a = next(i for i, l in enumerate(L) if re.match(r'^\s+CAPUT IX\. De Ruth', l))
b = next(i for i, l in enumerate(L) if i > a and re.match(r'^\s+IN REGUM PRIMUM', l))
corpo = C.cortar(L, a, b)
pars = [(i, l) for i, l in enumerate(L[a:b]) if re.match(r'^[1-7]\. ', l)]
assert len(pars) == 7, pars
for cap, ps, onde in ((1, '§§ 1–2', '(«Quocumque perrexeris… populus tuus, populus meus»)'), (4, '§§ 3–7', '(o parente que se descalça, Booz, os dez anciãos)')):
    campos = {
        'Autor': 'Santo Isidoro de Sevilha (c. 560–636)',
        'Obra': 'Quaestiones in Vetus Testamentum, In Ruth (cap. IX do «In librum Judicum»)',
        'Passagem': f'Rt {cap} ' + onde + f'; In Ruth, {ps}',
        'Edição': C.edicao_pl(83, corpo),
        'Fonte': URL,
        'Cobre': f'o capítulo IX inteiro (7 parágrafos, curto); o que trata especificamente deste capítulo: {ps}',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('O texto é curto e vai inteiro nos dois capítulos (1 e 4). Leitura alegórica: Rute = a Igreja das nações; o parente que se descalça = o Batista («não sou o Cristo»); '
            'os dez anciãos = o iota grego, inicial de Jesus. O pseudo-Beda (PL 93, 429–430) copia este texto (ver rt-lat-pseudobeda.py). Texto da PL revisto no Corpus Corporum.')
    C.gravar(cap, 'isidoro-quaestiones-in-ruth', 'Santo Isidoro, Quaestiones in Vetus Testamentum, In Ruth', campos, corpo, nota)
for cap in (2, 3):
    C.ausente(cap, GRUPO, f'Isidoro, Quaestiones in VT, In Ruth: o capítulo IX só trata de Rt 1,16-17 e Rt 4; nada sobre Rt {cap}.')
print(len(corpo.split('\n')), 'linhas; arquivos em Rt 1 e 4')
C.gravar_extras(GRUPO)
C.finalizar()
