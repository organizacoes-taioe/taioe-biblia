"""São Cirilo de Alexandria sobre Josué: De adoratione et cultu in spiritu et veritate (as falas que citam Josué), por capítulo de Josué (NV).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/js-grc-cirilo.py

Baixa UMA vez, da «Ψηφιακή Πατρολογία» (khazarzar), «Cyril of Alexandria_PG 68-77/De adoratione et cultu in spiritu et veritate.pdf» (PG 68, 133–1125;
cache: cirilo-deadoratione.pdf; o PDF é apagado depois de extrair o texto, que fica em .txt) e grava josue/<ccc>/base/cirilo-de-adoratione-josue.md.
Glaphyra in Pentateuchum (PG 69, 9–678) cobre só Gn–Dt: não há Glaphyra sobre Josué (anotado em _ausentes).
O texto é dividido nas falas do diálogo ({ΚΥΡ.}/{ΠΑΛΛ.}); entram só as falas com as frases-chave de FRASES (Cirilo cita Josué em poucos lugares: a pontuação
pela LXX dava falsas coincidências com Dt e Nm). Alusões sem citação ficam de fora: a pesquisa do capítulo deve completar. «Colunas da PG» saem dos marcadores «68.NNN».
"""
import bisect, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _josue_comum as C

U = C.khazarzar_url('Cyril of Alexandria_PG 68-77', 'De adoratione et cultu in spiritu et veritate.pdf')
if not os.path.exists(C.caminho('cirilo-deadoratione.pdf.txt')):  # o PDF é apagado no fim; o .txt basta
    C.baixar(U, 'cirilo-deadoratione.pdf', minimo=1000)
A = C.pdf_linhas('cirilo-deadoratione.pdf')
texto = '\n'.join(A)
cortes = [0] + [m.start() for m in re.finditer(r'\{(?:ΚΥΡ|ΠΑΛΛ)\.\}', texto)] + [len(texto)]
unidades = [(a, texto[a:b]) for a, b in zip(cortes, cortes[1:]) if b - a >= 200]
marcas_pg = [(m.start(), int(m.group(2))) for m in re.finditer(r'\b(68)\.(\d{3,4})\b', texto)]
pos_pg = [p for p, c in marcas_pg]


def col_em(p):
    k = bisect.bisect_right(pos_pg, p) - 1
    return marcas_pg[k][1] if k >= 0 else None


# Cirilo cita Josué em poucos lugares, e a pontuação pela LXX acusa muita falsa coincidência (as listas dos povos de Dt, Nm 13–14 e Nm 22–36 repetem
# vocabulário de Josué). Por isso o script só escolhe as falas que contêm uma destas frases-chave (achadas lendo todas as falas que dizem «τοῦ Ναυῆ»,
# «Ἄχαρ», «Ἱεριχώ», «Ῥαάβ» ou «Γαβαών»); cada frase vai aos capítulos indicados. As falas que citam Josué só de passagem (Nm 14, Caleb e Josué) ficam de fora.
FRASES = [('μαχαίραις αὐτοὺς περιέτεμε πετρίναις', [5], 'Js 5,2-3 (a circuncisão com facas de pedra, figura da circuncisão em Cristo)'),
          ('Ῥαὰβ τὴν πόρνην περιποιεῖσθε', [6], 'Js 6 (o cerco de Jericó, o anátema, Raab poupada)'),
          ('τὴν Ἱεριχὼ κατὰ τὴν ἑβδόμην ἡμέραν', [6], 'Js 6 (Jericó tomada no sétimo dia, o sábado)'),
          ('Ἔλαβε, φησὶν, Ἄχαρ', [7], 'Js 7 (Acã e o anátema)'), ('Ἄχαρ δὴ οὖν, οὐκ ἐκ θησαυροῦ Χριστοῦ', [7], 'Js 7 (Acã)'),
          ('Παραδειχθέντα δὴ τὸν Ἄχαρ', [7], 'Js 7,19-26 (a confissão e a pena de Acã)'), ('οἱ ἀπὸ Γαβαών', [9], 'Js 9 (os gabaonitas)')]
import unicodedata
por = {c: [] for c in C.CAPS}
for fr, caps, ref in FRASES:
    f = unicodedata.normalize('NFC', fr)
    ach = [(a, u) for a, u in unidades if f in re.sub(r'\s+', ' ', unicodedata.normalize('NFC', u))]
    assert ach, fr
    for a, u in ach:
        for cap in caps:
            if not any(x[0] == a for x in por[cap]):
                por[cap].append((a, u, ref))
for cap in por:
    por[cap].sort(key=lambda x: x[0])
C.pista(2, 'js-cirilo', 'Cirilo de Alexandria, De adoratione, PG 68, 357 (a fala sobre o anátema de Jericó, Js 6,17): cita «Ῥαὰβ τὴν πόρνην περιποιεῖσθε»; ver josue/006/base/cirilo-de-adoratione-josue.md.')
C.pista(3, 'js-cirilo', 'Cirilo de Alexandria, De adoratione, PG 68, 257: «Ἰησοῦς ὁ τοῦ Ναυῆ διαβιβάσας τὸν Ἰορδάνην…» (a circuncisão de Js 5); ver josue/005/base/cirilo-de-adoratione-josue.md.')

n_arq = 0
for cap in C.CAPS:
    partes = por[cap]
    if not partes:
        C.ausente(cap, 'js-cirilo', 'Cirilo de Alexandria, De adoratione: nenhuma fala cita este capítulo (frases-chave); a Glaphyra in Pentateuchum cobre só Gn–Dt.')
        continue
    corpo = '\n\n'.join(f'**[De adoratione, PG 68, {col_em(a)}; ' + n + ']**\n\n' + u.strip()
                        for a, u, n in partes)
    cs = [col_em(a) for a, u, n in partes] + [int(x) for x in re.findall(r'\b68\.(\d{3,4})\b', corpo)]
    campos = {
        'Autor': 'São Cirilo de Alexandria (c. 376–444)',
        'Obra': 'De adoratione et cultu in spiritu et veritate (as falas que citam Josué)',
        'Passagem': f'Js {cap}; {len(partes)} fala(s) do diálogo com Paládio, PG 68, ' + ', '.join(str(x) for x in sorted(set(col_em(a) for a, u, n in partes))),
        'Edição': f'PG 68, {min(cs)}–{max(cs)} (a obra: PG 68, 133–1125)',
        'Fonte': U,
        'Cobre': 'só as falas que citam este capítulo (ver Nota); não é a obra inteira nem as alusões sem citação',
        'Oriental': 'sim',
        'Língua': 'grc',
    }
    nota = ('Seleção por frases-chave (ver o script): o diálogo é dividido nas falas ({ΚΥΡ.} Cirilo, {ΠΑΛΛ.} Paládio) e entra a fala que cita este episódio de Josué. O rótulo diz a coluna da PG. '
            'A fala inteira entra (pode ser longa; cortar o trecho do capítulo). Alusões e citações curtas podem faltar. Texto da PG 68 (khazarzar), colunas «[PG 68, N]».')
    C.gravar(cap, 'cirilo-de-adoratione-josue', 'São Cirilo de Alexandria, De adoratione (trechos sobre Josué)', campos, corpo, nota)
    n_arq += 1
    print(f'Js {cap:2d}: {len(partes)} falas, {len(corpo)//1024 or 1} KB, PG 68 {sorted(set(col_em(a) for a,u,n in partes))[:6]}')
print(n_arq, 'arquivos')
C.apagar('cirilo-deadoratione.pdf')
C.gravar_extras('js-cirilo')
C.finalizar()
