"""Pistas gregas do Êxodo (sem baixar nada): homilias e obras que tomam episódios do Êxodo, só com a referência (`gregos-pistas`).

    python3 -I -X utf8 pesquisa/ferramentas/base/ex-gregos-pistas.py

Referências de memória (PG), a CONFERIR antes de citar: o script não baixa os textos. Nada é cortado aqui.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _exodo_comum as C

G = 'gregos-pistas'
KH = 'khazarzar `John Chrysostom_PG 47-64/` (PDF por obra)'
P = [
    # (capítulos, texto)
    ([13, 14], 'São João Crisóstomo, In I Cor. hom. 23 (PG 61, 189–200), sobre 1Cor 10,1-4: «todos foram batizados em Moisés, na nuvem e no mar» — a nuvem e o mar (Êx 13–14) como figura do batismo.'),
    ([16], 'São João Crisóstomo, In I Cor. hom. 23 (PG 61, 189–200), sobre 1Cor 10,3: o maná como «alimento espiritual» (Êx 16).'),
    ([17], 'São João Crisóstomo, In I Cor. hom. 23 (PG 61, 189–200), sobre 1Cor 10,4: «a rocha era Cristo» (Êx 17,6).'),
    ([2, 12, 14], 'São João Crisóstomo, In Hebr. hom. 26 (PG 63, 179–188), sobre Hb 11,23-29: Moisés escondido três meses, a recusa da corte do Faraó, a Páscoa e a travessia do mar Vermelho.'),
    ([3, 4], 'São João Crisóstomo, In Hebr. hom. 5–6 (PG 63, 51–62), sobre Hb 3,1-6 («Moisés fiel como servo em toda a casa»): Moisés e Cristo.'),
    ([32], 'São João Crisóstomo, Adv. Iudaeos orat. 1 e 6 (PG 48, 843 ss.): o bezerro de ouro, para provar a idolatria dos judeus (Êx 32).'),
    ([13, 14], 'São Basílio Magno, De Spiritu Sancto 14, §§ 31–32 (PG 32, 121–125; SC 17 bis): a nuvem e o mar de Êx 13–14 como «batismo» de Moisés e do povo (1Cor 10,1-2).'),
    ([20], 'São Basílio Magno, De Spiritu Sancto 26 (PG 32, 177–181): Moisés entra na nuvem escura do Sinai (Êx 20,21) e a «teologia» do silêncio (a conferir o número do parágrafo).'),
    ([2, 3], 'Clemente de Alexandria, Stromata I, 23–26 (PG 8, 893 ss.): a vida de Moisés — nascimento, educação no Egito, fuga e vocação (Êx 2–3).'),
    ([25, 26, 27, 28], 'Clemente de Alexandria, Stromata V, 6 (PG 9, 45 ss.): o simbolismo do tabernáculo, do véu e das vestes do sumo sacerdote (Êx 25–28).'),
    ([20], 'Clemente de Alexandria, Stromata II, 2 e V, 12 (PG 8 e 9): Moisés «entrou na treva onde estava Deus» (Êx 20,21).'),
    ([12, 14, 16, 19], 'São Gregório Nazianzeno, Or. 45, In sanctum Pascha (PG 36, 624–664): a Páscoa de Êx 12, a travessia do mar, o maná e o Sinai, em chave cristã.'),
    ([33], 'São Gregório Nazianzeno, Or. 28 (Teológica II), 2–3 (PG 36, 25–29): Moisés na fenda da rocha e «as costas» de Deus (Êx 33,18-23).'),
    ([14, 15], 'Santo Atanásio de Alexandria, Epist. fest. (Páscoa) e Orat. contra Arianos II, 12–13 e III (PG 26): a travessia do mar, o cântico de Moisés (Êx 15) e o Verbo como Sabedoria; a conferir.'),
    ([12], 'Santo Atanásio, Epistulae festales 6 e 11 (PG 26, 1379 ss.; ou a versão siríaca de Cureton): a Páscoa da Lei e a Páscoa de Cristo (Êx 12); a conferir.'),
    ([14], 'São Cirilo de Jerusalém, Catechesis mystagogica I, 2–3 (SC 126): Faraó e o mar, figura da renúncia a Satanás e do batismo (Êx 14).'),
    ([34], 'São Gregório de Nissa, Vida de Moisés II, 2.2xx–2.3xx: o rosto glorificado (Êx 34,29-35) quase não aparece; ver o arquivo `nissa-vida-de-moises.md` onde existir.'),
]
for caps, t in P:
    for c in caps:
        C.pista(c, G, t + ' [só pista: referência de memória, não baixada nem conferida]')
C.gravar_extras(G)
print(len(P), 'pistas em', len({c for caps, t in P for c in caps}), 'capítulos')
