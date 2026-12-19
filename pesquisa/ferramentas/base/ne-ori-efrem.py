"""Santo Efrém, o Sírio (atribuído): NÃO há comentário a Neemias no tomo I do Assemani (Opera Syriaca et Latina, Roma 1737; OCR do archive.org, cache/2samuel/efrem_djvu.txt): o tomo traz explicações a Gênesis…Deuteronômio,
Juízes, 2 Samuel, 2 Reis e outros livros; confere-se no OCR que não há título «In Nehemiam» em comentário.

    python3 -I -X utf8 ne-ori-efrem.py

Grava só ausentes e pistas. Os achados de Efrém por citação da Peshitta (Hinos, Discursos etc.) estão em ne-ne-ori-siriaco.py.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _neemias_gregos as G, _neemias_comum as C

t = C.ler(os.path.join(C.RAIZ, 'cache', '2samuel', 'efrem_djvu.txt'))
n_nome = len(re.findall(r'(?i)nehem|neemi', t))
n_zor = len(re.findall(r'(?i)sanaball|sanballat', t))
tit = len(re.findall(r'(?im)^IN .*(NEHEMIAM|NEHEMIAE|NEEMIAM)', t))
print(f'menções a Neemias: {n_nome}; Sanabalat: {n_zor}; títulos «IN … NEHEMIAM»: {tit}')
GR = 'ori-efrem'
for cap in C.CAPS:
    C.ausente(cap, GR, f'Efrém, o Sírio (Assemani, Opera Syriaca et Latina I): sem comentário a Neemias (nenhum título «In … Nehemiam»; {n_nome} menções a Neemias e {n_zor} a Sanabalat no OCR do tomo, nenhuma em comentário ao livro); ver os achados por citação em ne-ori-siriaco.')
C.pista(2, GR, 'Efrém, Hinos de Nísibis e Comentário ao Diatessaron: o muro e a reconstrução de Jerusalém, Neemias o copeiro; o comentário de Efrém a Esdras-Neemias, se existiu, não se conservou (indicação de memória, a conferir). Ver ne-ori-siriaco.')
C.gravar_extras(GR)
C.finalizar()
G.registrar('ne-ori-efrem', 'Efrém, o Sírio (Assemani I): sem comentário a Neemias', [], [], f'nenhum arquivo: a obra não cobre Neemias ({n_nome} menções soltas); só ausentes e pistas')
