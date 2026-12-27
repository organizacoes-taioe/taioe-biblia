"""Eclesiastes, grupo gregos: ausentes e pistas sem texto cortado.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ec-gregos-extras.py"""
import os, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _eclesiastes_comum as C
_s = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ec-gregos-comum.py'))
G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)
P = lambda c, l: C.pista(c, 'gregos-extras', l)
P(1, 'Orígenes: comentou o Eclesiastes (homilias/escólios perdidos como obra); o que resta está nas catenas (ver `procopio-catena-eccl`, extratos «{Ὠριγένους}», 1,1–4,6); não há texto à parte no khazarzar.')
P(1, 'Hipólito, fragmentos sobre o Eclesiastes: nada localizado no khazarzar (não conferido nas edições GCS).')
for c in range(5, 13):
    P(c, 'Catena de Procópio de Gaza: o texto digital para em 4,6; a edição completa (Leanza, CCSG 4) é moderna e não foi obtida. PG 87 não conferida para os caps. 5–12.')
for c in range(1, 13):
    P(c, 'Catena dos Três Padres e outras catenas (CCSG 24; Lucà sobre Nilo de Ancira): edições modernas, não baixadas. Para Crisóstomo, Basílio, Atanásio e outros: ver os arquivos `*-passagens.md`.')
C.gravar_extras('gregos-extras'); C.finalizar()
G.registrar('ec-gregos-extras', 'Ausentes e pistas sem texto (Orígenes, Hipólito, catenas)', list(range(1, 13)), 0)
