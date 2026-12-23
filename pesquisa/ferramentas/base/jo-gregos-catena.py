"""Jó, grupo gregos: pistas (cap. 1) da catena grega, dos autores que só existem em tradução ou edição moderna, e das obras gregas do cache que NOMEIAM Jó muitas vezes
(contagem por nome, sem capítulo: para a pesquisa do capítulo seguir à mão).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 jo-gregos-catena.py

Grava jo/001/base/_pistas-gregos-catena.md."""
import os, sys, re, glob, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jo_comum as C
_s = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'jo-gregos-comum.py'))
G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)

P = lambda l: C.pista(1, 'gregos-catena', l)
P('Catena grega de Jó (Nicetas de Heracleia, séc. XI; ed. Patrício Júnio, Londres 1637, Graece e Latine): scans do Google Books no archive.org '
  '(https://archive.org/details/bub_gb_foIYWSkcYzMC , bub_gb_qxkxbvXdpTUC , bub_gb_Hlz1LR_j4T0C); '
  'o OCR do archive.org lê o grego como lixo em alfabeto latino e as legendas de capítulo (CAP. n) saem trocadas: não deu para cortar por capítulo. O latim de Júnio está no mesmo OCR. '
  'Os fragmentos de Orígenes e de Dídimo que a catena traz estão cortados em origenes-enarr-iob e didimo-iob-catena (PG 17 e 39).')
P('Catena grega de Jó: outros autores só nela (Polícrônio de Apameia, Zacarias de Cesareia, Ecumênio, Olimpiodoro, Severo de Antioquia, este fora da comunhão: não entra): '
  'fragmentos na catena de Nicetas (Júnio 1637) e nos códices; edição moderna da catena: Hagedorn, Die älteren griechischen Katenen zum Buch Hiob (PTA, com direitos). Sem texto digital livre achado.')
P('Teodoro de Mopsuéstia, Comentário a Jó: perdido, só fragmentos na catena (condenado em 553 na pessoa); Teodoreto e Cirilo de Alexandria não deixaram comentário a Jó (as obras sobre Jó que se lhes atribuem são fragmentos de catena).')
P('Juliano, o Ariano, Commentarius in Iob (ed. Hagedorn, PTA 14, 1973) e o «Anônimo ariano» do PG 17: arianos, só pista, não vai ao site; não baixados.')
P('Hesíquio de Jerusalém (séc. V), comentário/homilias sobre Jó: só em armênio, em tradução moderna (com direitos); no grego, o cache traz só homilias de PG 93 sem Jó (pg93_hes_cols.txt). Pista, não baixado.')
P('Efrém, o Sírio: o comentário a Jó está em jo-ori-efrem (Assemani, 1740, OCR; fronteiras aproximadas); os hinos de Nisibis e da Natividade nomeiam Jó (ver _pistas-ori-siriaco.md).')
P('Crisóstomo: De patientia sermo 1 e 2 (PG 60, 723 e 729; espúrios) só citam Jó de passagem; o comentário está em crisostomo-comm-iob e crisostomo-fragm-iob.')
P('Gregório de Nissa e Basílio não deixaram obra sobre Jó; as citações estão nos arquivos *-passagens.md quando a LXX é citada.')
# obras do cache que nomeiam Jó muitas vezes
rx = re.compile(r'ιωβ(?![α-ω])')
conta = []
vistos = set()
for d in sorted(glob.glob(os.path.join(C.RAIZ, 'cache', '*'))):
    for q in glob.glob(os.path.join(d, '*.pdf.txt')):
        n = os.path.basename(q)[:-8]
        if n in vistos or re.search(r'job|iob|comm-job', n, re.I):
            continue
        vistos.add(n)
        t = C.sem_acento(C.ler(q)).lower().replace('ς', 'σ')
        k = len(rx.findall(t))
        if k >= 6:
            conta.append((k, n, C.ler(q).split('\n', 1)[0].strip()))
conta.sort(reverse=True)
for k, n, ti in conta[:40]:
    P(f'{ti} (arquivo {n}): nomeia Jó {k}×; obra do cache da PG; varrer à mão em busca de comentário ao capítulo.')
C.gravar_extras('gregos-catena')
print(len(conta), 'obras com >= 6 menções')
G.registrar('jo-gregos-catena', 'Pistas: catena de Nicetas/Júnio, Polícrônio, Hesíquio, Efrém; obras que nomeiam Jó', [1], 0, 'catena de Júnio (archive.org) com OCR inútil; Hesíquio só em armênio; Polícrônio sem texto digital')
