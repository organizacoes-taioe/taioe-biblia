"""A pitonisa de Endor (1 Sm 28) em Eustátio de Antioquia (De engastrimytho contra Origenem) e Gregório de Nissa (De pythonissa ad Theodosium).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1sm-gregos-engastrimytho.py

PDFs da «Ψηφιακή Πατρολογία» (khazarzar; domínio fora do ar em 12/2026, baixados da cópia do Wayback Machine de 2024), UMA vez cada (cache
eustatio-engastr.pdf, nissa-pythonissa.pdf; ficam). Cada obra trata só de 1 Sm 28: vai inteira ao capítulo 28.
O texto do PDF de Eustátio segue a ed. moderna de J. H. Declerck (CCSG 51, 2002), com numeração 1.1…; o de Nissa, a edição moderna (GNO) ou a PG 45 (a conferir).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1samuel_comum as C
import urllib.parse as up

WB = 'http://web.archive.org/web/2024id_/http://khazarzar.skeptik.net/pgm/PG_Migne/'
OBRAS = [
    ('Eustathius Antiochiensis_PG 18', 'De engastrimytho contra Origenem.pdf', 'eustatio-engastr.pdf', 'eustatio-de-engastrimytho',
     'Eustátio de Antioquia (†c. 337), De engastrimytho contra Origenem', 'Eustátio de Antioquia (†c. 337)', 'De engastrimytho contra Origenem (Κατὰ Ὠριγένους διαγνωστικὸς εἰς τὸ τῆς ἐγγαστριμύθου θεώρημα)',
     'PG 18 (colunas a conferir); texto do PDF: ed. moderna (Declerck, CCSG 51, 2002)',
     'a obra inteira, contra a leitura de Orígenes (Samuel de fato apareceu à pitonisa); trata só de 1 Sm 28'),
    ('Gregory of Nyssa_PG 44-46', 'De pythonissa ad Theodosium episcopum.pdf', 'nissa-pythonissa.pdf', 'gregorio-de-nissa-de-pythonissa',
     'Gregório de Nissa (c. 335–c. 395), De pythonissa ad Theodosium', 'Gregório de Nissa (c. 335–c. 395)', 'De pythonissa ad Theodosium episcopum (Ἐπιστολὴ διὰ τὴν ἐγγαστρίμυθον)',
     'PG 45 (colunas a conferir); texto do PDF: edição moderna (a conferir)',
     'a carta inteira (sobre 1 Sm 28; Gregório toma a aparição como ilusão do demônio)'),
]
for pasta, arq, nome, arquivo, titulo, autor, obra, edicao, cobre in OBRAS:
    U = C.khazarzar_url(pasta, arq)
    C.baixar(WB + up.quote(pasta) + '/' + up.quote(arq), nome, minimo=500)
    L = C.pdf_linhas(nome)
    corpo = '\n'.join(L[1:])
    C.gravar(28, arquivo, titulo, {'Autor': autor, 'Obra': obra, 'Passagem': '1 Sm 28 (a pitonisa de Endor e a aparição de Samuel)', 'Edição': edicao,
             'Fonte': U + ' (domínio fora do ar em 12/2026; cópia do Wayback Machine: ' + WB + up.quote(pasta) + '/' + up.quote(arq) + ')',
             'Cobre': cobre, 'Oriental': 'sim', 'Língua': 'grc'}, corpo,
             'Texto digitado da «Ψηφιακή Πατρολογία» (Univ. do Egeu); hifens e espaços no meio de palavras são da digitação. Se for ed. moderna com direitos, citar curto na publicação.')
    print(arquivo, len(corpo) // 1024, 'KB')
C.gravar_extras('engastrimytho')
C.finalizar()
