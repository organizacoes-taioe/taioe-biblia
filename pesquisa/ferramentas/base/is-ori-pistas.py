"""Pistas e ausências dos gregos e orientais (autores não cortados). Uso: python3 -I -X utf8 pesquisa/ferramentas/base/is-ori-pistas.py"""
import importlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _isaias_comum as C
G = importlib.import_module('is-gregos-comum')
P = lambda c, t: C.pista(c, 'ori', t)
P(1, 'São Hesíquio de Jerusalém, interpretação (escólios) de Isaías inteiro: ed. M. Faulhaber, Friburgo 1900, https://archive.org/details/interpretatio . Baixado o _djvu.txt: o grego saiu ilegível no OCR (não há tesseract grc nesta máquina); a cortar pela imagem. Não está no khazarzar (PG 93 lá só tem homilias).')
P(1, 'Teodoro de Heracleia e Basílio de Selêucia sobre Isaías: não procurados (o primeiro sobrevive em catenas; ver o epítome de Procópio, já no base).')
P(1, 'Orientais: Afraates (Demonstrações; Patrologia Syriaca I–II; Digital Syriac Corpus 1–23) cita Isaías muitas vezes, sem referência de capítulo no TEI: não separado por capítulo. São Tiago de Sarug e São Gregório de Narek: não varridos.')
for c in range(1, 67):
    P(c, 'Só pista (fora da comunhão com Roma; não vai ao site): Isho`dad de Merv, comentário a Isaías (ed. Van den Eynde, CSCO 303–304); Dionísio bar Salibi e Teodoro bar Koni (Livro dos escólios). Dados de memória: conferir. Não cortados.')
P(6, 'Narsai (fora da comunhão com Roma: só pista), homilia «Sobre a visão de Isaías», Digital Syriac Corpus, https://syriaccorpus.org/85 .')
for c in range(9, 67):
    P(c, 'São João Crisóstomo sobre Is 8,11–64: só em versão armênia (tradução latina dos Mequitaristas, Veneza 1887; dados de memória: conferir); procurada no archive.org pelo título, não achada. O grego conservado acaba em 8,10.')
P(1, 'Santo Hipólito e São Metódio: sem obra sobre Isaías identificada no cache; só entram as citações que a varredura grega achou.')
C.gravar_extras('ori')
G.registrar('is-ori-pistas.py', 'Pistas dos gregos e orientais', C.CAPS, 66, 'só pistas')
