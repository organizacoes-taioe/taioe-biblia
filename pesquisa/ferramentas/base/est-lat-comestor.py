"""Pedro Comestor, Historia scholastica (PL 198), «Historia libri Esther», por capítulo de Ester.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/est-lat-comestor.py

Texto 11575 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.PetCom.HisSch). «HISTORIA LIBRI ESTHER» (PL 198, ~1489–1495; l. 22233–22489 do Corpus, só o «CAP. I. Praefatio»: o
resto, «CAP. II. De Ocho seu Artaxerxe» em diante, já é a história persa e dos Macabeus e fica fora) reconta o livro pela Vulgata de Jerônimo, com glosas; as notas de Migne «(Esther. N)» são âncoras.
Corte por programação dinâmica (blocos de 6 linhas; 4-gramas da NV, palavras-chave e as notas «Esther N»): aproximado. A nota «Esther X et XI» (os acréscimos, sonho de Mardoqueu) não serve de âncora.
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _ester_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'est-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)
URL = 'https://mlat.uzh.ch/browser/cps_2.PetCom.HisSch'
GRUPO = 'lat-comestor'
L = C.cc_linhas(11575)
A0 = next(i for i, l in enumerate(L) if re.match(r'^\s+HISTORIA LIBRI ESTHER', l))
A1 = next(i for i in range(A0, A0 + 600) if re.match(r'^\s+CAP\. II\. De Ocho seu Artaxerxe', L[i]))
print('Ester', A0, A1)
REF = r'Esther\.?\s*([IVXL]+)\b(?! et)'
cad, bl, nref = G.cortar_por_lema(C, L, A0, A1, N=10, limites=[(A0, 1, 10)], ref_re=REF, ref_direto=True, bonus=20)
por = G.por_capitulo(bl, cad)
print('âncoras', nref, {c: v for c, v in sorted(por.items())})
for cap in C.CAPS:
    if cap not in por:
        C.ausente(cap, GRUPO, f'Pedro Comestor, Historia scholastica: nenhum trecho atribuído a Est {cap} (a narrativa de Comestor sobre Ester é curta: ~{A1 - A0} linhas).')
        continue
    a, b = por[cap]
    corpo = C.cortar(L, a, b)
    campos = {
        'Autor': 'Pedro Comestor (c. 1100–1178)',
        'Obra': 'Historia scholastica, «Historia libri Esther»',
        'Passagem': f'Est {cap} (parte hebraica, = Vulgata de Jerônimo {cap}; aproximado)',
        'Edição': C.edicao_pl(198, corpo),
        'Fonte': URL,
        'Cobre': 'a narrativa de Comestor sobre o capítulo (reconta o livro; poucas glosas); corte por pontuação e pelas notas «(Esther N)» de Migne (aproximado, conferir)',
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(cap, 'comestor-historia-scholastica-esther', 'Pedro Comestor, Historia scholastica: Ester', campos, corpo,
             'Comestor reconta Ester (Vulgata de Jerônimo; com o relato de Josefo e do Pseudo-Aristeu: o palácio, o sonho de Mardoqueu) em ~6 colunas da PL, mais os «Incidentia» (fatos coevos); '
             'não é comentário versículo a versículo. As notas «(Esther N)» são de Migne. ' + C.NUMERACAO)
    print('Est', cap, b - a)
C.gravar_extras(GRUPO)
C.finalizar()
G.registrar(C, 'est-lat-comestor.py', 'Comestor, Historia scholastica «Historia libri Esther» (PL 198, Corpus 11575, l. 22233–22489)', ['comestor-historia-scholastica-esther'],
            'corte por DP + âncoras «(Esther N)» de Migne, aproximado; narrativa curta (~255 linhas); capítulos sem trecho em _ausentes-lat-comestor')
