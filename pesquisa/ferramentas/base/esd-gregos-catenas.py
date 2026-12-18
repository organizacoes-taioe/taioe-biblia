"""Catenas gregas a Esdras: NÃO há catena grega a Esdras-Neemias publicada na PG nem nos corpora que servem de fonte (Wayback do khazarzar, Digital Library/archive.org): a série de Procópio (PG 87) pára nos Paralipômenos e
eventuais catenas a Esdras estariam só em manuscrito (Karo-Lietzmann, catálogo de catenas; de memória, a conferir). Só ausentes e pistas.

    python3 -I -X utf8 esd-gregos-catenas.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _esdras_gregos as G, _esdras_comum as C

GR = 'gregos-catenas'
for cap in C.CAPS:
    C.ausente(cap, GR, 'Catenas gregas a Esdras: nenhuma edição acessível (Procópio, PG 87, não vai além dos Paralipômenos; qualquer catena manuscrita a Esdras-Neemias não está editada na PG).')
C.pista(1, GR, 'Para o grego de Esdras, o aparato crítico da LXX (Rahlfs; edição de Göttingen) e os fragmentos hexaplares (Field) são o que existe além do texto: indicação de memória, a conferir.')
C.pista(7, GR, 'Comentários a Esdras-Neemias em grego não foram achados; os comentários antigos que existem são latinos (Beda, Rabano Mauro): ver o grupo latino.')
C.gravar_extras(GR)
C.finalizar()
G.registrar('esd-gregos-catenas', 'Catenas gregas a Esdras: nenhuma edição acessível', [], [], 'nenhum arquivo; só ausentes e pistas (conferência de memória sobre as catenas manuscritas)')
