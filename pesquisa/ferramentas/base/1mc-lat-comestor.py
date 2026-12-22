"""Pedro Comestor, Historia scholastica (PL 198), «Liber I Machabaeorum», por capítulo de I Macabeus.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1mc-lat-comestor.py

Texto 11575 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.PetCom.HisSch). «LIBER I MACHABAEORUM» (PL 198, ~1505–1520; ~790 linhas no Corpus) vai até «HISTORIA LIBRI II MACHABAEORUM».
Corte por programação dinâmica (blocos de 6 linhas; 4-gramas da NV, palavras-chave e as remissões de Migne «(I Machab. N)» como âncoras diretas): aproximado.
Não é comentário corrido: é a narrativa de Comestor, que reconta o livro (Vulgata) com algumas glosas.
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1macabeus_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), '1mc-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)
URL = 'https://mlat.uzh.ch/browser/cps_2.PetCom.HisSch'
GRUPO = 'lat-comestor'
L = C.cc_linhas(11575)
A0 = next(i for i, l in enumerate(L) if re.match(r'^\s+LIBER I MACHABAEORUM', l))
A1 = next(i for i in range(A0, A0 + 1500) if re.match(r'^\s+HISTORIA LIBRI II MACHABAEORUM', L[i]))
print('I Macabeus', A0, A1)
REF = r'I\s*Mach(?:ab)?\.?\s*([IVXL]+)\b'
cad, bl, nref = G.cortar_por_lema(C, L, A0, A1, N=16, limites=[(A0, 1, 16)], ref_re=REF, ref_direto=True, bonus=20)
por = G.por_capitulo(bl, cad)
print('âncoras', nref, {c: v for c, v in sorted(por.items())})
for cap in C.CAPS:
    if cap not in por:
        C.ausente(cap, GRUPO, f'Pedro Comestor, Historia scholastica: nenhum trecho atribuído a 1 Mc {cap} (a narrativa de Comestor sobre I Macabeus é curta: ~{A1 - A0} linhas).')
        continue
    a, b = por[cap]
    corpo = C.cortar(L, a, b)
    campos = {
        'Autor': 'Pedro Comestor (c. 1100–1178)',
        'Obra': 'Historia scholastica, «Liber I Machabaeorum»',
        'Passagem': f'1 Mc {cap} (Vulgata; aproximado)',
        'Edição': C.edicao_pl(198, corpo),
        'Fonte': URL,
        'Cobre': 'a narrativa de Comestor sobre o capítulo (reconta o livro; poucas glosas); corte por pontuação e pelas remissões «(I Machab. N)» de Migne (aproximado, conferir)',
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(cap, 'comestor-historia-scholastica-i-machabaeorum', 'Pedro Comestor, Historia scholastica: I Macabeus', campos, corpo,
             'Comestor reconta I Macabeus (Vulgata) em ~15 colunas da PL, juntando Josefo; '
             'não é comentário versículo a versículo. As remissões «(I Machab. N)» são de Migne e servem de âncora. ' + C.NUMERACAO)
    print('1 Mc', cap, b - a)
C.gravar_extras(GRUPO)
C.finalizar()
G.registrar(C, '1mc-lat-comestor.py', 'Comestor, Historia scholastica «Liber I Machabaeorum» (PL 198, Corpus 11575)', ['comestor-historia-scholastica-i-machabaeorum'],
            'corte por DP + âncoras «(I Machab. N)» de Migne, aproximado; narrativa curta (~790 linhas)')
