# Relatório do grupo latinos: Gênesis 8

10 achados em `achados-latinos.json`, pesquisador do grupo **latinos** (até o séc. XII), lote Gn 5–9.

## O que entrou

- (trecho 1, v. 1; rel. 2) **Ruperto de Deutz**, A Santíssima Trindade e as suas obras (De Trinitate et operibus eius): Gênesis, IV, 22: Noé sofreu na arca com a miséria dos homens; Deus lembrou-se dele como se lembrou de Cristo no sepulcro, ressuscitando-o.
- (trecho 3, v. 15,16; rel. 3) **Santo Ambrósio**, Noé e a arca (De Noe et arca), 75: Noé podia sair da arca assim que a terra secou, mas esperou a ordem de Deus: o justo nada toma para si.
- (trecho 2, v. 7; rel. 3) **Santo Agostinho**, Comentário aos Salmos (Enarrationes in Psalmos), Sl 102, 16: Quem adia a conversão com o «amanhã, amanhã» tem a voz do corvo, que não voltou à arca; Deus quer o gemido da pomba, que volta.
- (trecho 2, v. 7,8; rel. 3) **Santo Agostinho**, Tratados sobre o Evangelho de João (In Ioannis evangelium tractatus), Tratado 6, 2: O corvo e a pomba que Noé enviou são os que buscam o que é seu e os que buscam o que é de Cristo, e a Igreja contém os dois.
- (trecho 2, v. 7; rel. 2) **Santo Hilário de Poitiers**, Tratados sobre os Salmos (Tractatus super Psalmos), Sl 146, 12: O corvo que não voltou à arca é o pecador que, sem outro repouso senão a Igreja, prefere ficar nas coisas vãs do mundo.
- (trecho 2, v. 7,8,9,10,11; rel. 3) **Santo Ambrósio**, Sobre os mistérios (De mysteriis), 10–11: A água, o lenho e a pomba do relato de Noé são o batismo, a cruz e o Espírito; o corvo, que não volta, é o pecado.
- (trecho 2, v. 11; rel. 3) **São Pedro Crisólogo**, Sermões (Sermones): Sobre o Batismo do Senhor, Sermão 160: A pomba de Noé anunciou o fim do dilúvio com um ramo de oliveira; a pomba do Jordão derrama sobre Cristo o óleo da alegria e anuncia o fim do naufrágio do mundo.
- (trecho 3, v. 20,21; rel. 3) **São Beda, o Venerável**, Sobre o princípio do Gênesis (In principium Genesis), Gn 8,20-21, livro II: Ao sair da arca Noé agradece com um altar; o odor que agrada a Deus não é o da fumaça, mas o das virtudes de um coração puro.
- (trecho 3, v. 21; rel. 3) **São Gregório Magno**, Comentário moral ao livro de Jó (Moralia in Iob), XXVIII, 19: O coração humano é inclinado ao mal desde a adolescência, como um mar furioso; só o Senhor o contém com as barreiras do temor.
- (trecho 3, v. 20; rel. 2) **Santo Ambrósio**, Noé e a arca (De Noe et arca), 78: Noé ergueu o altar sem que Deus o mandasse, porque a gratidão verdadeira não é exigida, mas oferecida.

## Como se procurou

Partiu-se de `BASE.md` e de `base/` do capítulo e do cache `cache/genesis/latinos` e `cache/genesis/agostinho/cc` (texto da PL no Corpus Corporum, domínio público). Buscas por frase e por palavra (script próprio em `~/.cache/taioe-cont-gn5-9/latinos/`: `busca.py`, `cnt.py`, `fw.py`) sobre ~170 textos já baixados. Trechos tirados do texto por marcadores de início e fim (o `original` é cópia exata do arquivo, sem as notas de Migne e os números de página). Baixados à parte, em `cache/genesis5-9/latinos/`: Cipriano (*De unitate*, *De mortalitate*, *Epistolae* 2) e Jerônimo (*Dialogus contra Luciferianos*).

## Quem não comenta ou não entrou

- Agostinho, *Quaest. in Hept.* I, q. 12–13 (se o corvo morreu ou viveu): questão de texto, sem proveito; *Locutiones* (διενοήθη).
- Ambrósio, *De Noe* 63–74 (XVII–XX: janela, corvo, pomba, seis dias): alegoria da alma, solta; só entraram 75 e 78.
- Beda, o resto de Gn 8 (corvo, pomba, números 150, 40, 7): leitura cristológica longa e numérica.
- Jerônimo, *QH* Gn 8: só variantes do hebraico.

## Autores novos

Nenhum: todos já estão em `ferramentas/autores.json`.

## Conferência

- Erros de grafia que a fonte traz e que ficaram no `original`: «dilnvium» (Ambrósio, *De mysteriis* 10, Gn 8) e «ebducere» (Cipriano, *De mortalitate* 23, Gn 5); as variantes «[Al. ...]» da edição foram cortadas com `[...]`.
- Os trechos `original` foram copiados do texto da PL do Corpus Corporum (marcadores de início e fim), sem as notas de Migne; as cópias cortadas levam `[...]`. Não foi feita conferência com imagem da PL.
- A primeira frase de cada `original` foi procurada em `conteudo/`: nenhuma já publicada.

## Para outros capítulos do Gênesis (`proximos.md`)

- Máximo de Turim, *Serm.* 11 (de baptismo Christi I; PL 57, 556A): a pomba do batismo de Jesus é a que foi à arca de Noé: «então o sinal da paz no bico; agora a própria paz, Cristo, derramada sobre ele». Ficou de fora só para não repetir Crisólogo (160).
- Ruperto IV, 23: a pomba enviada três vezes (remissão dos pecados, dons, ressurreição); Agostinho, *Ep.* 108, 7 (usada em Gn 7: o corvo que se separou antes do tempo) e o sermão de tempore do cache `agostinho/cc/cc_7335.txt` (pos. 308238: «Cras, cras; factus es corvus … redi in Ecclesiam»; número não conferido).
- Ambrósio, *De Noe* XXIII (Gn 8,22, «semen et messis, frigus et aestus»: texto e sentido moral); *Hex.* e *De Spir. S.* sobre a pomba.
- Paulino de Nola, *Ep.* (cache `cc_7718.txt`, pos. 333773): o «corvo bom» de Elias, que não esquece de voltar à arca (aproveitamento livre; não usado).
