"""Pistas gregas de Juízes (sem baixar nada além das conferências já feitas): só a referência, a CONFERIR (`gregos-pistas`).

    python3 -I -X utf8 pesquisa/ferramentas/base/jz-gregos-pistas.py

Verificado por script (palavras-chave Γεδε-, Βαράκ, Σαμψ-, Ἰεφθ-, Δεββ-, Ἀβιμέλ-, Κριτ-, sem achado): Cirilo de Alexandria, *De adoratione* (PG 68, 1,4 M de caracteres);
Gregório de Nissa, *Vida de Moisés* e *In diem luminum*; Crisóstomo, *In Jordanem fluvium*, *In sanctam theophaniam* e *De baptismo Christi*; Dídimo, *Commentarii in Octateuchum
et Reges* (PG 39, 1109 ss.: o PDF do khazarzar é só um extrato de 3 KB com Gn). O que vale ficou nos outros scripts (`jz-gregos-teodoreto/procopio/origenes/crisostomo`).
O resto é referência de memória (PG, GCS, SC, edições), a CONFERIR antes de citar: o script não baixa os textos. Cada linha vai ao `_pistas-gregos-pistas.md` do capítulo.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _juizes_comum as C

G = 'gregos-pistas'
P = [
    # (capítulos, texto)
    (list(range(1, 22)), 'Nicéforo Teotoques (ed.), Σειρὰ ἑνὸς καὶ πεντήκοντα ὑπομνηματιστῶν εἰς τὴν Ὀκτάτευχον καὶ τὰ τῶν Βασιλειῶν, Leipzig 1772–1773, 2 vols.: a grande catena grega do Octateuco (Juízes no 2.º vol.), com Orígenes, Teodoreto, Procópio, Cirilo, Dídimo, Severiano e outros; não está no khazarzar (o PDF «Commentarii in Octateuchum et Reges» de Dídimo traz só 3 KB, de Gênesis). Procurar o volume digitalizado (Google Books / archive.org) e conferir as passagens de Juízes; o texto de Procópio (PG 87/1) já foi cortado em procopio-commentarii-in-iudices.md.'),
    (list(range(1, 22)), 'Flávio Josefo, Antiquitates Iudaicae V (grego; ed. Niese, Berlim 1887–1895; Loeb): o relato de Juízes (Jz 1–21), com Aod, Débora, Gedeão, Jefté, Sansão, Micas e Benjamim recontados; muito usado pelos Padres (p. ex., Crisóstomo e Teodoreto). Só contexto, não é Padre; a conferir a numeração (§§ 1–317 de Ant. V).'),
    ([1, 2, 3], 'Clemente de Alexandria, Stromata I, 21 (PG 8, 840 ss.; GCS 52): a cronologia dos Juízes (os anos de cada juiz depois de Josué), em paralelo com a de Eusébio (Chronicon e Canones, GCS 20/47); a conferir os §§ 125–132.'),
    ([1, 2], 'Eusébio de Cesareia, Onomasticon (GCS 11/1, Klostermann; com a versão de Jerônimo): entradas sobre lugares de Juízes (Bocim, Gabaá, Gaza, Aialon, Silo, Bezec, Ramot de Galaad); a conferir; o De situ de Jerônimo (latim) já foi cortado em outro grupo.'),
    ([2], 'Crisóstomo, In epistulam ad Hebraeos hom. 3 (PG 63, ~35): «os anjos antes da Lei: em Bocim, nos Juízes, em Sansão» (Hb 2,2); texto já cortado em crisostomo-hebreus-hom3-juizes.md.'),
    ([4], 'Teodoreto de Ciro, Quaestiones in Iudices X–XII (Jabin de Hasor; Débora profetisa), já cortadas em teodoreto-quaestiones-in-iudices.md; o cântico de Débora (Jz 5) só tem comentário grego em Procópio (cortado) e no Efrém atribuído (latim).'),
    ([4, 5], 'Cirilo de Alexandria, Glaphyra: só vai até Deuteronômio (sem Juízes); Cirilo, Fragmenta in libros Regum (PG 69, 678 ss., khazarzar «Fragmenta in libros Regum.pdf»): fragmentos de catena sobre Reis; conferir se há retorno a Jz 4–5 (Débora e Jael); não conferido.'),
    ([11], 'Jefté (Jz 11,30-40): tema clássico dos Padres sobre o voto temerário; no grego, Teodoreto (Quaestiones in Iudices XX, já cortada), Orígenes (Selecta in Iudices e as Homiliae latinas) e Crisóstomo (In Hebr. hom. 27, Hb 11,32, já cortada); também Procópio (cortado). Pistas a procurar à mão: Crisóstomo, De statuis hom. 14–15 sobre os juramentos (PG 49), onde pode citar Jefté; a CONFERIR.'),
    ([13, 14, 15, 16], 'Sansão: Teodoreto (Quaestiones XXI–XXIII, cortadas), Procópio (peça única sobre Jz 14–16, cortada), Efrém (atribuído; latim de Assemani, cortado), Orígenes (Selecta, o nazireu), Crisóstomo (In Hebr. hom. 27, cortada). Hesíquio de Jerusalém e Gregório de Nissa: sem passagem localizada. Narsai, «On Samson» (Digital Syriac Corpus nº 101): fora da comunhão com Roma, só pista (ver jz-ori-siriaco.py).'),
    ([6], 'O sinal do velo de Gedeão (Jz 6,36-40) como figura da Encarnação e da Virgem: tema dos hinos e das homilias marianas bizantinas (Romano o Melode, o Akathistos: «a orvalhada da Virgem»; Proclo de Constantinopla, Hom. 5); a CONFERIR as passagens (Romano, SC 99; Proclo, PG 65, 716 ss.).'),
    ([17, 18, 19, 20, 21], 'Jz 17–21 (Micas, os danitas, o levita de Gabaá, a guerra contra Benjamim): o comentário grego conservado é só o de Procópio (cortado em Jz 19 e 20) e as Quaestiones XXIV–XXVIII de Teodoreto; Orígenes tem escólios curtos (Jz 17,5; 20,21; 21,20-21). Nada de Crisóstomo localizado; a CONFERIR no catálogo da catena de Nicéforo.'),
]
for caps, t in P:
    for c in caps:
        C.pista(c, G, t + ' [só pista: referência de memória, não baixada nem conferida]')
C.ausente(1, G, 'Cirilo de Alexandria (De adoratione), Gregório de Nissa (Vida de Moisés, In diem luminum), Crisóstomo (In Jordanem fluvium; In sanctam theophaniam; De baptismo Christi) e Dídimo (extrato do PDF de PG 39): conferidos por palavras-chave de Juízes, sem nenhuma ocorrência.')
C.gravar_extras(G)
print(len(P), 'pistas em', len({c for caps, t in P for c in caps}), 'capítulos')
