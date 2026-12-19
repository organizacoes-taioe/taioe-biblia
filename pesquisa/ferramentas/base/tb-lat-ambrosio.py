"""Santo Ambrósio, De Tobia (PL 14, 759–794), por capítulo de Tobias.

    python3 -I -X utf8 pesquisa/ferramentas/base/tb-lat-ambrosio.py

Texto 6951 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.AmbMed.DeTob). Tratado de 24 «caput» (91–93 §§) contra a usura, a partir de Tb 4 (e 1,17; 4,1; 9).
Corte: o começo (§§ 1–5, Tb 1 e 2: o cativeiro, o sepultamento, o banquete de Pentecostes) vai para Tb 1 até o § do banquete (nota «Tob. II, 1») e dali para Tb 2 até o § 6
(a cegueira e o depósito de Gabael; nota «Tob. II, 6, 10»); do § 7 ao fim (usura, esmola, o salário do jornaleiro, Tb 4,15-18) tudo em Tb 4 (a nota 115 cita Tb 4,15; a 116, Tb 12,5, vai
como pista para Tb 12). Numeração da Vulgata de Jerônimo (Tob. IV, 15 = NV 4,14 ...).
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _tobias_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tb-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)
IDNO = 6951
URL = 'https://mlat.uzh.ch/browser/cps_2.AmbMed.DeTob'
GRUPO = 'lat-ambrosio'
L = C.cc_linhas(IDNO)
cap_i = [i for i, l in enumerate(L) if re.match(r'^\s+CAPUT\b', l)]
assert len(cap_i) == 24, len(cap_i)
ini = cap_i[0]
PAR = re.compile(r'^\s+(\d+)\.\s*$')
def par_antes(i):
    for j in range(i, -1, -1):
        if PAR.match(L[j]):
            return j
    raise SystemExit('sem parágrafo')
i_banq = next(i for i, l in enumerate(L) if 'convivii[' in l)
a2 = par_antes(i_banq)
a4 = next(i for i, l in enumerate(L) if PAR.match(l) and l.strip() == '7.')
fim = len(L)
pedacos = {1: (ini, a2), 2: (a2, a4), 4: (a4, fim)}
print(pedacos)
rot = {1: '§§ 1–3 (cativeiro e sepultamento dos mortos; começo do cap. I)', 2: '§§ 4–6 (o banquete de Pentecostes, o sepultamento, a cegueira; fim do cap. I e começo do cap. II)',
       4: 'do § 7 ao 93 (caput II, fim, a XXIV: o tratado sobre a usura, o empréstimo a Gabael, os preceitos de Tobias a seu filho, Tb 4,6-22 Vg)'}
for cap in C.CAPS:
    if cap not in pedacos:
        C.ausente(cap, GRUPO, f'Ambrósio, De Tobia: nada sobre Tb {cap} (o tratado sobre a usura parte de Tb 1,2 e 4); só a remissão «Tob. XII, 5» no cap. XXIV (mercenário e anjo), em Tb 4.')
        continue
    a, b = pedacos[cap]
    corpo = C.cortar(L, a, b)
    campos = {
        'Autor': 'Santo Ambrósio de Milão (c. 340–397)',
        'Obra': 'De Tobia (CPL 140)',
        'Passagem': f'Tb {cap} (Vulgata de Jerônimo; De Tobia {rot[cap]})',
        'Edição': C.edicao_pl(14, corpo),
        'Fonte': URL,
        'Cobre': {1: 'o começo do tratado: Tobias cativo e o sepultamento dos mortos (corte aproximado no § do banquete)', 2: 'o banquete e a cegueira de Tobias (corte aproximado)',
                  4: 'o tratado inteiro sobre a usura (24 caput; mais de 90%), com os preceitos de Tb 4 citados pela Vg («Tob. IV, 6 et seq.», «IV, 15», «I, 17 et IV, 22»)'}[cap],
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Ambrósio não comenta Tobias versículo a versículo: usa Tobias (que emprestou dinheiro a Gabael e não o cobrou) para atacar a usura. Por isso quase tudo cai em Tb 4 e o resto fica nos '
            'dois primeiros capítulos. ' + C.NUMERACAO + ' Texto da PL revisto no Corpus Corporum.')
    C.gravar(cap, 'ambrosio-de-tobia', 'Santo Ambrósio, De Tobia', campos, corpo, nota)
    print(f'Tb {cap}: linhas {a}-{b} ({b - a})')
C.pista(12, GRUPO, 'Ambrósio, De Tobia, cap. XXIV (§ 91), nota «Tob. XII, 5»: o jornaleiro em quem pode haver um anjo (Rafael como mercenário); o trecho está inteiro em Tb 4 (ambrosio-de-tobia.md).')
C.pista(1, GRUPO, 'Ambrósio, De Tobia, cap. XVIII, nota 109 «Tob. I, 17 et IV, 22»: Tobias deu sem pedir penhor nem fiador; trecho em Tb 4 (ambrosio-de-tobia.md).')
C.gravar_extras(GRUPO)
C.finalizar()
G.registrar(C, 'tb-lat-ambrosio.py', 'Ambrósio, De Tobia (PL 14, Corpus 6951)', ['ambrosio-de-tobia'], 'tratado da usura: ~95% em Tb 4; 1 e 2 só o começo; corte 1/2 aproximado')
