# Relatório antigos-b: Provérbios 8 (18 achados)

## O que entrou
- São Bernardo de Claraval, *Sermões sobre o Cântico dos Cânticos*, Sermão 69 sobre o Cântico, 7-8 (PL 183, 1116), v. 17: Quem ama a Sabedoria encontra-a, mas não a antecipa: ela vigia com quem vigia e ama mais e primeiro.
- São Fulgêncio de Ruspe, *Sermões*, Sermão 4, sobre a Epifania e o massacre dos inocentes (PL 65, 733-734), v. 15: Herodes teme o rei menino sem saber que todo reino vem dele, a Sabedoria que diz: «Por mim reinam os reis».
- Santo Ambrósio, *Caim e Abel*, Caim e Abel I, 5, 15 (PL 14, 324), v. 10,11: O prazer promete dinheiro e ouro e tira a instrução; quem escuta a Sabedoria prefere a disciplina ao dinheiro.
- São Beda, o Venerável, *Homilias*, Homilia no domingo depois da Epifania (PL 94, 64-65), v. 12,14,15,34: Jesus menino, a Sabedoria que diz «feliz o homem que me escuta», senta-se para ouvir os doutores e ensina a humildade de aprender.
- São Jerônimo, *Cartas*, Carta 140, a Ciprião, 6 (PL 22, 1170-1171), v. 22,25: Jerônimo explica que o hebraico de Pr 8,22 diz «possuiu», não «criou»: posse significa que o Filho esteve sempre no Pai.
- Santo Agostinho, *Cartas*, Carta 102, questão 5, 28-29 (PL 33, 382), v. 25: Contra a objeção de que Salomão nega um Filho de Deus: a Sabedoria que diz «antes de todas as colinas me gerou» é Cristo.
- Santo Agostinho, *A Trindade*, A Trindade I, 12, 24 (PL 42, 837), v. 22,25: Agostinho distribui o poema: «gerou-me» diz o que Cristo é como Deus; «criou-me, princípio dos caminhos», o que ele se fez por nós.
- Santo Hilário de Poitiers, *A Trindade*, A Trindade IV, 21 (PL 10, 112), v. 27,30,31: A Sabedoria que estava junto de Deus quando firmava a terra é o Filho: o Pai fala, o Filho ordena, e a obra é de ambos.
- Ruperto de Deutz, *A glorificação da Trindade*, A glorificação da Trindade III, 20 (PL 169, 72), v. 30,31: As delícias da Sabedoria com os filhos dos homens dizem que a Encarnação do Verbo estava no propósito de Deus desde antes da criação.
- Balduíno de Cantuária, *Tratados diversos*, Tratado 1, sobre o Santíssimo Sacramento da Eucaristia (PL 204, 405), v. 31: «As minhas delícias eram estar com os filhos dos homens»: por isso Jesus esteve conosco na carne, na morte e na ressurreição, e está conosco até o fim dos tempos.
- Nicolau de Claraval, *Sermão na festa de Santo André*, Sermão na festa de Santo André (PL 184, 1049-1050), v. 31: O monge esperava que as delícias de Cristo fossem os coros dos Anjos; a Sabedoria diz que são os filhos dos homens.
- Pedro de Blois, *Sermões*, Sermão 26, no dia da Santíssima Trindade (PL 207, 639), v. 24,25: Pedro de Blois, na festa da Trindade, lê Pr 8,24-25 como o Filho falando do seu nascimento eterno e inefável.
- Santo Atanásio, *Discursos contra os arianos*, Contra os arianos II, 81 (PG 26, 317-320), v. 27,30: Atanásio: a Sabedoria que estava junto de Deus quando preparava o céu é a mesma por quem tudo foi feito; ela deixa nas obras a sua imagem, e o mundo concorda consigo mesmo.
- Clemente de Alexandria, *O Pedagogo*, O Pedagogo II, 9, 80 (PG 8), v. 34: Velar às portas da Sabedoria é viver desperto: sóbrio, dormindo pouco, saindo da noite da ignorância.
- São Gregório Nazianzeno, *Discurso 30, o quarto teológico*, Discurso 30, 2 (PG 36; ed. Gallay, SC 250), v. 22: «Criou-me» vem com uma causa (as obras, a salvação) e diz a humanidade de Cristo; «gera-me» vem sem causa e diz a divindade.
- São Gregório de Nissa, *Contra Êunomo*, Contra Êunomo I, 1, 298-299 (ed. Jaeger, GNO I), v. 22: Gregório de Nissa nota que os outros tradutores gregos leram «adquiriu» e «estabeleceu» onde a LXX diz «criou», e que o texto não prova que o Filho seja criatura.
- Santo Agostinho, *Comentários aos Salmos*, Comentário ao Salmo 126, 13 (PL 37; CCSL 40), v. 3: Falar «à porta», como a Sabedoria, é falar às claras: quem esconde o que diz talvez o esconda por ser mau.
- São Bernardo de Claraval, *Tratado sobre os costumes e o ofício dos bispos*, Costumes e ofício dos bispos I, 3 (PL 182, 810-811), v. 12: A Sabedoria que habita «no conselho» ensina que o pastor não governa sem conselho, mas só confia em quem é bom conselheiro.

## Como se procurou
`BASE.md` e `base/` (cortes curtos e truncados), depois os textos inteiros do cache `pesquisa/cache/proverbios/cc_*.txt` (Corpus Corporum, Migne), por frase (`fp.py`) e pelas notas de Migne «Prov. VIII, n»; gregos pelo texto digital da `base/` (palavras partidas rejuntadas à mão). Web: Corpus Corporum fora do ar (sem resposta); New Advent serviu para achar o parágrafo de Atanásio (II, 81); busca por Hipólito só deu traduções inglesas. Não se varreu Orígenes (*Princípios* I, 2, só em Rufino), Ireneu IV, 20, Justino *Diálogo* 61 e Basílio *Contra Êunomo* (técnicos; ficam como pista).

## Escolhas e cuidados
- Pr 8,22-31: Jerônimo (hebraico «possuiu»), Agostinho (2), Hilário, Ruperto, Balduíno, Nicolau, Pedro de Blois, Atanásio, Nissa, Nazianzeno. `lxx: true` em Agostinho *Trindade* I e Nazianzeno (giram em «criou-me»).
- Nazianzeno e Nissa: edições modernas (Gallay, Jaeger): `direitos: citação curta`, original reduzido. Agostinho *Salmo 126* idem (texto parece CCSL).
- Fulgêncio, Sermão 4 (Epifania): na PL 65; autenticidade discutida.
- Beda *Homilia* (v. 12-15 e 34 aplicados a Jesus entre os doutores); Beda e Rábano da exposição alegórica não entraram (OCR ruim, alegoria).
- Salônio (ludens = gaudens, v. 30): OCR de archive.org ilegível em pontos; **não entrou**.
- Hilário XII, 44-47 e Cassiano *Conf.* XI, 6 (8,13): não entraram (hipotético; só de passagem).
- Pr 8,35 (Maria) e 8,17 além de Bernardo: nada achado nas fontes à mão.

## Autores novos
Nicolau de Claraval (séc. XII, monge e secretário de São Bernardo; não oriental).

## Quem não comenta
Gregório Magno (nada na base); Papas e Catecismo (só pistas dos modernos).

## Pistas
Agostinho *Cid. de Deus* V, 19 (Pr 8,15, com «tyranni» da LXX); Jerônimo, *Ef.* II (Pr 8,22, «criatura»); Cassiano *Conf.* XI, 6 (Pr 8,13); Hilário XII, 36-47; Bernardo *Cant.* 85,5 (8,31, nota curta).

