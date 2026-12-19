"""Pedro Comestor, Historia scholastica (PL 198), a parte de Neemias, por capítulo de Ne.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ne-lat-comestor.py

Texto 11575 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.PetCom.HisSch). Em «Historia libri Esdrae» (parte B do esd-lat-comestor.py, depois do bloco de Judith) o CAP. VI «De Nehemia» (l. ~21979) a X «De aedificatione muri,
et obitu Nehemiae» (até «HISTORIA LIBRI ESTHER», l. ~22233) é a matéria de Neemias (CAP. VIII «De inventione ignis» é o fogo de 2 Mac 1, intercalado entre Ne 7 e 8).
Corte por programação dinâmica (blocos de 6 linhas; 4-gramas da NV, palavras-chave e as remissões de Migne «(II Esdr. N)» como âncoras diretas): aproximado.
Não é comentário corrido: é a narrativa de Comestor com glosas e «Incidentia» (história profana contemporânea). Numeração da Vulgata nas remissões de Migne.
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _neemias_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ne-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)
URL = 'https://mlat.uzh.ch/browser/cps_2.PetCom.HisSch'
GRUPO = 'lat-comestor'
L = C.cc_linhas(11575)
A0 = next(i for i, l in enumerate(L) if re.match(r'^\s+CAP\. VI\. De Nehemia', l))
A1 = next(i for i in range(A0, A0 + 400) if re.match(r'^\s+HISTORIA LIBRI ESTHER', L[i]))
print('Neemias', A0, A1)
REF = r'II\s*Esdr\.?\s*,?\s*([IVXL]+)\b'
cad, bl, nref = G.cortar_por_lema(C, L, A0, A1, N=13, limites=[(A0, 1, 13)], ref_re=REF, ref_direto=True, bonus=20)
por = G.por_capitulo(bl, cad)
print('âncoras', nref, {c: v for c, v in sorted(por.items())})
for cap in C.CAPS:
    if cap not in por:
        C.ausente(cap, GRUPO, f'Pedro Comestor, Historia scholastica: nenhum trecho atribuído a Ne {cap} (a narrativa de Comestor sobre Neemias é curta: ~250 linhas, CAP. VI–X).')
        continue
    a, b = por[cap]
    corpo = C.cortar(L, a, b)
    campos = {
        'Autor': 'Pedro Comestor (c. 1100–1178)',
        'Obra': 'Historia scholastica, «Historia libri Esdrae», CAP. VI–X (Neemias)',
        'Passagem': f'Ne {cap} (aproximado)',
        'Edição': C.edicao_pl(198, corpo),
        'Fonte': URL,
        'Cobre': 'a narrativa de Comestor sobre o capítulo, com glosas e «Incidentia»; corte por pontuação (aproximado, conferir)',
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(cap, 'comestor-historia-scholastica-nehemiae', 'Pedro Comestor, Historia scholastica: Neemias', campos, corpo,
             'Comestor reconta Neemias (CAP. VI–X da «Historia libri Esdrae») e acrescenta «Incidentia» da história profana; não é comentário versículo a versículo. '
             'O CAP. VIII «De inventione ignis» é o fogo sagrado escondido por Jeremias (2 Mac 1,19-36), que Comestor encaixa depois da lista de Ne 7. '
             'As remissões «(II Esdr. N)» são de Migne (numeração da Vulgata) e servem de âncora.')
    print('Ne', cap, b - a)
C.gravar_extras(GRUPO)
C.finalizar()
G.registrar(C, 'ne-lat-comestor.py', 'Comestor, Historia scholastica (PL 198, Corpus 11575), matéria de Neemias (CAP. VI–X)', ['comestor-historia-scholastica-nehemiae'],
            'corte por DP + âncoras «(II Esdr. N)» de Migne, aproximado; narrativa curta (~250 linhas, 5 capítulos de Comestor para 13); capítulos ausentes ver _ausentes-lat-comestor.md')
