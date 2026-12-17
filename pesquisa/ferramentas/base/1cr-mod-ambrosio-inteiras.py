"""Santo Ambrósio, trecho contínuo sobre I Crônicas: o recenseamento de Davi e a escolha da peste, em Enarrationes in XII psalmos Davidicos (Sl 37, PL 14). Grupo `mod-ambrosio-inteiras`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1cr-mod-ambrosio-inteiras.py

Diferente de I Reis, Ambrósio não tem tratado inteiro sobre I Crônicas nem cita «Paralipomenon» pelo nome (varridas as 38 obras do script 1cr-mod-ambrosio: só 8 citações «I Par.»). O único desenvolvimento contínuo é a exposição de Sl 37
(«Domine, ne in furore tuo arguas me»), que segue 1 Cr 21,8-17 (o pecado do recenseamento, as três escolhas, «ego sum qui peccavi»): aqui o trecho CONTÍGUO, da primeira à última citação «(I Par. XXI)» (notas 503–510; a nota 607, bem abaixo, fica nos pedaços de 1cr-mod-ambrosio), em vez dos pedaços soltos.
Cortes pelas notas de Migne; arquivo: ambrosio-enarr-ps37-recenseamento.md (cap. 21).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1cronicas_comum as C
import _1cronicas_mod_passagens as P

G = 'mod-ambrosio-inteiras'
IDNO = 6956

if __name__ == '__main__':
    L = P.garantir(IDNO)
    ancoras = [i for i, l in enumerate(L) if '(I Par. XXI' in l or '(I Paral. XXI' in l]
    assert ancoras, 'nenhuma citação I Par. XXI'
    ancoras = [i for i in ancoras if i - ancoras[0] < 120]  # o bloco contíguo (notas 503–510); a nota 607, mais abaixo, é outro passo
    a, _ = P.chunk(L, ancoras[0])
    _, b = P.chunk(L, ancoras[-1])
    # as notas de Migne seguem o parágrafo; as citações são das notas 503–510 (a chamada [N] está acima): recua até a primeira chamada
    for j in range(ancoras[0], max(0, ancoras[0] - 120), -1):
        if '[503]' in L[j]:
            a, _ = P.chunk(L, j)
            break
    cap = 21
    corpo = C.cortar(L, a, b + 1)
    col = C.ultima_col(L, a)
    C.gravar(cap, 'ambrosio-enarr-ps37-recenseamento', 'Santo Ambrósio, Enarrationes in XII psalmos Davidicos (Sl 37): o recenseamento de Davi (1 Cr 21)',
             {'Autor': 'Santo Ambrósio de Milão (c. 340–397)', 'Obra': 'Enarrationes in XII psalmos Davidicos, Enarratio in Psalmum XXXVII',
              'Passagem': f'1 Cr 21,8-17 (e Sl 37), PL 14, col. {col} em diante', 'Edição': 'PL 14 (Migne; texto do Corpus Corporum)',
              'Fonte': 'https://mlat.uzh.ch/ (Corpus Corporum, PL), idno 6956', 'Cobre': '1 Cr 21: o desenvolvimento contínuo sobre o pecado de Davi (recenseamento), as três escolhas e a penitência, com as notas de Migne («I Par. XXI»)',
              'Oriental': 'não', 'Língua': 'la'}, corpo,
             nota='Corte contínuo por notas de Migne; o trecho segue também 2 Sm 24 (paralelo): as notas citam «I Par. XXI» e, ao lado, II Reg. XXIV. O Sl 37 é o ponto de partida do comentário, não o capítulo de Crônicas.')
    C.pista(21, G, 'Ambrósio, Enarrationes in XII psalmos Davidicos, Sl 37 (PL 14, 1015–1016): o trecho contínuo está em `ambrosio-enarr-ps37-recenseamento.md`; a base de 2 Sm 24 (paralelo) está em `pesquisa/2samuel/024/base/`.')
    for cap in C.CAPS:
        if cap != 21:
            C.ausente(cap, G, 'Ambrósio: nenhum tratado seu ou trecho contínuo sobre este capítulo de I Crônicas (não cita «Paralipomenon» pelo nome; ver 1cr-mod-ambrosio).')
    C.gravar_extras(G)
    C.finalizar()
    print(len(corpo), 'caracteres')
