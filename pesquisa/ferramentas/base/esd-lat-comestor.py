"""Pedro Comestor, Historia scholastica (PL 198), a parte de Esdras, por capítulo de Esd.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/esd-lat-comestor.py

Texto 11575 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.PetCom.HisSch). A Historia scholastica não tem título «Historia libri Esdrae»: a matéria de Esdras vem em dois trechos,
(A) «Historia libri Danielis» CAP. XVI «De Cyro» a XX «De Cambyse» (l. ~21254–21497: Ciro, o decreto, os setenta anos, a reedificação do templo) e
(B) logo depois do bloco de Judith (l. 21498–21734, fora), CAP. II «De duobus magis et Dario» a V «De Artaxerxe et Esdra» (l. ~21735–21978; a partir do CAP. VI, «De Nehemia», é Neemias, fora).
Corte por programação dinâmica (blocos de 6 linhas; 4-gramas da NV, palavras-chave e as remissões de Migne «(I Esdr. N)» como âncoras diretas): aproximado.
Não é comentário corrido: é a narrativa de Comestor com glosas e «Incidentia» (história profana contemporânea).
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _esdras_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'esd-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)
URL = 'https://mlat.uzh.ch/browser/cps_2.PetCom.HisSch'
GRUPO = 'lat-comestor'
L = C.cc_linhas(11575)
A0 = next(i for i, l in enumerate(L) if re.match(r'^\s+CAP\. XVI\. De Cyro', l))
A1 = next(i for i, l in enumerate(L) if re.match(r'^\s+HISTORIA LIBRI JUDITH', l))
B0 = next(i for i in range(A1, A1 + 400) if re.match(r'^\s+CAP\. II\. De duobus magis', L[i]))
B1 = next(i for i in range(B0, B0 + 400) if re.match(r'^\s+CAP\. VI\. De Nehemia', L[i]))
print('A', A0, A1, 'B', B0, B1)
REF = r'I\s*Esdr\.?\s*,?\s*([IVXL]+)\b'
pedacos = {c: [] for c in C.CAPS}
for (a, b, lo, hi) in ((A0, A1, 1, 4), (B0, B1, 4, 10)):
    cad, bl, nref = G.cortar_por_lema(C, L, a, b, N=10, limites=[(a, lo, hi)], ref_re=REF, ref_direto=True, bonus=20)
    sub = G.por_capitulo(bl, cad)
    print('trecho', a, b, 'âncoras', nref, {c: v for c, v in sorted(sub.items())})
    for c, (x, y) in sub.items():
        pedacos[c].append((x, y, 'A' if a == A0 else 'B'))
for cap in C.CAPS:
    ps = pedacos[cap]
    if not ps:
        C.ausente(cap, GRUPO, f'Pedro Comestor, Historia scholastica: nenhum trecho atribuído a Esd {cap}.')
        continue
    corpo = '\n\n[…]\n\n'.join(C.cortar(L, a, b) for a, b, _ in ps)
    campos = {
        'Autor': 'Pedro Comestor (c. 1100–1178)',
        'Obra': 'Historia scholastica, matéria de Esdras (em «Historia libri Danielis» CAP. XVI–XX e depois do bloco de Judith, CAP. II–V)',
        'Passagem': f'Esd {cap} (aproximado)',
        'Edição': C.edicao_pl(198, corpo),
        'Fonte': URL,
        'Cobre': 'a narrativa de Comestor sobre o capítulo, com glosas e «Incidentia»; corte por pontuação (aproximado, conferir)',
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(cap, 'comestor-historia-scholastica-esdrae', 'Pedro Comestor, Historia scholastica: Esdras', campos, corpo,
             'Comestor reconta a história (com Josefo e o apócrifo III Esdr., o torneio dos três guardas em Esd 4–5) e acrescenta «Incidentia» da história profana; não é comentário versículo a versículo. '
             'As remissões «(I Esdr. N)» são de Migne e servem de âncora; «(III Esdr. N)» é o Esdras apócrifo (Esdras A).')
    print('Esd', cap, [(a, b) for a, b, _ in ps])
C.gravar_extras(GRUPO)
C.finalizar()
G.registrar(C, 'esd-lat-comestor.py', 'Comestor, Historia scholastica (PL 198, Corpus 11575), matéria de Esdras', ['comestor-historia-scholastica-esdrae'],
            'corte por DP + âncoras «(I Esdr. N)» de Migne, aproximado; narrativa, não comentário; a matéria vem em dois trechos (Daniel XVI–XX e CAP. II–V depois de Judith)')
