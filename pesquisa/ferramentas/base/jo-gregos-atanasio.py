"""Jó, grupo gregos: Atanásio, Scholia in Iob (PG 27, 1344-1348; contra os arianos, sobre «Gn 1,2» de Jó: os filhos) e Sermo de patientia (PG 28; só pista).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 jo-gregos-atanasio.py

Grava jo/<ccc>/base/atanasio-scholia-iob.md."""
import os, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jo_comum as C
_s = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'jo-gregos-comum.py'))
G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)

t, u = G.texto('Athanasius the Great of Alexandria_ PG 25-28', 'Scholia in Job.pdf', 'g-atanasio-scholia-job.pdf')
problemas, caps = '', []
if t:
    bl = G.partir(t, 1500)
    cs, _ = G.dp_lxx(bl)
    por = G.agrupar(bl, cs)
    G.conferir_caps(por, 'Atanásio')
    caps = G.gravar_por_cap('atanasio-scholia-iob', 'Santo Atanásio, Scholia in Iob', por,
                            lambda c: G.campos('Santo Atanásio de Alexandria (c. 296–373)', 'Scholia in Iob', f'Jó {c} (LXX, por pontuação)', 'PG 27, 1344–1348 (Scholia in Job)', u, 'escólios sobre o capítulo'),
                            nota='Escólios curtos de catena (contra os arianos: Jó 1,2 «ἐγένοντο», o sentido de «fazer»/«gerar»); autoria a conferir.')
    print(caps)
else:
    problemas = 'Scholia não obtido'
C.pista(1, 'gregos-atanasio', 'Atanásio (atribuído), Sermo de patientia (PG 28; Jó como modelo de paciência, uma menção); só pista. https://khazarzar.skeptik.net/pgm/PG_Migne/Athanasius%20the%20Great%20of%20Alexandria_%20PG%2025-28/Sermo%20de%20patientia.pdf')
C.gravar_extras('gregos-atanasio')
C.finalizar()
G.registrar('jo-gregos-atanasio', 'Atanásio, Scholia in Iob', caps, len(caps), problemas)
