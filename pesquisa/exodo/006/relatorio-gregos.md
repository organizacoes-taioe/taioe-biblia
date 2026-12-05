# Êxodo 6: relatório do grupo gregos

6 achados em `achados-gregos.json`.

## O que entrou
- `teodoreto-quaest-ex-15-o-nome-nao-revelado-aos-patriarcas` (Teodoreto de Ciro, Quaest. in Ex. XV; trecho 1, vv. 3): Ao dar a Moisés o nome «Eu sou aquele que é», que não revelara aos patriarcas, Deus o honra mais do que a eles; os hebreus chamam esse nome inefável e o escrevem com quatro letras.
- `teodoreto-quaest-ex-16-eliseba-irma-de-naasson` (Teodoreto de Ciro, Quaest. in Ex. XVI; trecho 2, vv. 23): Ao dizer que Eliseba, mulher de Aarão, era irmã de Naasson, chefe de Judá, a Escritura mostra a união da tribo real com a sacerdotal, da qual brotou Cristo, rei e sacerdote.
- `cirilo-de-adoratione-6-eu-vos-tirarei-e-satanas` (São Cirilo de Alexandria, De ador. I; trecho 1, vv. 6,7): Cirilo cita as promessas de Êx 6,6-7 e vê neles a resposta de Deus ao diabo, que tenta arrancar de nós o bom desejo: a Lei nos mostra um auxílio inquebrantável e nos entrega ao verdadeiro salvador.
- `nazianzeno-or-45-15-fugir-do-egito-e-do-farao-invisivel` (São Gregório Nazianzeno, Or. 45, 15; trecho 1, vv. 6): Na Páscoa, Gregório lê a saída do Egito como a fuga do pecado e do faraó invisível, e a libertação do barro e dos tijolos como a libertação do peso da carne.
- `crisostomo-ad-stagirium-3-o-povo-nao-ouviu-por-desanimo` (São João Crisóstomo, Ad Stag. III; trecho 1, vv. 9): Crisóstomo mostra Moisés abatido por ver agravar-se a escravidão depois da promessa de libertação, e o povo que não o ouve porque o cansaço e o desânimo lhe dominam a alma.
- `cirilo-glaph-ex-2-a-palavra-lenta-de-moises-e-aarao-levita` (São Cirilo de Alexandria, Glaph. in Ex. II; trecho 1, vv. 12,30): Cirilo vê na língua pesada de Moisés a figura da Lei, incapaz de anunciar plenamente os oráculos, e em Aarão, o levita que fala por ele, a figura de Cristo, o verdadeiro levita.

## Como se procurou
- Partiu-se do `BASE.md` e do `base/` do capítulo e, na web (khazarzar, PG digital da Univ. do Egeu), baixaram-se e converteram-se por `pdftotext`: Orígenes (*Filocalia*, *De principiis*, *Selecta* e *Fragmenta in Exodum*), Basílio (*Quod Deus non est auctor malorum*, *Hexaêmero*), Nazianzeno (*Or.* 2 e 45), Atanásio (*Ep. ad Serapionem*), Damasceno (*Exposição da fé*), Cirilo (*De adoratione*, *Glaphyra*), Nissa (*Vida de Moisés*), Teodoreto (*Quaest. in Octateuchum*) e **todo o Crisóstomo da PG 47–64** (399 PDFs). O texto grego dos achados foi cortado por script do texto convertido (junção automática de palavras partidas na quebra de linha, depois conferida a olho e por lista de pares suspeitos); não foi conferido contra a imagem da PG.
- Busca por palavra sem acentos (Φαραώ, σκληρ-, βάτραχ-, σκνιπ-, κυνομυι-, δάκτυλος Θεοῦ, ψηλαφητ-, ἀκρίδ-, etc.) em todo o corpus baixado; os resultados foram lidos e escolhidos um a um. Os textos baixados ficaram em `~/.cache/taioe-cont-ex6-10/gregos/` (fora do git).
- Hinografia bizantina (cânones de Moisés, Cânon de André de Creta), Máximo Confessor, Clímaco, Romano o Melodista, Afraates, Jacó de Sarug, Atanásio fora do *Serapião* e os Apotegmas: não procurados nesta rodada.

## Quem não comenta / limites
- Êx 6 é pobre em gregos: Teodoreto (XV e XVI) e Cirilo são os únicos que comentam o capítulo no `base/`; Orígenes grego, Nissa, Procópio (catena, OCR ruim, só repete Teodoreto) e Efrém (o trecho do OCR atribuído a Êx 6 é de Êx 7,12; entrou em Êx 7) não trazem nada de Êx 6.
- Afraates (*Demonstrações* 11, 22, 23, em siríaco) cita Êx 6,2.6-7.29 segundo o `base/`: não li o siríaco, fica como pista (Afraates está em `autores.json`).
- Não achei grego sobre os «lábios incircuncisos» (6,12.30): o que há (Crisóstomo em *In Is.*, *In Mt.*, *In Acta*; Cirilo; Teodoreto XI) comenta Êx 4,10; entrou só a Glaphyra de Cirilo (II, sobre 4,10-16), que serve ao tema da palavra lenta e de Aarão como boca de Moisés (relevância 2). Teodoreto XI já está em Êx 4.
- Nazianzeno, *Or.* 2, 114 (Moisés resistia, Aarão estava pronto): fica como pista para Êx 3–4, não comenta Êx 6.
- Quanto a direitos: Nissa, Teodoreto, Damasceno e Basílio (*Hexaêmero*) seguem edições modernas (citação curta, até 3 a 5 frases); o resto é PG (domínio público).

## Conferência e direitos
- Orígenes (*Filocalia*, ed. Robinson; *Selecta*, PG 12): escritor eclesiástico, sem o título de santo. Basílio, *Quod Deus non est auctor malorum*: atribuído a Basílio na PG 31, de autoria discutida. Todos os autores já constam em `ferramentas/autores.json`; **nenhum autor novo**.
- Gregos (khazarzar): onde o PDF traz as colunas da PG, o campo `edicao` dá a coluna; onde não traz (Nissa, Teodoreto, Basílio *Hexaêmero*, Damasceno), dá a edição moderna e a seção.

## Para o `proximos.md` (outros capítulos do Êxodo)
- **Êx 4,21 / Êx 5**: Crisóstomo, *Ad Stagirium* III (PG 47, 471 ss.: Moisés e o desânimo, Êx 4–14), *In Io.* 68 (PG 59, 376, «endureceu» = «permitiu»).
- **Êx 11–12**: Teodoreto XXII (primogênitos), XXIII (despojo, já em Êx 3) e XXIV (Páscoa); Crisóstomo, *Exp. in Ps.* 134 (PG 55, 395-396: o Egito ferido nos primogênitos, e o Mar Vermelho); Nazianzeno, *Or.* 45, 15 ss. (Páscoa: Egito, barro, ázimos); Nissa II, 89 ss.
- **Êx 13–17**: Crisóstomo, *In dictum Pauli «Nolo vos ignorare»* (1Cor 10: o mar, a nuvem, o maná), *Catecheses ad illuminandos* 3, 24-25 (Êx 14: o faraó afogado e o diabo), *Quod nemo laeditur nisi a se ipso* (as pragas e o maná); Cirilo, *De adoratione* I e II (PG 68, 204 ss.).
- **Êx 20 e 32**: Cirilo, *Glaphyra* II (PG 69, 528-529: o bezerro e Aarão; 516-517: a subida ao monte); Crisóstomo, *Exp. in Ps.* 134 (o resumo do deserto e dos reis).
- **Êx 7,1**: Crisóstomo, *Exp. in Ps.* 11,9 (PG 55, 147).
- **Êx 3–4**: Nazianzeno, *Or.* 2, 114 (Moisés resistia, Aarão estava pronto).

