"""Santo Efrém, o Sírio (atribuído): NÃO há comentário a Esdras no tomo I do Assemani (Opera Syriaca et Latina, Roma 1737; OCR do archive.org, cache/2samuel/efrem_djvu.txt): o tomo traz explicações a Gênesis…Deuteronômio,
Juízes, 2 Samuel, 2 Reis e outros livros; confere-se no OCR que não há título «In Esdram» nem «Zorobabel» em comentário.

    python3 -I -X utf8 esd-ori-efrem.py

Grava só ausentes e pistas. Os achados de Efrém por citação da Peshitta (Hinos, Discursos etc.) estão em esd-ori-siriaco.py.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _esdras_gregos as G, _esdras_comum as C

t = C.ler(os.path.join(C.RAIZ, 'cache', '2samuel', 'efrem_djvu.txt'))
n_nome = len(re.findall(r'(?i)esdr|ezra', t))
n_zor = len(re.findall(r'(?i)zorobab', t))
tit = len(re.findall(r'(?im)^IN .*(ESDRAM|ESDRAE)', t))
print(f'menções a Esdras: {n_nome}; Zorobabel: {n_zor}; títulos «IN … ESDRAM»: {tit}')
GR = 'ori-efrem'
for cap in C.CAPS:
    C.ausente(cap, GR, f'Efrém, o Sírio (Assemani, Opera Syriaca et Latina I): sem comentário a Esdras (nenhum título «In … Esdram»; {n_nome} menções a Esdras e {n_zor} a Zorobabel no OCR do tomo, nenhuma em comentário ao livro); ver os achados por citação em ori-siriaco.')
C.pista(1, GR, 'Efrém, Hinos de Nísibis, Hinos sobre a Natividade e Comentário ao Diatessaron: Ciro e o cativeiro de Babilônia; o comentário de Efrém a Esdras, se existiu, não se conservou em siríaco nem em armênio (indicação de memória, a conferir). Ver ori-siriaco.')
C.pista(5, GR, 'Efrém, Comentário ao Diatessaron (genealogia de Cristo, Mt 1,12-13: Zorobabel, Salatiel): só pista (indicação de memória, a conferir). Ver ori-siriaco.')
C.gravar_extras(GR)
C.finalizar()
G.registrar('esd-ori-efrem', 'Efrém, o Sírio (Assemani I): sem comentário a Esdras', [], [], f'nenhum arquivo: a obra não cobre Esdras ({n_nome} menções soltas); só ausentes e pistas')
