"""Sinopses gregas (pseudo-Atanásio, PG 28; pseudo-Crisóstomo, PG 56): a seção de Isaías, curta e sobre o livro inteiro,
vai só no cap. 1. Uso: python3 -I -X utf8 pesquisa/ferramentas/base/is-gregos-sinopses.py"""
import importlib, os, re, sys, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _isaias_comum as C
G = importlib.import_module('is-gregos-comum')


def texto(rel):
    return unicodedata.normalize('NFC', ' '.join(' '.join(G.do_cache(rel)).split()))


t = texto('cantico/ath-synopsis.pdf.txt')
a = re.search(r'Βιβλ\S+ ιθ\S* Ἡσ', t).start()
f = 'ἡμέ ρας τῆς κρίσεως.'
C.gravar(1, 'ps-atanasio-sinopse', 'Pseudo-Atanásio, Synopsis scripturae sacrae (Isaías)',
         G.campos('Pseudo-Atanásio (séc. V–VI?)', 'Synopsis scripturae sacrae', 'Is 1–66 (resumo do livro)', 'PG 28, 283–438',
                  G.fonte('Athanasius the Great of Alexandria_ PG 25-28', 'Synopsis scripturae sacrae.pdf'), 'o livro inteiro, em poucas linhas'),
         t[a:t.index(f, a) + len(f)], 'Resumo geral do livro.')
t = texto('sabedoria/crys-synopsis.pdf.txt')
a = t.index('Σύνοψις τῶν τῷ προφήτῃ Ἡσαΐᾳ'); b = t.index('Σύνοψις τῶν τῷ προφήτῃ Ἱερεμίᾳ', a)
C.gravar(1, 'ps-crisostomo-sinopse', 'Pseudo-Crisóstomo, Synopsis scripturae sacrae (Isaías)',
         G.campos('Pseudo-Crisóstomo (séc. VI?)', 'Synopsis scripturae sacrae', 'Is 1–66 (resumo por assuntos)', 'PG 56, ~374–378',
                  G.fonte('John Chrysostom_PG 47-64', 'Synopsis scripturae sacrae.pdf'), 'o livro inteiro, assunto por assunto'),
         t[a:b], 'Recapitulação em tópicos do livro inteiro, na ordem; não cortada por capítulo.')
C.pista(1, 'gregos-sinopses', 'As sinopses pseudo-Atanásio e pseudo-Crisóstomo (seção de Isaías, o livro inteiro) estão no base do cap. 1; a de Crisóstomo segue a ordem dos capítulos.')
C.gravar_extras('gregos-sinopses')
C.finalizar()
G.registrar('is-gregos-sinopses.py', 'Sinopses ps-Atanásio e ps-Crisóstomo', [1], 2, 'livro inteiro no cap. 1')
print(b - a)
