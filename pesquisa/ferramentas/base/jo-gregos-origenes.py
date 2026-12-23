"""Jó, grupo gregos: Orígenes sobre Jó.
  - Enarrationes in Iob (PG 17, 57-106; fragmentos de catena, «ΩΡΙΓΕΝΟΥΣ ΕΞΗΓΗΤΙΚΑ ΕΙΣ ΤΟΝ ΙΩΒ»): cortado pelas marcas «ΚΕΦ. Xʹ» do texto.
  - Homiliae in Iob (PG 12, 1031-: fragmentos de catena sob o nome de Orígenes; Κεφ. Xʹ): idem.
Numeração da LXX (marcas da própria PG). Não se mistura com a Philocalia nem com os Selecta.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 jo-gregos-origenes.py

Grava jo/<ccc>/base/origenes-enarr-iob.md e origenes-hom-iob.md."""
import os, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jo_comum as C
_s = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'jo-gregos-comum.py'))
G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)

P = 'Origenes_PG 11-17'
AUT = 'Orígenes de Alexandria (c. 185–253)'
problemas, caps_tot, n = [], [], 0
for arq, nome, pref, titulo, obra, ed, nota in [
    ('Enarrationes in Job.pdf', 'g-origenes-enarr-job.pdf', 'origenes-enarr-iob', 'Orígenes, Enarrationes in Iob', 'Enarrationes in Iob (Ἐξηγητικὰ εἰς τὸν Ἰώβ)', 'PG 17, 57–106',
     'Fragmentos de catena sob o nome de Orígenes (PG 17, 57–106), lema a lema; só os capítulos em que a catena cita Orígenes. Cortado pelas marcas «ΚΕΦ.» (LXX); '
     'marca ilegível ou repetida foi recomposta pela ordem (conferir).'),
    ('Homiliae in Job.pdf', 'g-origenes-hom-job.pdf', 'origenes-hom-iob', 'Orígenes (atribuído), Homiliae in Iob', 'Homiliae in Iob (fragmentos de catena)', 'PG 12, 1031–',
     'Fragmentos de catena sob o nome de Orígenes (PG 12), lema a lema; cortados pelas marcas «Κεφ.» (LXX); autoria e extensão a conferir (os fragmentos de Nicetas misturam autores).')]:
    t, u = G.texto(P, arq, nome)
    if not t:
        problemas.append(arq + ' não obtido'); continue
    marc = G.por_marcas_cef(t)
    por = G.cortar_marcas(t, marc)
    G.conferir_caps({c: [x for x in v] for c, v in por.items()}, pref)
    caps = G.gravar_por_cap(pref, titulo, por,
                            lambda c, obra=obra, ed=ed, u=u: G.campos(AUT, obra, f'Jó {c} (LXX, pelas marcas «Κεφ.»)', ed, u, 'fragmentos sobre o capítulo (catena)'), nota=nota)
    print(pref, caps)
    caps_tot += caps; n += len(caps)
C.pista(1, 'gregos-origenes', 'Orígenes, Selecta/Philocalia e Contra Celsum citam Jó (a pergunta «Por quê a Jó o mal?»): ver origenes-passagens (varredura da LXX), a conferir.')
C.gravar_extras('gregos-origenes')
C.finalizar()
G.registrar('jo-gregos-origenes', 'Orígenes, Enarrationes e Homiliae in Iob (catena)', caps_tot, n, '; '.join(problemas))
