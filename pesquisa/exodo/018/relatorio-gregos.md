# Êxodo 18: relatório do grupo gregos

7 achados em `achados-gregos.json`.

## O que entrou
- `cirilo-adorat-1-jetro-figura-das-nacoes` (São Cirilo de Alexandria, De adoratione III; trecho 1, vv. 1–12): Cirilo introduz a visita de Jetro, o estrangeiro que vem a Moisés, como figura das nações que Cristo, vencedor do Amalec espiritual, reúne ao antigo rebanho: de dois povos, um só.
- `origenes-hom-ex-18-5-so-livre-quando-chega-ao-monte-de-deus` (Orígenes, Homilias sobre o Êxodo, fragmento grego (sobre Êx 18,5); trecho 1, vv. 5): Orígenes lê «Moisés estava acampado junto ao monte de Deus»: quem saiu do Egito só se vê livre da escravidão quando chega ao monte de Deus, prelúdio do Decálogo.
- `cirilo-adorat-1-jetro-agora-sei-que-o-senhor-e-maior` (São Cirilo de Alexandria, De adoratione III; trecho 1, vv. 9–12): Cirilo vê em Jetro, sacerdote de uma religião de seu povo, o pagão que, ouvindo o relato de Moisés, reconhece que o Senhor é maior que todos os deuses: a Lei é o primeiro ensino que leva ao conhecimento de Deus.
- `crisostomo-mut-nom-3-moises-corrigido-por-um-barbaro` (São João Crisóstomo, Sobre a mudança de nomes, homilia 3, 2; trecho 2, vv. 13–18): Crisóstomo destaca que o sogro de Moisés, estrangeiro e pagão, corrigiu com franqueza o sábio e amigo de Deus, e que Moisés suportou a censura diante de todo o povo.
- `basilio-regras-breves-114-moises-nao-desobedeceu-a-jetro` (São Basílio Magno, Regras breves, pergunta 114; trecho 2, vv. 17–24): Basílio, ao tratar de quem se deve obedecer, lembra que Moisés não desobedeceu a Jetro, que lhe deu um bom conselho: a condição de quem fala não prejudica a obediência ao que é bom.
- `pseudo-basilio-is-conselho-moises-recebeu-o-parecer-de-jetro` (Autor antigo (obra atribuída a São Basílio), Comentário a Isaías, sobre Is 1,26; trecho 2, vv. 17–24): O comentário a Isaías atribuído a Basílio cita Moisés, que, apesar da sua sabedoria e intimidade com Deus, aceitou o parecer de Jetro: é arrogância julgar que não se precisa de conselho.
- `crisostomo-mut-nom-3-moises-aceita-o-conselho-sem-corar` (São João Crisóstomo, Sobre a mudança de nomes, homilia 3, 2; trecho 2, vv. 19–24): Crisóstomo vê em Moisés, que obedece ao conselho de Jetro sem corar diante dos súditos, a lição de nunca se orgulhar da própria sabedoria nem desprezar o conselho dos humildes.

## Como se procurou
- Partiu de `base/` e do `BASE.md` do capítulo (Nissa, Cirilo, Teodoreto, Orígenes grego, Procópio, Efrém, Afraates) e do corpus grego já convertido nas rodadas anteriores (Crisóstomo da PG 47–64 inteiro, Cirilo de Alexandria, Nissa, Nazianzeno, Basílio, Clemente, Justino, Damasceno, Eusébio, Orígenes, Máximo), com busca por regex sem acentos (palavras do versículo na LXX e nomes: «μάννα», «γόμορ», «πέτρα», «Ἀμαλήκ», «Ἰοθόρ», «γνόφος», «σαββατ-», «εἴδωλον»…), lendo e escolhendo cada trecho.
- Baixados do khazarzar (Digital Patrology, Univ. do Egeu) só para este lote: Crisóstomo *In 1Cor.* e *In 2Cor.*, Nazianzeno Or. 28 (*De theologia*), pseudo-Dionísio (*Teologia mística* e *Cartas*) e Inácio (*Cartas genuínas*). Na web, **só o khazarzar**: não consultei Corpus Corporum, vatican.va nem outros sites (o grupo gregos não precisou deles para o grego).
- **Não conferido contra a imagem da PG.** O original é o texto digital; palavras partidas na quebra de linha foram juntadas por script e conferidas por lista de formas desconhecidas; números de página, marcas de coluna e aspas de edição foram tirados. Colunas da PG só onde o PDF as traz; as outras vão marcadas «coluna não conferida».
- Direitos: Nissa (Musurillo), Teodoreto (Fernández Marcos–Sáenz-Badillos), Damasceno (Kotter), Clemente (Stählin) e pseudo-Dionísio (Suchla) seguem edições modernas: `"citação curta"` e 1 a 3 frases. O resto é PG/GCS (domínio público).
- Orígenes só como «escritor eclesiástico» (id `origenes`); nenhum autor da lista proibida.

## Quem não comenta / limites
- **Só 7 achados**, o mínimo do pedido: o grego sobre Jetro é pouco. **Nissa** (*Vida de Moisés*) não trata de Êx 18 (`_ausentes-gregos-nissa`), nem Teodoreto (`_ausentes-gregos-teodoreto`); **Procópio** e **Efrém** (OCR ruim, fim de fila) não usados; Orígenes grego é só um fragmento de *Hom.* 11 (Êx 18,5); a *Hom.* 11 inteira é o latim de Rufino (grupo latinos).
- Cirilo, *Comentário a Zacarias* (sobre Zc 11,8), cita Êx 18,13-26 e fala dos juízes «de toda tribo, conhecedores da Lei»: lido, ficou de fora por ser sobretudo citação. Eusébio, *Praep. ev.* IX (Jetro em Demétrio) e Teodoreto, *Quaest. in Num.* (Jetro ou Raguel): outro assunto.
- Crisóstomo *De mutatione nominum* 3 (a melhor leitura grega de Êx 18,17-24: Jetro «bárbaro» que corrige Moisés) entra em duas partes; o pseudo-Basílio, *Comentário a Isaías*, vem de obra de autoria discutida (id `pseudo-basilio`, já cadastrado).
## Para o `proximos.md`
- **Êx 2,15-22** (Jetro e as filhas): Cirilo *Glaphyra* (Jetro = «excesso», as sete filhas e as nações); Crisóstomo *In Rom.* (PG 60, 667: Jetro, a hospitalidade e o genro estrangeiro).
- **Dt 1,9-18 e Nm 11,16-17** (os chefes de mil e os setenta anciãos): o mesmo trecho do pseudo-Basílio e do Crisóstomo.
