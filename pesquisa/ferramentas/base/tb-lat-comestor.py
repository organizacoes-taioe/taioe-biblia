"""Pedro Comestor, Historia scholastica (PL 198), «Historia libri Tobiae», por capítulo de Tobias.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/tb-lat-comestor.py

Texto 11575 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.PetCom.HisSch). «HISTORIA LIBRI TOBIAE» (PL 198, 1431–1438; ~360 linhas no Corpus) vai até «CAP. II. De morte Godoliae» (Jeremias).
Corte por programação dinâmica (blocos de 6 linhas; 4-gramas da NV, palavras-chave e as remissões de Migne «(Tob. N)» como âncoras diretas): aproximado.
Não é comentário corrido: é a narrativa de Comestor, que reconta o livro (Vulgata de Jerônimo) com algumas glosas.
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _tobias_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tb-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)
URL = 'https://mlat.uzh.ch/browser/cps_2.PetCom.HisSch'
GRUPO = 'lat-comestor'
L = C.cc_linhas(11575)
A0 = next(i for i, l in enumerate(L) if re.match(r'^\s+HISTORIA LIBRI TOBIAE', l))
A1 = next(i for i in range(A0, A0 + 600) if re.match(r'^\s+CAP\. II\. De morte Godoliae', L[i]))
print('Tobias', A0, A1)
REF = r'Tob\.?\s*([IVXL]+)\b'
cad, bl, nref = G.cortar_por_lema(C, L, A0, A1, N=14, limites=[(A0, 1, 14)], ref_re=REF, ref_direto=True, bonus=20)
por = G.por_capitulo(bl, cad)
print('âncoras', nref, {c: v for c, v in sorted(por.items())})
for cap in C.CAPS:
    if cap not in por:
        C.ausente(cap, GRUPO, f'Pedro Comestor, Historia scholastica: nenhum trecho atribuído a Tb {cap} (a narrativa de Comestor sobre Tobias é curta: ~{A1 - A0} linhas).')
        continue
    a, b = por[cap]
    corpo = C.cortar(L, a, b)
    campos = {
        'Autor': 'Pedro Comestor (c. 1100–1178)',
        'Obra': 'Historia scholastica, «Historia libri Tobiae»',
        'Passagem': f'Tb {cap} (Vulgata de Jerônimo; aproximado)',
        'Edição': C.edicao_pl(198, corpo),
        'Fonte': URL,
        'Cobre': 'a narrativa de Comestor sobre o capítulo (reconta o livro; poucas glosas); corte por pontuação e pelas remissões «(Tob. N)» de Migne (aproximado, conferir)',
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(cap, 'comestor-historia-scholastica-tobiae', 'Pedro Comestor, Historia scholastica: Tobias', campos, corpo,
             'Comestor reconta Tobias (Vulgata de Jerônimo) em ~7 colunas da PL, com a discussão do tempo da morte de Tobias e do cânon (Jerônimo, hagiógrafos) no começo; '
             'não é comentário versículo a versículo. As remissões «(Tob. N)» são de Migne e servem de âncora. ' + C.NUMERACAO)
    print('Tb', cap, b - a)
C.gravar_extras(GRUPO)
C.finalizar()
G.registrar(C, 'tb-lat-comestor.py', 'Comestor, Historia scholastica «Historia libri Tobiae» (PL 198, Corpus 11575)', ['comestor-historia-scholastica-tobiae'],
            'corte por DP + âncoras «(Tob. N)» de Migne, aproximado; narrativa curta (~360 linhas)')
