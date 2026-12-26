"""Provérbios, grupo gregos: Orígenes sobre Provérbios.
  - Fragmenta ex commentariis in Proverbia (PG 13, 17–34; fragmentos de catena sob o nome de Orígenes, «ΚΕΦ. Xʹ»): cortado pelas marcas do texto.
  - Expositio in Proverbia (PG 17, 161–252; «ΕΚ ΤΩΝ ΩΡΙΓΕΝΟΥΣ ΕΙΣ ΠΑΡΟΙΜΙΑΣ ΣΟΛΟΜΩΝΤΟΣ ΕΞΗΓΗΣΕΩΝ»; sem marcas de capítulo): cortado pela LXX
    (4-gramas, programação dinâmica monótona; aproximado).
Numeração: pela LXX, levada à hebraica (C.pontuar). Atenção: onde as marcas da PG seguem a ordem grega (Pr 24–31), conferir.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pv-gregos-origenes.py

Grava proverbios/<ccc>/base/origenes-frag-prov.md e origenes-expositio-prov.md."""
import os, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _proverbios_comum as C
_s = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pv-gregos-comum.py'))
G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)

P = 'Origenes_PG 11-17'
AUT = 'Orígenes de Alexandria (c. 185–253)'
problemas, caps_tot, n = [], [], 0

# 1. Fragmenta (marcas)
t, u = G.texto(P, 'Fragmenta ex commentariis in Proverbia.pdf', 'g-origenes-frag-prov.pdf')
if t:
    marc = G.por_marcas_cef(t)
    por = G.cortar_marcas(t, marc)
    G.conferir_caps(por, 'frag')
    caps = G.gravar_por_cap('origenes-frag-prov', 'Orígenes, Fragmenta in Proverbia (catena)', por,
        lambda c: G.campos(AUT, 'Fragmenta ex commentariis in Proverbia (Ἐκ τῶν Ὠριγένους εἰς τὰς Παροιμίας)', f'Pr {c}, pelas marcas «ΚΕΦ.» da PG', 'PG 13, 17–34', u,
                           'fragmentos de catena sobre o capítulo'),
        nota='Fragmentos de catena sob o nome de Orígenes (PG 13, 17–34), cortados pelas marcas «ΚΕΦ.»; marca ilegível foi recomposta pela LXX (conferir). Os números da PG seguem a ordem grega do fim do livro: conferir pelo conteúdo nos caps. 24–31.')
    print('frag', caps); caps_tot += caps; n += len(caps)
else:
    problemas.append('Fragmenta não obtido')

# 2. Expositio (sem marcas)
t, u = G.texto(P, 'Expositio in Proverbia.pdf', 'g-origenes-expositio-prov.pdf')
if t:
    blocos = G.partir(t, 1400)
    cap_b, S = G.dp_lxx(blocos)
    por = G.agrupar(blocos, cap_b)
    G.conferir_caps(por, 'expositio')
    caps = G.gravar_por_cap('origenes-expositio-prov', 'Orígenes, Expositio in Proverbia', por,
        lambda c: G.campos(AUT, 'Expositio in Proverbia (Ἐκ τῶν Ὠριγένους εἰς Παροιμίας Σολομῶντος ἐξηγήσεων)', f'Pr {c} (pela LXX)', 'PG 17, 161–252', u,
                           'trechos do comentário que tocam o capítulo'),
        nota='Excertos de Orígenes (PG 17, 161–252; parte vem de catena e de Evágrio: autoria a conferir). Sem marcas de capítulo no texto: corte aproximado pelos 4-gramas da LXX, em blocos de ~1400 caracteres; conferir pelo versículo.')
    print('expositio', caps); caps_tot += caps; n += len(caps)
else:
    problemas.append('Expositio não obtido')
C.pista(1, 'gregos-origenes', 'Orígenes, De principiis I,2 (Pr 8,22-25 e Sb 7,25), Contra Celsum e Comm. in Cant. citam Pr 8: ver «Pr 8,22-31» (pv-gregos-pr8) e varredura de passagens.')
C.gravar_extras('gregos-origenes')
C.finalizar()
G.registrar('pv-gregos-origenes', 'Orígenes, Fragmenta e Expositio in Proverbia (PG 13 e 17)', caps_tot, n, '; '.join(problemas))
