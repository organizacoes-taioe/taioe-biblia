"""São João Crisóstomo (e atribuídos) sobre Elias e a viúva de Sarepta (1 Rs 17–19): as três homilias da PG 50, 51 e 56, por capítulo (NV).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 1rs-gregos-crisostomo.py

PDFs da pasta John Chrysostom_PG 47-64 da «Ψηφιακή Πατρολογία» (khazarzar fora do ar em 12/2026; cópia do Wayback Machine de 2024; cache cris-elias*.pdf e cris-petrus-elias.pdf, apagados no fim: o .pdf.txt fica).
Achadas pelo índice da pasta (398 PDFs) e por varredura de palavras (Elias, Acab, Nabot, Sarepta, Miqueias, Baal, Jezabel, Jeroboão, Salomão) em 30 obras de Crisóstomo sobre esmola, paciência, Lázaro, viúvas, profetas etc.:
- In Eliam prophetam (Εἰς τὸν προφήτην Ἠλίαν, PG 56, 583–586, espúria): a seca, os corvos, Sarepta; → 1 Rs 17;
- In Heliam et viduam (PG 51, 337–348): a viúva de Sarepta e a esmola; → 1 Rs 17 (a conferir a autenticidade);
- In sanctos Petrum et Heliam (PG 50, 725–736, atribuída): Elias, a seca, o Carmelo e Horeb, ao lado de Pedro; → 1 Rs 17, 18 e 19 (aproximado: a homilia é uma só).
As menções passageiras em outras obras (De patientia, De Lazaro, In illud Vidua eligatur, De prophetiarum obscuritate, De pseudoprophetis, In natale Joannis…) estão em 1rs-gregos-padres.py (janelas por palavra-chave).
Sem homilia de Crisóstomo sobre Salomão e o templo, Nabot, Miqueias ou Jeroboão: ausência.
"""
import os, re, sys, urllib.parse as up
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1reis_comum as C

PASTA = 'John Chrysostom_PG 47-64'
WBB = 'http://web.archive.org/web/2024id_/http://khazarzar.skeptik.net/pgm/PG_Migne/' + up.quote(PASTA) + '/'
NOTA = ('Transcrição da «Ψηφιακή Πατρολογία» (Univ. do Egeu) da PG (domínio público); as marcas «51.337» são as colunas da PG; hifens e espaços no meio de palavras são da digitação. '
        'Homilia, não comentário versículo a versículo.')
OBRAS = [
    dict(slug='crisostomo-in-eliam-prophetam', nome='cris-elias.pdf', arq='In Eliam prophetam.pdf', vol=56, caps=[17], espurio=True,
         titulo='In Eliam prophetam (Εἰς τὸν προφήτην Ἠλίαν, Λόγος)', passagem='1 Rs 17: Elias, a seca, os corvos, a viúva de Sarepta', cobre='a homilia inteira (breve; só trata do cap. 17)'),
    dict(slug='crisostomo-in-heliam-et-viduam', nome='cris-elias-vidua.pdf', arq='In Heliam et viduam.pdf', vol=51, caps=[17], espurio=False,
         titulo='In Heliam et viduam, et de eleemosyna (Εἰς τὸν Ἠλίαν καὶ εἰς τὴν χήραν, καὶ περὶ ἐλεημοσύνης)', passagem='1 Rs 17,8-16: a viúva de Sarepta e o profeta; a esmola', cobre='a homilia inteira (a esmola é o tema; a viúva de Sarepta é o exemplo central)'),
    dict(slug='crisostomo-in-petrum-et-heliam', nome='cris-petrus-elias.pdf', arq='In sanctos Petrum et Heliam.pdf', vol=50, caps=[17, 18, 19], espurio=True,
         titulo='In sanctos Petrum et Heliam (Λόγος εἰς Πέτρον τὸν ἀπόστολον καὶ Ἠλίαν τὸν προφήτην)', passagem='1 Rs 17–19: Elias, a seca, o Carmelo, Jezabel e Horeb, em paralelo com o apóstolo Pedro',
         cobre='a homilia inteira (Elias e Pedro; o cap. 17 e o 18 pesam mais; o 19, menos)'),
]
G = 'gregos-crisostomo'
usados = set()
for o in OBRAS:
    if not os.path.exists(C.caminho(o['nome']) + '.txt'):
        C.baixar(WBB + up.quote(o['arq']), o['nome'], minimo=500)
    L = C.pdf_linhas(o['nome'])
    cs = [int(m.group(1)) for l in L for m in re.finditer(r'\b%d\.(\d{2,3})\b' % o['vol'], l)]
    ed = f'PG {o["vol"]}, {min(cs)}–{max(cs)} (colunas lidas das marcas do PDF)' if cs else f'PG {o["vol"]}'
    corpo = '\n'.join(L)
    for cap in o['caps']:
        campos = {'Autor': 'São João Crisóstomo (c. 349–407)' + (' (atribuída/espúria)' if o['espurio'] else ''), 'Obra': o['titulo'], 'Passagem': o['passagem'], 'Edição': ed,
                  'Fonte': C.khazarzar_url(PASTA, o['arq']) + ' (fora do ar em 12/2026; cópia do Wayback: ' + WBB + up.quote(o['arq']) + ')', 'Cobre': o['cobre'], 'Oriental': 'sim', 'Língua': 'grc'}
        C.gravar(cap, o['slug'], 'São João Crisóstomo, ' + o['titulo'].split(' (')[0], campos, corpo,
                 NOTA + (' Obra atribuída a Crisóstomo ou espúria: citar com essa ressalva.' if o['espurio'] else ''))
        usados.add(cap)
        print(f'1 Rs {cap}: {o["slug"]} {len(corpo)//1024} KB')
for cap in C.CAPS:
    if cap not in usados:
        C.ausente(cap, G, 'Crisóstomo: nenhuma homilia conservada (índice da pasta de 398 PDFs e varredura de 30 obras) trata deste capítulo; só Elias (17–19). Sem homilia sobre Salomão e o templo, Nabot, Miqueias, Jeroboão.')
C.pista(21, G, 'Crisóstomo, De eleemosyna e In illud Vidua eligatur (PG 51, 321 ss.) citam Acab e Jezabel; Nabot não aparece nas obras varridas; conferir Hom. in Matth. e In epist. ad Rom.')
C.pista(8, G, 'Crisóstomo, In illud Vidi Dominum (PG 56; 6 menções de Salomão) fala do templo de Salomão e do rei Ozias; conferir se há referência à oração de 1 Rs 8,27 («o céu dos céus não te contém»).')
C.gravar_extras(G)
C.finalizar()
for o in OBRAS:
    C.apagar(o['nome'])
