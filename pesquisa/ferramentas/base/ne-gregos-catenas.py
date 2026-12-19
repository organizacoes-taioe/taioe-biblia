"""Catenas gregas a Neemias: NÃO há catena grega a Esdras-Neemias publicada na PG nem nos corpora que servem de fonte (Wayback do khazarzar, Digital Library/archive.org): a série de Procópio (PG 87) pára nos Paralipômenos e
eventuais catenas a Neemias estariam só em manuscrito (Karo-Lietzmann, catálogo de catenas; de memória, a conferir). Só ausentes e pistas.

    python3 -I -X utf8 ne-gregos-catenas.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _neemias_gregos as G, _neemias_comum as C

GR = 'gregos-catenas'
for cap in C.CAPS:
    C.ausente(cap, GR, 'Catenas gregas a Neemias: nenhuma edição acessível (Procópio, PG 87, não vai além dos Paralipômenos; qualquer catena manuscrita a Esdras-Neemias não está editada na PG).')
C.pista(1, GR, 'Para o grego de Neemias (2 Esdras 11–23 em Rahlfs), o aparato crítico da LXX (Rahlfs; edição de Göttingen) e os fragmentos hexaplares (Field) são o que existe além do texto: indicação de memória, a conferir.')
C.pista(2, GR, 'Comentários a Neemias em grego não foram achados; os comentários antigos que existem são latinos (Beda, Rabano Mauro): ver o grupo latino.')
C.gravar_extras(GR)
C.finalizar()
G.registrar('ne-gregos-catenas', 'Catenas gregas a Neemias: nenhuma edição acessível', [], [], 'nenhum arquivo; só ausentes e pistas (conferência de memória sobre as catenas manuscritas)')
