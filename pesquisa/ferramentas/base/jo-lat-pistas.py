"""Quem não comenta Jó e pistas não seguidas do grupo lat-b (comentários corridos latinos), gravados no cap. 1 (valem para o livro todo).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/jo-lat-pistas.py
"""
import os, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jo_comum as C
_sp = importlib.util.spec_from_file_location('H', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'jo-lat-comum.py'))
H = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(H)
G = 'lat-b-pistas'
C.ausente(1, G, 'Cornélio a Lápide: não comentou Jó (nem os Salmos); os Commentaria in Scripturam Sacram cobrem todos os livros menos Jó e Salmos (confirmado: o t. II de Lyon, Josué a Macabeus, não traz Jó; afirmação geral de manuais, conferir na edição de Antuérpia 1681).')
C.ausente(1, G, 'Hugo de São Vítor: nas Adnotationes elucidatoriae (PL 175) só o Pentateuco; nada sobre Jó (conferido no PL 175 do archive.org patrologiaecursu175mign).')
C.ausente(1, G, 'Hugo de São Caro (Hugues de Saint-Cher), Postilla in Iob: está no t. III (ou II) da ed. Lyon 1645/1669 de «Opera omnia in universum Vetus et Novum Testamentum»; no archive.org só os tomos 4 e 6 (bub_gb_78lz_oucS0QC, bub_gb_vgwP3VIoQRQC / bub_gb_e_Tiofu1pDcC); o tomo de Jó não foi achado. Sem texto.')
C.ausente(1, G, 'Alberto Magno, Super Iob (ed. Weiss, Freiburg 1904; ed. de Colônia, t. XVIII, 1999): não achado online em domínio público (Borgnet, t. XVIII, só traz De muliere forti, Threni, Baruch e Daniel; o Job não está em Borgnet). Sem texto.')
C.ausente(1, G, 'Corpus Corporum (mlat.uzh.ch) estava fora do ar em 2026-12-23: as obras da PL (Bruno de Segni, Pedro de Blois, Filipe Presbítero) vieram do archive.org e do Documenta Catholica Omnia por OCR; Glossa PL 113 não baixada (usada a Glossa de Veneza 1603, com Lira).')
C.pista(1, G, 'Juliano de Eclano, Expositio libri Iob (CCSL 88, ed. Lo Cicero, Brepols 1977; só tradução do século XX, com direitos): herege pelagiano, SÓ PISTA; não vai ao site.')
C.pista(1, G, 'Anônimo ariano, Commentarius in Iob (grego; PG 17, 371–522 e ed. Hagedorn, PTS 14, 1973; há a edição latina de Juliano): SÓ PISTA; não vai ao site.')
C.pista(1, G, 'Nicolau de Lira, Postilla litteralis super Iob: está inteira dentro da Glossa de Veneza 1603 (jo-lat-glosa.py); a edição autônoma (Roma 1471, Mântua 1477) não foi baixada.')
C.pista(1, G, 'Odo de Cluny (Epitome), Latcheno (Egloga) e Patério: resumos das Moralia (grupo lat-a); Garnerio de São Vítor, Gregorianum (PL 193) só reúne Gregório.')
C.pista(1, G, 'Stephen Langton, Quaestiones super Iob, e Pedro Cantor, Verbum abbreviatum: não verificados; Pedro de Blois (Compendium) só resume.')
C.pista(1, G, 'Dionísio Cartuxo e Pineda citam abundantemente Gregório, Jerônimo, Agostinho, Tomás, Alberto, Lira e Caetano: servem de índice de fontes dos caps. 4–37.')
C.gravar_extras(G)
H.registrar(C, 'jo-lat-pistas.py', 'ausentes e pistas do lat-b (Lápide, Hugo de São Vítor, Hugo de São Caro, Alberto Magno; Juliano de Eclano e o anônimo ariano só pista)', [], 'sem textos; só _ausentes/_pistas no cap. 1')
