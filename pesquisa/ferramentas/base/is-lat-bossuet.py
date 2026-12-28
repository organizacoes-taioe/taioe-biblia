"""Bossuet, Explication de la prophétie d'Isaïe sur l'enfantement de la sainte Vierge (1704; Œuvres complètes, t. 1, 1885; OCR do archive.org), com as três cartas.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/is-lat-bossuet.py"""
import importlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('is-lat-comum')
C = T.C
NOME = 'bossuet_oeuvrescompl01boss.txt'
C.baixar('https://archive.org/download/oeuvrescompl01boss/oeuvrescompl01boss_djvu.txt', NOME, minimo=1000000)
L = T.linhas(NOME)
a = next(i for i in range(131600, 131720) if 'ENFANTEMENT' in L[i]) - 1
b = next(i for i in range(a + 100, len(L)) if 'EXPLICATION LITTÉRALE DU PSAUME' in ' '.join(L[i].split()))
C.gravar(7, 'bossuet-explication-isaie-7', 'Bossuet, Explication de la prophétie d\'Isaïe', {
    'Autor': 'Jacques-Bénigne Bossuet (1627–1704)', 'Obra': 'Explication de la prophétie d\'Isaïe sur l\'enfantement de la sainte Vierge (e cartas)',
    'Passagem': 'Is 7,14 (nossa numeração)', 'Edição': 'Œuvres complètes, t. 1, 1885', 'Fonte': 'https://archive.org/details/oeuvrescompl01boss',
    'Cobre': 'Is 7,14 (opúsculo inteiro)', 'Oriental': 'não', 'Língua': 'fr'},
    f'[linhas {a + 1}–{b} de {NOME}]\n' + '\n'.join(L[a:b]), nota=C.NUMERACAO + '\nOCR sem correção.')
C.finalizar()
T.registrar("Explication de la prophétie d'Isaïe", 'Bossuet', [7], ['007/base/bossuet-explication-isaie-7.md'], [])
