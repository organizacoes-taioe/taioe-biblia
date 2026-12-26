"""Ausentes e pistas do grupo lat de Provérbios (sem baixar nada novo).

    python3 -I -X utf8 pesquisa/ferramentas/base/pv-lat-ausentes.py

Alcuíno: o catálogo (pesquisa/fontes/latinos.md) o dá só com salmos penitenciais, 118 e graduais (PL 100) e o De usu Psalmorum; nada sobre Provérbios nos volumes 100–101
(Corpus Corporum fora do ar nesta rodada: não reconferido no texto). Rábano: ver pv-lat-rabano.py (ao contrário do que o catálogo dava, ele comentou Provérbios).
Pistas: obras latinas que dependem de Beda ou o citam.
"""
import os, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _proverbios_comum as C
_sp = importlib.util.spec_from_file_location('H', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pv-lat-comum.py'))
H = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(H)
GRUPO = 'lat-ausentes'
C.ausente(1, GRUPO, 'Alcuíno (PL 100–101): nenhum comentário a Provérbios (só salmos penitenciais, Sl 118, graduais, De usu Psalmorum); por catálogo, não reconferido no Corpus Corporum (fora do ar).')
C.ausente(1, GRUPO, 'Salônio de Genebra: não trata os capítulos 2, 4, 7, 13, 15, 28, 29 e 30 (ver o arquivo salonio-expositio-mystica-in-parabolas nos demais).')
C.pista(1, GRUPO, 'Rábano Mauro, Expositio in Proverbia (PL 111, 679–792): compila Beda quase à letra no cap. 1; usar os dois juntos (arquivos beda-… e rabano-…).')
C.pista(31, GRUPO, 'Beda, De muliere forti (PL 91, 1039–1052) e os Fragmenta (PL 91, 1051 ss.) para Pr 31,10-31; ver também Rábano (cap. 31) e a Glossa.')
C.pista(8, GRUPO, 'Pr 8,22-31: Beda, Rábano, Lápide e Hugo costumam ler a Sabedoria criada em chave cristológica (a conferir no texto); a polêmica ariana está no grupo gregos (Atanásio, Basílio, Nissa).')
C.gravar_extras(GRUPO)
H.registrar(C, 'pv-lat-ausentes.py', 'Ausentes (Alcuíno; Salônio parcial) e pistas (Beda/Rábano; Pr 31; Pr 8,22-31)', [], 'sem texto novo')
