"""Beda, De templo Salomonis (PL 91, 735–808; CCSL 119A), por capítulo de 1 Reis (5, 6 e 7).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1rs-lat-beda-templo.py

Texto 8464 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.Beda.DeTeSal). Comentário alegórico (a Igreja, Cristo, os eleitos) à construção do templo, em 25 «CAPUT» (o Corpus numera o último «XXXIV» no 24º) que seguem 3 Rs (Vg) 5–7:
cap. I–IV: preparativos (Hiram, operários, pedra; 1 Rs 5) com a «Epistola ad Accam» e o «Incipit liber» → 1 Rs 5; cap. V–XVII: data, medidas, janelas, paredes, oráculo, querubins, portas, átrios, anos da obra (1 Rs 6); cap. XVIII–XXV: colunas, mar de bronze,
bases e pias, altares, mesas, candelabros, portas, fim da obra (1 Rs 7,13-51). Corte exato pelos «CAPUT». Beda não comenta 1 Rs 8 (a dedicação) nesta obra; ver as questões 14–15 e Rábano/Glosa.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1reis_comum as C

URL = 'https://mlat.uzh.ch/browser/cps_2.Beda.DeTeSal'
GRUPO = 'lat-beda-templo'
L = C.cc_linhas(8464)
capi = [i for i, l in enumerate(L) if re.match(r'^\s*CAPUT (?:[IVXL]+\b|PRIMUM)', l)]
assert len(capi) == 25, len(capi)
c6, c7 = capi[4], capi[17]
por = {5: (0, c6), 6: (c6, c7), 7: (c7, len(L))}
desc = {5: ('cap. I–IV (+ Epistola ad Accam)', 'a preparação da obra: Hiram, os operários, a pedra (cap. I–IV), precedida da carta a Acca e da apresentação'),
        6: ('cap. V–XVII', 'a construção do templo: data, medidas, janelas, paredes, oráculo, querubins, portas, átrios, anos da obra (1 Rs 6)'),
        7: ('cap. XVIII–XXV', 'as colunas de bronze, o mar, as bases e pias, os altares, mesas e candelabros, a conclusão da obra (1 Rs 7,13-51)')}
for cap in C.CAPS:
    if cap not in por:
        C.ausente(cap, GRUPO, f'Beda, De templo Salomonis: nenhum trecho sobre 1 Rs {cap} (a obra só trata de 1 Rs 5–7).')
        continue
    a, b = por[cap]
    corpo = C.cortar(L, a, b)
    campos = {
        'Autor': 'Beda, o Venerável (672/3–735)',
        'Obra': 'De templo Salomonis liber (com a Epistola ad Accam)',
        'Passagem': f'1 Rs {cap} ({desc[cap][0]})',
        'Edição': C.edicao_pl(91, corpo) + '; CCSL 119A (Hurst)',
        'Fonte': URL,
        'Cobre': 'o comentário alegórico: ' + desc[cap][1] + '; corte exato pelos «CAPUT» (ver a numeração: Beda segue a Vulgata, hebr. 5,15-32 = Vg 5)',
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(cap, 'beda-de-templo-salomonis', 'Beda, De templo Salomonis', campos, corpo,
             'Obra-chave para 1 Rs 5–7 (Beda repete a leitura em De tabernaculo, sem o texto de 3 Rs). Texto da PL revisto no Corpus Corporum, com colunas «[col. …]»; notas de Migne numeradas.')
    print('1 Rs', cap, a, b, b - a)
C.pista(8, GRUPO, 'Beda, De templo Salomonis, não tem capítulo sobre a dedicação (1 Rs 8); a arca e o oráculo estão no cap. X–XIII (1 Rs 6); Beda, De tabernaculo et vestibus sacerdotum (Corpus 8463, PL 91, 393–498) trata do tabernáculo, não de 1 Rs.')
C.gravar_extras(GRUPO)
C.finalizar()
