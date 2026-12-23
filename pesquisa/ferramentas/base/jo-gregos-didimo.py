"""Jó, grupo gregos: Dídimo, o Cego (c. 313-398), sobre Jó.
  - Commentarii in Iob (papiros de Tura, ed. Henrichs, PTA 1-2 e 3, 1968-72; PG 39 digital): comentário corrido sobre Jó 1-16 (o que sobrou do papiro), com paginação em linha;
    cortado por capítulo pela LXX (C.pontuar, DP monótono). Edição moderna: só citação curta.
  - Commentarii in Iob «In Catenis» (PG 39, 1119-1154; fragmentos de catena, marcas «ΚΕΦ. Xʹ»).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 jo-gregos-didimo.py

Grava jo/<ccc>/base/didimo-comm-iob-tura.md e didimo-iob-catena.md."""
import os, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jo_comum as C
_s = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'jo-gregos-comum.py'))
G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)

P = 'Didymus the Blind_PG 39'
AUT = 'Dídimo, o Cego (c. 313–398)'
problemas, caps_tot, n = [], [], 0

t, u = G.texto(P, 'Commentarii in Job.pdf', 'g-didimo-job.pdf')
if t:
    bl = G.partir(t, 1500)
    cs, _ = G.dp_lxx(bl)
    por = G.agrupar(bl, cs)
    G.conferir_caps(por, 'Dídimo Tura')
    nota = ('Comentário de Dídimo sobre Jó achado em Tura (1941): o papiro cobre só parte do livro (aqui, até onde o texto digital vai); lacunas e letras duvidosas '
            'marcadas com pontos. Edição moderna (Henrichs e outros, PTA): citação curta. Os números soltos são a paginação do papiro. Corte pela LXX, aproximado.')
    caps = G.gravar_por_cap('didimo-comm-iob-tura', 'Dídimo, o Cego, Commentarii in Iob (Tura)', por,
                            lambda c: G.campos(AUT, 'Commentarii in Iob (papiro de Tura)', f'Jó {c} (LXX, por pontuação)', 'PG 39 digital = Henrichs, PTA 1–2 (1968–72)', u,
                                               'comentário corrido, aproximado (papiro com lacunas)'), nota=nota)
    print('Tura', caps); caps_tot += caps; n += len(caps)
else:
    problemas.append('Dídimo Tura não obtido')

t, u = G.texto(P, 'Commentarii in Job In Catenis.pdf', 'g-didimo-job-catenis.pdf')
if t:
    marc = G.por_marcas_cef(t)
    por = G.cortar_marcas(t, marc)
    G.conferir_caps(por, 'Dídimo catena')
    caps = G.gravar_por_cap('didimo-iob-catena', 'Dídimo, o Cego, fragmentos sobre Jó (catena)', por,
                            lambda c: G.campos(AUT, 'Commentarii in Iob (fragmentos de catena)', f'Jó {c} (LXX, pelas marcas «ΚΕΦ.»)', 'PG 39, 1119–1154', u, 'fragmentos sobre o capítulo'),
                            nota='Fragmentos de catena sob o nome de Dídimo (PG 39, 1119–1154), só os dos capítulos 1–21; cortados pelas marcas «ΚΕΦ.» (LXX).')
    print('catena', caps); caps_tot += caps; n += len(caps)
else:
    problemas.append('Dídimo catena não obtido')
C.finalizar()
G.registrar('jo-gregos-didimo', 'Dídimo, Commentarii in Iob (Tura e catena)', caps_tot, n, '; '.join(problemas))
