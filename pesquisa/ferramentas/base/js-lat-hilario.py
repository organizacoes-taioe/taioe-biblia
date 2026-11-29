"""Santo Hilário de Poitiers, Tractatus mysteriorum, II, 5-10 («De Iesu Naue»; CSEL 65, Feder 1916), por capítulo de Josué.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/js-lat-hilario.py

O Tractatus mysteriorum (descoberto em 1887) NÃO está na PL nem no Corpus Corporum (autor 927 só tem o Tractatus super psalmos, o
De Trinitate e opúsculos). Baixa UMA vez o OCR do archive.org (https://archive.org/details/CSEL65, domínio público; arquivo
CSEL65_djvu.txt, 945 KB) e corta o trecho «DE IESU NAUE» (livro II, §§ 5-10, pp. 32-35 da edição de Feder, CSEL 65, 1916), que
compara Jesus Nave a Cristo: o nome Jesus, a circuncisão com facas de pedra, as doze pedras, o Jordão dividido (§§ 5-7) e Raab,
os espias e a queda de Jericó (§§ 8-10); o § 11 já volta ao método (não cortado). Corte por assunto, APROXIMADO: o § 6 serve a Js 1, 3,
4 e 5; o § 7 a Js 3; os §§ 8-10 a Js 2 e 6.
OCR RUIM (djvu de edição crítica, com aparato latino em corpo miúdo no pé de cada página): letras trocadas (c/e, rr/n, «Hiesu» por
«Iesu», «Ilirsu», «Hanb» por Raab). O aparato (linhas de variantes) fica no texto. Para conferir: imagem das pp. 32-35 do
volume (Tractatus mysteriorum II, 5-10) em https://archive.org/details/CSEL65 (busca «Iesu Naue»).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _josue_comum as C

URL = 'https://archive.org/details/CSEL65'
GRUPO = 'hilario'
p = C.baixar('https://archive.org/download/CSEL65/CSEL65_djvu.txt', 'csel65_djvu.txt', minimo=100000)
L = C.ler(p).split('\n')


def achar(pat, desde=0):
    return next(i for i in range(desde, len(L)) if re.match(pat, L[i]))


a5 = achar(r'^DE IIIESU NAUE')
a6 = achar(r'^I\». Nhm ut hic', a5)
a7 = achar(r'^7\. Diuisio autom', a6)
a8 = achar(r'^8\. Sub hoc igitur', a7)
a11 = achar(r'^11\. Admonuimus', a8)
SEG = {
    '§§ 5–6': (a5, a7), '§ 6': (a6, a7), '§ 7': (a7, a8), '§§ 8–10': (a8, a11),
}
POR = {1: ['§§ 5–6'], 2: ['§§ 8–10'], 3: ['§ 6', '§ 7'], 4: ['§ 6'], 5: ['§ 6'], 6: ['§§ 8–10']}
for cap in C.CAPS:
    if cap not in POR:
        C.ausente(cap, GRUPO, f'Hilário, Tractatus mysteriorum II, 5–10 (De Iesu Naue): nada sobre Js {cap}.')
        continue
    corpo = '\n\n'.join(f'**[Hilário, Tractatus mysteriorum II, {s}; OCR do CSEL 65]**\n\n' + '\n'.join(L[SEG[s][0]:SEG[s][1]]).strip() for s in POR[cap])
    campos = {
        'Autor': 'Santo Hilário de Poitiers (c. 315–367)',
        'Obra': 'Tractatus mysteriorum, livro II, «De Iesu Naue»',
        'Passagem': f'Js {cap}; Tract. myst. II, ' + ', '.join(POR[cap]),
        'Edição': 'CSEL 65 (A. Feder, Viena, 1916), pp. 32–36 (OCR do archive.org)',
        'Fonte': URL,
        'Cobre': {1: 'o nome de Jesus dado por Moisés (Nm 13,17; Ex 17,9) e o paralelo Jesus Nave × Cristo', 2: 'Raab, os dois espias, o fio escarlate', 3: 'o Jordão dividido, a arca no meio', 4: 'as doze pedras tiradas do rio', 5: 'a segunda circuncisão com facas de pedra', 6: 'a queda de Jericó (seis dias, o sétimo) e Raab salva'}[cap],
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Corte por assunto, APROXIMADO (o § 6 compara de uma vez a circuncisão, o Jordão e as doze pedras: entra em Js 3, 4 e 5). '
            'OCR RUIM (letras trocadas: «Hanb» = Raab, «Hiesu» = Iesu; o aparato crítico de Feder em corpo miúdo vem misturado no fim de cada página). '
            'Obra fora da PL: não está no Corpus Corporum. Conferir no volume impresso (pp. 32–36) antes de citar.')
    C.gravar(cap, 'hilario-tractatus-mysteriorum-iesu-naue', 'Santo Hilário, Tractatus mysteriorum II, «De Iesu Naue»', campos, corpo, nota)
print('arquivos:', [c for c in C.CAPS if c in POR])
C.gravar_extras(GRUPO)
C.finalizar()
