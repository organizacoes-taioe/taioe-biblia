"""Pistas gregas do Levítico (sem baixar nada): obras e homilias que tomam passagens do Levítico, só com a referência (`gregos-pistas`).

    python3 -I -X utf8 pesquisa/ferramentas/base/lv-gregos-pistas.py

Referências de memória (PG, SC), a CONFERIR antes de citar: o script não baixa os textos. Nada é cortado aqui. Cada linha vai ao `_pistas-gregos-pistas.md` do capítulo.
Verificado por script (pontuação pela LXX do Levítico, sem achado): Crisóstomo, In Hebr. (34 homilias); Basílio, Homiliae super Psalmos (Sl 14: só o versículo do salmo); Gregório de Nissa, Contra usurarios.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _levitico_comum as C

G = 'gregos-pistas'
P = [
    # (capítulos, texto)
    ([16], 'Pseudo-Barnabé (Carta de Barnabé) 7,3-11 (SC 172): os dois bodes do Dia da Expiação (Lv 16) como figura de Cristo; a conferir os parágrafos.'),
    ([11], 'Pseudo-Barnabé 10 (SC 172): o sentido espiritual das carnes puras e impuras (Lv 11: o porco, a águia, a lebre, a hiena, a doninha).'),
    ([14, 16], 'São Justino Mártir, Diálogo com Trifão 40 (PG 6, 561 ss.): os dois bodes do jejum de Lv 16 e a oferta de flor de farinha pelo leproso purificado (Lv 14,10) como figuras da Eucaristia; a conferir.'),
    ([11], 'Carta de Aristeias §§ 128–171 (judaísmo helenístico, citado por Padres): o sentido simbólico dos animais puros e impuros de Lv 11; sem edição patrística; só como contexto.'),
    ([16, 23], 'São João Crisóstomo, In Hebr. hom. 15–17 (PG 63, 119–140 aprox.), sobre Hb 8,3–9,14: o tabernáculo, o Santo dos Santos e o Dia da Expiação de Lv 16; as homilias comentam o texto de Hebreus, não o Levítico (por isso a LXX não pontua). Ver Hebreus.'),
    ([13, 14], 'São João Crisóstomo, In Matth. hom. 25 (PG 57, 327 ss.), sobre Mt 8,1-4 («mostra-te ao sacerdote e oferece a oferta que Moisés ordenou»): a lei do leproso purificado (Lv 13–14); a conferir a numeração da homilia.'),
    ([23], 'São João Crisóstomo, Adversus Iudaeos orat. 1–8 (PG 48, 843 ss.), em especial 4: os jejuns e as festas dos judeus (Lv 23: trombetas, Dia da Expiação, tendas) e a proibição de jejuar com eles; a conferir.'),
    ([25], 'São Basílio Magno, Homilia sobre o Salmo 14 (PG 29, 264 ss.), «Contra os que emprestam a juros»: cita Sl 14,5 («não deu o seu dinheiro a juros») e a lei da usura (Lv 25,35-37; Dt 23,20); a conferir a citação de Lv.'),
    ([25], 'São Gregório de Nissa, Contra usurarios (PG 46, 433 ss.): sobre a usura, citando «não emprestarás a juros ao teu irmão» (Lv 25,36; Dt 23,20); a conferir.'),
    ([25], 'São Gregório Nazianzeno, Or. 14, De pauperum amore (PG 35, 857 ss.): o sábado da terra e o jubileu (Lv 25) a favor dos pobres, o repouso dos escravos e dos animais; a conferir os parágrafos.'),
    ([18, 20], 'São Basílio Magno, Epist. 188 e 199 (cânones, PG 32, 664 ss. e 715 ss.; ed. Courtonne): penas por incesto e bestialidade, com referência à lei de Lv 18 e 20; a conferir.'),
    ([19], 'Clemente de Alexandria, Paedagogus III, 11 (PG 8, 665 ss.): a barba e o cabelo, com Lv 19,27 («não rasparão a barba» ); e Strom. II, 18 (PG 8, 1008 ss.): «ama o teu próximo como a ti mesmo» (Lv 19,18), citado como lei de Moisés; a conferir.'),
    ([11, 12, 15, 18], 'Clemente de Alexandria, Stromata III, 7–11 (PG 8, 1137 ss.) e VII (PG 9): as leis de pureza sexual e alimentar (Lv 11, 12, 15, 18) lidas em sentido moral; a conferir.'),
    ([21], 'Clemente de Alexandria, Stromata VII, 1 e 3 (PG 9, 405 ss.): o sacerdote «gnóstico» e a pureza exigida do sacerdote (Lv 21); a conferir.'),
    ([16], 'Clemente de Alexandria, Stromata V, 6 (PG 9, 45 ss.): o véu do templo e as vestes do sumo sacerdote no Dia da Expiação (linho, Lv 16,4); a conferir.'),
    ([16, 23], 'Santo Atanásio de Alexandria, Epistulae festales 5, 6 e 11 (PG 26, 1379 ss.; ed. Lefort): as festas (Lv 23) e a Páscoa; a Epist. 6 comenta Lv 23; a conferir.'),
    ([24], 'Epifânio de Salamina, Panarion 33,3–7 (Carta de Ptolomeu a Flora; GCS 25, 450 ss.): a lei de talião (Lv 24,20: «olho por olho») e a divisão da lei em três partes; a conferir.'),
    ([1, 2, 3, 4, 5, 6, 7], 'Eusébio de Cesareia, Demonstratio Evangelica I, 10 (GCS 23; PG 22, 76 ss.): a razão dos sacrifícios do Levítico e o sacrifício único de Cristo; a conferir os capítulos.'),
    ([1], 'Hesíquio de Jerusalém, Interpretatio in Leviticum (PG 93, 787–1180): comentário em 7 livros, só em versão latina (o grego se perdeu): tema do grupo dos latinos; a conferir se já foi baixado.'),
    ([1], 'Isidoro de Pelúsio, Epistolae (PG 78, 177–1674; 5 livros): procurar as cartas que citam o Levítico (animais puros e impuros, lepra, sacrifícios). Referências específicas não conferidas: sem passagem localizada.'),
    ([13, 14], 'Cirilo de Alexandria, Commentarii in Lucam (PG 72, sermão 12, sobre Lc 5,12-14: o leproso): a lei do Levítico sobre a lepra; também no Comentário a Isaías e nos Doze Profetas (Zc 3, o sumo sacerdote Josué); a conferir.'),
    ([12], 'São Gregório de Nissa e Cirilo, Homilias sobre a Purificação de Maria (Hypapante; Lc 2,22-24): Lv 12,2-8; ver as homilias Hypapante de Hesíquio de Jerusalém (PG 93, khazarzar «Hesychius_PG 93»: Homilia i/ii de Hypapante); a conferir.'),
    ([16], 'Gregório de Nissa, De vita Moysis II, 2.174 ss. e Hom. in Cant. (GNO VI): a tenda e a entrada do sumo sacerdote no Santo dos Santos (Lv 16,2) como imagem da entrada da alma; a conferir.'),
]
for caps, t in P:
    for c in caps:
        C.pista(c, G, t + ' [só pista: referência de memória, não baixada nem conferida]')
C.gravar_extras(G)
print(len(P), 'pistas em', len({c for caps, t in P for c in caps}), 'capítulos')
