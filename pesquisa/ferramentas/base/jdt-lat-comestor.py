"""Pedro Comestor, Historia scholastica (PL 198), «Historia libri Judith», por capítulo de Judite.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/jdt-lat-comestor.py

Texto 11575 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.PetCom.HisSch). «HISTORIA LIBRI JUDITH» («CAP. I. Praefatio», PL 198, ~1491–1494; ~240 linhas no Corpus) vai até «CAP. II. De duobus magis, et Dario filio Hystaspis» (Esdras).
Corte por programação dinâmica (blocos de 6 linhas; 4-gramas da NV, palavras-chave e as remissões de Migne «(Judith N)» como âncoras diretas): aproximado.
Não é comentário corrido: é a narrativa de Comestor, que reconta o livro (Vulgata de Jerônimo) com algumas glosas.
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _judite_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'jdt-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)
URL = 'https://mlat.uzh.ch/browser/cps_2.PetCom.HisSch'
GRUPO = 'lat-comestor'
L = C.cc_linhas(11575)
A0 = next(i for i, l in enumerate(L) if re.match(r'^\s+HISTORIA LIBRI JUDITH', l))
A1 = next(i for i in range(A0, A0 + 600) if re.match(r'^\s+CAP\. II\. De duobus magis', L[i]))
print('Judite', A0, A1)
REF = r'Judith\.?\s*([IVXL]+)\b'
cad, bl, nref = G.cortar_por_lema(C, L, A0, A1, N=16, limites=[(A0, 1, 16)], ref_re=REF, ref_direto=True, bonus=20)
por = G.por_capitulo(bl, cad)
print('âncoras', nref, {c: v for c, v in sorted(por.items())})
for cap in C.CAPS:
    if cap not in por:
        C.ausente(cap, GRUPO, f'Pedro Comestor, Historia scholastica: nenhum trecho atribuído a Jdt {cap} (a narrativa de Comestor sobre Judite é curta: ~{A1 - A0} linhas).')
        continue
    a, b = por[cap]
    corpo = C.cortar(L, a, b)
    campos = {
        'Autor': 'Pedro Comestor (c. 1100–1178)',
        'Obra': 'Historia scholastica, «Historia libri Judith»',
        'Passagem': f'Jdt {cap} (Vulgata de Jerônimo; aproximado)',
        'Edição': C.edicao_pl(198, corpo),
        'Fonte': URL,
        'Cobre': 'a narrativa de Comestor sobre o capítulo (reconta o livro; poucas glosas); corte por pontuação e pelas remissões «(Judith N)» de Migne (aproximado, conferir)',
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(cap, 'comestor-historia-scholastica-judith', 'Pedro Comestor, Historia scholastica: Judite', campos, corpo,
             'Comestor reconta Judite (Vulgata de Jerônimo) em ~3 colunas da PL, com uma «Praefatio» sobre quando e sob que rei se deu a história; '
             'não é comentário versículo a versículo. As remissões «(Judith N)» são de Migne e servem de âncora. ' + C.NUMERACAO)
    print('Jdt', cap, b - a)
C.gravar_extras(GRUPO)
C.finalizar()
G.registrar(C, 'jdt-lat-comestor.py', 'Comestor, Historia scholastica «Historia libri Judith» (PL 198, Corpus 11575)', ['comestor-historia-scholastica-judith'],
            'corte por DP + âncoras «(Judith N)» de Migne, aproximado; narrativa curta (~240 linhas)')
