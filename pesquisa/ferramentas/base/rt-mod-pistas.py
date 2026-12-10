"""Pistas modernas de Rute: Catecismo, Papas, Escrivá, santos modernos. Grupo `modernos`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/rt-mod-pistas.py

Só pistas (número, citação, link): o direito autoral é da LEV/Santa Sé e não se copia. Conferido em 2026-12-10:
- Catecismo (pt-PT, vatican.va/archive/cathechism_po, cache `cache/rute/modernos/catecismo/`, copiado do Juízes; varredura por «Rt N», «Rute», «Booz», «Noemi»): § 120 (cânon), § 489, § 1611.
- Papas: os textos abaixo foram abertos em português em vatican.va e citam Rute (17, 17, 8, 10 e 1 ocorrências); achados por busca na web (não é varredura completa).
- Escrivá: varredura dos 4.546 pontos de `pesquisa/cache/base/escriva/pontos.json` (Rut, Ruth, Noemí, Booz, moabita, Orfa) e do índice bíblico: nenhuma citação.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _rute_comum as C

G = 'modernos'
CIC = 'https://www.vatican.va/archive/cathechism_po/index_new/'
V = 'https://www.vatican.va/content/'

PISTAS = {
    1: [
        f'Catecismo da Igreja Católica § 120: o cânon do Antigo Testamento nomeia Rute (lista dos livros) — {CIC}p1s1c2_50-141_po.html',
        f'Catecismo § 489: Rute entre as mulheres (Ana, Débora, Rute, Judite, Ester) que preparam a «plenitude dos tempos» em Maria — {CIC}p1s2cap2_422-682_po.html',
        f'Catecismo § 1611: os livros de Rute e de Tobias, testemunho do matrimônio, da fidelidade e da ternura dos esposos — {CIC}p2s2cap3_1533-1666_po.html',
        f'São João Paulo II, Mensagem à Festa da Família (6/2/1999): medita Rt 1,16 e a vocação da família na história de Rute — {V}john-paul-ii/pt/messages/pont_messages/1999/documents/hf_jp-ii_mes_19990206_festa-famiglia.html',
        f'Papa Francisco, Audiência Geral de 27/4/2022 (Catequese sobre a Velhice, 7: «Noemi, a aliança entre as gerações que abre o futuro»; trata Rt 1–4, com o ponto de partida em Rt 1) — {V}francesco/pt/audiences/2022/documents/20220427-udienza-generale.html',
        f'Papa Francisco, aos Missionários da Misericórdia (25/4/2022): Rute, a moabita que entra no povo de Israel pela fidelidade e generosidade — {V}francesco/pt/speeches/2022/april/documents/20220425-missionari-divina-misericordia.html',
        f'Papa Francisco, Mensagem do IV Dia Mundial dos Avós e dos Idosos (2024): Noemi e Rute — https://press.vatican.va/content/francesco/pt/messages/nonni/documents/20240425-messaggio-nonni-anziani.html',
    ],
    4: [
        f'Papa Francisco, Audiência Geral de 18/12/2024 (ciclo jubilar, a genealogia de Jesus): Rute, a moabita fiel à sogra, bisavó de Davi (Rt 4,13-22; Mt 1,5) — {V}francesco/pt/audiences/2024/documents/20241218-udienza-generale.html',
        f'Papa Francisco, Audiência Geral de 27/4/2022 (Noemi): o final de Rt 4 (nascimento de Obed, Noemi como nutriz) — {V}francesco/pt/audiences/2022/documents/20220427-udienza-generale.html',
    ],
}


def main():
    for cap, ls in PISTAS.items():
        for l in ls:
            C.pista(cap, G, l)
    for cap in C.CAPS:
        C.ausente(cap, G, f'São Josemaria Escrivá: nenhuma citação de Rt {cap} (o índice bíblico do escriva.org não tem a seção «Rute»; nenhum ponto do corpus nomeia Rut, Noemí ou Booz).')
        C.ausente(cap, G, 'Bento XVI: nenhuma catequese sobre Rute localizada (busca em vatican.va, 2026-12-10); só pista, a não excluir.')
        C.ausente(cap, G, 'Francisco de Sales, Afonso de Ligório, Bossuet, Belarmino, Lourenço de Brindisi, Luís de Granada, Vianney: nenhum comentário a Rute localizado (busca na web, 2026-12-10; sem varredura dos corpora completos: a confirmar na pesquisa do capítulo).')
        if cap != 4:
            C.ausente(cap, G, 'Catecismo e Papas: sem pista específica deste capítulo além das de Rt 1 (que valem para o livro todo).')
    C.gravar_extras(G)
    C.finalizar()


if __name__ == '__main__':
    main()
