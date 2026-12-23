"""Pedro Comestor, Historia scholastica (PL 198), «Historia libri II Machabaeorum», por capítulo de II Macabeus.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2mc-lat-comestor.py

Texto 11575 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.PetCom.HisSch; no cache 1macabeus). «HISTORIA LIBRI II MACHABAEORUM» (PL 198, 1521–1524; ~180 linhas no Corpus) abre com a «Praefatio in historiam secundi libri
Machabaeorum» (II Mc é uma «recapitulação»: a epístola de Judas aos judeus do Egito) e resume o livro até a vitória sobre Nicanor; termina em «Hic terminatur epistola Judae…», e o «CAP. II. De commendatione Joannis Hircani»
já é a história pós-bíblica (Josefo), fora desta pesquisa. Corte por programação dinâmica (blocos de 3 linhas; 4-gramas da NV, palavras-chave e as remissões de Migne «(II Machab. N)» como âncoras diretas): aproximado.
Não é comentário: é reconto. As remissões «II Machab.» de Migne em outras partes da Historia scholastica vão para pista.
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2macabeus_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), '2mc-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)
URL = 'https://mlat.uzh.ch/browser/cps_2.PetCom.HisSch'
GRUPO = 'lat-comestor'
L = C.cc_linhas(11575)
A0 = next(i for i, l in enumerate(L) if re.match(r'^\s+HISTORIA LIBRI II MACHABAEORUM', l))
A1 = next(i for i in range(A0, A0 + 600) if re.match(r'^\s+CAP\. II\. De commendatione Joannis Hircani', L[i]))
print('II Macabeus', A0, A1)
REF = r'II\s*Mach(?:ab)?\.?\s*([IVXL]+)\b'
cad, bl, nref = G.cortar_por_lema(C, L, A0, A1, N=15, limites=[(A0, 1, 15)], ref_re=REF, ref_direto=True, bonus=20, tam=3)
por = G.por_capitulo(bl, cad)
# a Praefatio de Comestor mistura 2 Mc 1 (a carta) e 2 Mc 2,1-8 (Jeremias esconde a arca): o cap. 2 não sai da pontuação; corte à mão, por frase (o trecho também fica no cap. 1)
if 2 not in por:
    i2 = next((i for i in range(A0, A0 + 80) if 'legitur Jeremias' in L[i]), None)
    f2 = next((i for i in range(A0, A0 + 80) if 'Ne autem Jerosolymitae viderentur' in L[i]), None)
    if i2 and f2 and i2 < f2:
        por[2] = (i2, f2)
        print('cap. 2 cortado à mão', por[2])
print('âncoras', nref, {c: v for c, v in sorted(por.items())})
for cap in C.CAPS:
    if cap not in por:
        C.ausente(cap, GRUPO, f'Pedro Comestor, Historia scholastica: nenhum trecho atribuído a 2 Mc {cap} (o resumo de Comestor sobre II Macabeus é curto: ~{A1 - A0} linhas, sem os caps. 4, 5, 8, 9, 13, 14 em geral).')
        continue
    a, b = por[cap]
    corpo = C.cortar(L, a, b)
    campos = {
        'Autor': 'Pedro Comestor (c. 1100–1178)',
        'Obra': 'Historia scholastica, «Historia libri II Machabaeorum»',
        'Passagem': f'2 Mc {cap} (Vulgata; aproximado)',
        'Edição': C.edicao_pl(198, corpo),
        'Fonte': URL,
        'Cobre': ('o trecho da Praefatio sobre Jeremias e a arca (2 Mc 2,1-8), cortado à mão por frase: o mesmo trecho está também no arquivo do cap. 1; ' if cap == 2 else '') + 'o resumo de Comestor sobre o capítulo (reconta o livro; poucas glosas); corte por pontuação e pelas remissões «(II Machab. N)» de Migne (aproximado, conferir)',
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(cap, 'comestor-historia-scholastica-ii-machabaeorum', 'Pedro Comestor, Historia scholastica: II Macabeus', campos, corpo,
             'Comestor resume II Macabeus (Vulgata) em ~4 colunas da PL, como «recapitulação» (epístola de Judas aos judeus do Egito: Jeremias e a arca, Heliodoro, Onias, os sete irmãos, Nicanor); '
             'não é comentário versículo a versículo. As remissões «(II Machab. N)» são de Migne e servem de âncora. ' + C.NUMERACAO)
    print('2 Mc', cap, b - a)
# remissões «II Machab.» de Migne no resto da Historia scholastica (fora do trecho), como pista
n_p = 0
for i, l in enumerate(L):
    if A0 <= i < A1:
        continue
    for m in re.finditer(r'^\s+(\d+): \(([^)\n]*II\s*Mach[^)\n]*)\)', l):
        mm = re.search(r'II\s*Mach(?:ab)?\.?\s*,?\s*([IVXL]+)\b', m.group(2))
        if not mm:
            continue
        try:
            cap = C.romano(mm.group(1))
        except Exception:
            continue
        if not 1 <= cap <= 15:
            continue
        ctx = ''
        for j in range(i, max(0, i - 60), -1):
            k = re.search(r'\[%s\]' % m.group(1), L[j])
            if k:
                ctx = re.sub(r'\s+', ' ', ' '.join(L[max(0, j - 2):j + 1]))[-260:]
                break
        C.pista(cap, GRUPO, f'Comestor, Historia scholastica, remissão de Migne «({m.group(2).strip()})» → 2 Mc {cap} (Vulgata; conferir): «…{ctx}» — {URL}')
        n_p += 1
print('pistas fora do trecho:', n_p)
C.gravar_extras(GRUPO)
C.finalizar()
G.registrar(C, '2mc-lat-comestor.py', 'Comestor, Historia scholastica «Historia libri II Machabaeorum» (PL 198, Corpus 11575)', ['comestor-historia-scholastica-ii-machabaeorum', '_pistas-lat-comestor'],
            f'corte por DP + âncoras «(II Machab. N)» de Migne, aproximado; resumo curto (~{A1 - A0} linhas); {n_p} remissões fora do trecho como pista')
