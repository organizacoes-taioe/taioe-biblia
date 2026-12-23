"""Jó, grupo gregos: São João Crisóstomo.
  - Commentarius in Iob (ed. crítica de Hagedorn, PTA 35, 1990; texto digital da «Ψηφιακή Πατρολογία», com as marcas «cap,v» no corpo; numeração da LXX):
    cortado por capítulo pelas marcas; o texto antes da 1.ª marca (e o prefácio) vai ao cap. 1.
  - Fragmenta in Iob (PG 64, 505-656; catena atribuída a Crisóstomo, autoria a conferir): cortado pela LXX de Jó (C.pontuar, DP monótono).
  - De patientia sermo 1 e 2 (PG 60, 723 e 729; espúrios): só pista (citam Jó de passagem).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 jo-gregos-crisostomo.py

Grava jo/<ccc>/base/crisostomo-comm-iob.md, crisostomo-fragm-iob.md (e _pistas-gregos.md). Cortes pela LXX: conferir antes de citar."""
import os, sys, re, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jo_comum as C
_s = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'jo-gregos-comum.py'))
G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)

AUT = 'São João Crisóstomo (c. 349–407)'
P = 'John Chrysostom_PG 47-64'
problemas = []
arquivos, caps_tot = 0, []

# ---- 1. Commentarius in Iob, pelas marcas
t, u = G.texto(P, 'Commentarius in Job.pdf', 'g-crisostomo-comm-job.pdf')
if t:
    ms, cur = [], 1
    for m in re.finditer(r'(?<![\d,.])(\d{1,2}),(\d{1,2})[a-z]{0,2}(?![\d,])', t):
        c, v = int(m.group(1)), int(m.group(2))
        if cur <= c <= cur + 2 and v <= 45:
            ms.append((m.start(), c))
            cur = c
    ini = {}
    for pos, c in ms:
        ini.setdefault(c, pos)
    caps = sorted(ini)
    por = {}
    for i, c in enumerate(caps):
        a = 0 if i == 0 else ini[c]
        fim = ini[caps[i + 1]] if i + 1 < len(caps) else len(t)
        trecho = '\n'.join(G.limpo(t[a:fim]))
        por[c] = [trecho]
    G.conferir_caps({c: [x[0]] for c, x in por.items()}, 'Comm.')
    nota = ('Edição crítica moderna (Hagedorn, PTA 35, 1990): o texto digital segue-a com as marcas «capítulo,versículo» (numeração da LXX) no corpo; '
            'direitos da edição moderna: usar só como citação curta. O texto antes da primeira marca (prefácio) está no cap. 1.')
    G.gravar_por_cap('crisostomo-comm-iob', 'São João Crisóstomo, Commentarius in Iob', por,
                     lambda c: G.campos(AUT, 'Commentarius in Iob (Ὑπόμνημα εἰς τὸν μακάριον Ἰώβ)', f'Jó {c} (LXX, pelas marcas do texto)',
                                        'Hagedorn, PTA 35 (1990) = Ψηφιακή Πατρολογία (texto sem aparato)', u,
                                        'o capítulo inteiro (comentário corrido: lemas e explicação)'), nota=nota)
    arquivos += len(por); caps_tot += list(por)
    print('Comm.: caps', sorted(por), 'marcas', len(ms))
else:
    problemas.append('Commentarius in Job não obtido')

# ---- 2. Fragmenta in Iob (catena), pela LXX
t, u = G.texto(P, 'Fragmenta in Job.pdf', 'g-crisostomo-frag-job.pdf')
if t:
    bl = G.partir(t, 1400)
    cs, _ = G.dp_lxx(bl)
    por = G.agrupar(bl, cs)
    G.conferir_caps(por, 'Fragm.')
    nota = ('Fragmentos de catena sob o nome de Crisóstomo (PG 64, 505–656; autoria a conferir). Corte por capítulo pela citação da LXX '
            '(4-gramas, sequência monótona): aproximado; conferir na PG. O prefácio (Προοίμιον) está no cap. 1.')
    G.gravar_por_cap('crisostomo-fragm-iob', 'São João Crisóstomo (atribuído), Fragmenta in Iob', por,
                     lambda c: G.campos(AUT + ' (atribuído)', 'Fragmenta in Iob (catena)', f'Jó {c} (LXX, por pontuação)',
                                        'PG 64, 505–656', u, 'trechos de catena sobre o capítulo (aproximado)'), nota=nota)
    arquivos += len(por); caps_tot += list(por)
    print('Fragm.: caps', sorted(por))
else:
    problemas.append('Fragmenta in Job não obtido')

# ---- 3. pistas
C.pista(1, 'gregos-crisostomo', 'Crisóstomo (espúrio), De patientia sermo 1 (PG 60, 723-728): cita Jó 3,17 («morte, repouso do homem») e o exemplo de Jó; só pista. https://khazarzar.skeptik.net/pgm/PG_Migne/John%20Chrysostom_PG%2047-64/De%20patientia%20sermo%201.pdf')
C.pista(1, 'gregos-crisostomo', 'Crisóstomo (espúrio), De patientia sermo 2 (PG 60, 729-): Jó como atleta da paciência; só pista. https://khazarzar.skeptik.net/pgm/PG_Migne/John%20Chrysostom_PG%2047-64/De%20patientia%20sermo%202.pdf')
C.pista(1, 'gregos-crisostomo', 'Crisóstomo, Ad Stagirium a daemone vexatum, De diabolo tentatore, Epistulae ad Olympiadem e De gloria in tribulationibus (Jó como modelo na provação): ver crisostomo-passagens (varredura da LXX), a conferir.')
C.gravar_extras('gregos-crisostomo')
C.finalizar()
G.registrar('jo-gregos-crisostomo', 'Crisóstomo, Commentarius in Iob e Fragmenta in Iob', caps_tot, arquivos, '; '.join(problemas))
