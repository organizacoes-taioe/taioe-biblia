"""Jó, grupo gregos: Olimpiodoro de Alexandria (diácono, séc. VI), Commentarii in Iob (PG 93, 13-470; texto digital da edição de Hagedorn, PTA 24, 1984, com a paginação em linha).
Comentário corrido, lema a lema, pela LXX; cortado por capítulo pela citação da LXX (C.pontuar, DP monótono, blocos de ~1500 caracteres). Aproximado: conferir.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 jo-gregos-olimpiodoro.py

Grava jo/<ccc>/base/olimpiodoro-comm-iob.md."""
import os, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jo_comum as C
_s = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'jo-gregos-comum.py'))
G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)

t, u = G.texto('Olympiodus Deacon of Alexandria_PG 93', 'Commentarii in Job.pdf', 'g-olimpiodoro-job.pdf')
problemas = ''
caps = []
if t:
    bl = G.partir(t, 1500)
    cs, _ = G.dp_lxx(bl)
    por = G.agrupar(bl, cs)
    G.conferir_caps(por, 'Olimp.')
    nota = ('Comentário corrido de Olimpiodoro (séc. VI): cada lema da LXX é seguido de explicação (literal e moral). Edição crítica moderna '
            '(Hagedorn, PTA 24, 1984; PG 93, 13–470): usar só como citação curta. Corte por capítulo pela citação da LXX (4-gramas), '
            'aproximado; os números soltos no texto são a paginação da edição. A «Hipótese» (prefácio) está no cap. 1.')
    caps = G.gravar_por_cap('olimpiodoro-comm-iob', 'Olimpiodoro de Alexandria, Commentarii in Iob', por,
                            lambda c: G.campos('Olimpiodoro, diácono de Alexandria (séc. VI)', 'Commentarii in Iob (Ὑπόμνημα εἰς τὸν Ἰώβ)',
                                               f'Jó {c} (LXX, por pontuação)', 'PG 93, 13–470 (= Hagedorn, PTA 24, 1984)', u,
                                               'o capítulo inteiro (comentário corrido, aproximado)'), nota=nota)
    print('caps', caps)
else:
    problemas = 'Commentarii in Job (Olimpiodoro) não obtido'
C.finalizar()
G.registrar('jo-gregos-olimpiodoro', 'Olimpiodoro de Alexandria, Commentarii in Iob', caps, len(caps), problemas)
