"""Catenas gregas a Ester: NÃO há catena grega a Ester editada na PG nem nos corpora usados (Wayback do khazarzar, archive.org): as catenas gregas publicadas cobrem Octateuco, Reis, Jó, Salmos, Provérbios, Eclesiastes, Cântico, Profetas e Evangelhos;
Tobias, Ester e os demais livros deuterocanônicos não têm catena editada (Karo-Lietzmann, catálogo de catenas; de memória, a conferir). Só ausentes e pistas.

    python3 -I -X utf8 est-gregos-catenas.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _ester_gregos as G, _ester_comum as C

GR = 'gregos-catenas'
for cap in C.CAPS:
    C.ausente(cap, GR, 'Catenas gregas a Ester: nenhuma edição acessível (as catenas da PG e as de Karo-Lietzmann cobrem outros livros; a Procópio de Gaza, PG 87, vai do Octateuco aos Paralipômenos, Isaías e Cântico; a catena a Ester é de Polícronio? (indicação de memória: sem edição acessível); Ester não tem comentário grego antigo conservado, e os escólios existentes nos manuscritos (Hesíquio, Pseudo-Polícronio) não estão em edição acessível).')
C.pista(1, GR, 'Para o grego de Ester: o texto grego (Vaticano, Alexandrino, Sinaítico; recensões de Orígenes e Luciano) em Rahlfs 1935 (o que o `lxx()` do módulo comum usa), a edição de Hanhart (Göttingen, 1983) e o fragmento da Vetus Latina (Vetus Latina e Vulgata: grupo latino): indicação de memória, a conferir.')
C.pista(1, GR, 'Os escólios e fragmentos gregos a Ester, quando existem, estão nas catenas manuscritas a Jó e nas Quaestiones de Anastásio e Pseudo-Atanásio (Synopsis): ver est-gregos-atanasio (Synopsis scripturae sacrae, que resume cada livro).')
C.gravar_extras(GR)
C.finalizar()
G.registrar('est-gregos-catenas', 'Catenas gregas a Ester: nenhuma edição acessível', [], [], 'nenhum arquivo; só ausentes e pistas')
