"""Latinos medievais, passagens sobre Judite (PL, Corpus Corporum), por capítulo (Jdt 1–16). Grupo `mod-medievais`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/jdt-mod-medievais.py

Por citação de Migne «(Judith. N, v)» / «Judith N» e palavra-chave (APROXIMADO; _judite_mod_passagens.py). Numeração de Migne = Vulgata de Jerônimo (capítulo quase sempre igual ao nosso). Arquivo: medievais-passagens-sobre-judite.md.
Alcuíno, Beda (fora do comentário), Haymo, Pascásio, São Pedro Damião, Bruno de Segni, Ruperto, Hugo de São Vítor, Honório de Autun (Sigillum Mariae), Hildeberto, Marbodo, Gerhoh, Pedro Venerável, Pedro de Celle, Pedro de Blois, Anselmo.
São Boaventura (Opera omnia, Quaracchi) NÃO está no Corpus Corporum: só pista. Aldelmo vai no grupo `mod-poetas`.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _judite_mod_passagens as P

OBRAS = {
    8464: ('São Beda, De templo Salomonis', 91), 8463: ('São Beda, De tabernaculo et vasis eius', 91), 8466: ('São Beda, Hexaemeron', 91), 8469: ('São Beda, In Evangelium S. Ioannis', 92), 8470: ('São Beda, In Evangelium S. Lucae', 92),
    8492: ('São Beda, Super epistolas catholicas', 93), 8509: ('São Beda, Homiliae', 94), 8527: ('São Beda, Historia ecclesiastica', 95),
    8681: ('Alcuíno, Interpretationes nominum Hebraicorum', 100), 9072: ('Haymo de Halberstadt, Commentaria in Isaiam', 116),
    9114: ('Pascásio Radberto, Expositio in Matthaeum', 120), 10045: ('São Pedro Damião, Epistolae', 144), 10066: ('São Pedro Damião, Collectanea in Vetus Testamentum', 145),
    10809: ('Bruno de Segni, Commentaria in Lucam', 165), 21403: ('Bruno de Segni, Expositio in Pentateuchum', 164),
    10879: ('Ruperto de Deutz, Commentarius in Matthaeum', 168), 10877: ('Ruperto de Deutz, Commentaria in XII prophetas minores', 168), 10897: ('Ruperto de Deutz, De divinis officiis', 170),
    11082: ('Hugo de São Vítor, De sacramentis', 176), 11087: ('Hugo de São Vítor, Eruditio didascalica', 176), 11070: ('Hugo de Fouilloy, De claustro animae', 176),
    10990: ('Honório de Autun, Gemma animae', 172), 11485: ('Gerhoh de Reichersberg, Liber de aedificio Dei', 194), 11474: ('Gerhoh de Reichersberg, Commentarius aureus in Psalmos', 193),
    11469: ('Gerhoh de Reichersberg, Commentarius aureus in Psalmos (2)', 193), 11411: ('Pedro, o Venerável, Adversus Petrobrusianos', 189),
    11625: ('Pedro de Celle, Sermones', 202), 11723: ('Pedro de Blois, Sermones', 207), 11181: ('Hervé de Bourg-Dieu, Commentaria in Isaiam', 181),
    10940: ('Hildeberto de Lavardin, Sermones', 171), 10622: ('Santo Anselmo, Homiliae et exhortationes', 158), 11115: ('Pedro Abelardo, Epistolae', 178), 11703: ('Tomás Cisterciense, Commentaria in Cantica canticorum', 206), 10606: ('Santo Anselmo, Cur Deus homo', 158), 10381: ('Rufino, De bono pacis', 21),
    # Alcuíno (PL 100-101), Honório de Autun (PL 172), Hildeberto de Lavardin (PL 171), Marbodo de Rennes (PL 171), Pascásio Radberto (PL 120), Pedro de Blois (PL 207), Euquério (PL 50), Avito (PL 59)
    8678: ('Alcuíno, Commentaria super Ecclesiasten', 100), 8703: ('Alcuíno, De virtutibus et vitiis', 101), 8687: ('Alcuíno, Carmina', 101), 8702: ('Alcuíno, De usu Psalmorum', 101), 8701: ('Alcuíno, De rhetorica et virtutibus', 101),
    10989: ('Honório de Autun, Expositio in Psalmos', 172), 10988: ('Honório de Autun, Expositio in Cantica canticorum', 172), 10999: ('Honório de Autun, Sigillum Mariae', 172), 10997: ('Honório de Autun, Scala coeli major', 172),
    11000: ('Honório de Autun, Speculum ecclesiae', 172), 10981: ('Honório de Autun, De imagine mundi', 172), 10986: ('Honório de Autun, Elucidarium', 172), 10985: ('Honório de Autun, De vita claustrali', 172),
    10932: ('Hildeberto de Lavardin, Epistolae', 171), 10918: ('Hildeberto de Lavardin, Carmina miscellanea', 171), 10916: ('Hildeberto de Lavardin, Carmen in libros regum', 171), 10919: ('Hildeberto de Lavardin, De Machabaeis', 171),
    10915: ('Hildeberto de Lavardin, Applicatio moralis', 171), 10928: ('Hildeberto de Lavardin, De quattuor virtutibus vitae honestae', 171), 10943: ('Hildeberto de Lavardin, Tractatus theologicus', 171), 10936: ('Hildeberto de Lavardin, Moralis philosophia', 171),
    10948: ('Marbodo de Rennes, Carmina varia', 171), 10955: ('Marbodo de Rennes, Epistolae', 171), 10953: ('Marbodo de Rennes, Decem capitula', 171), 10952: ('Marbodo de Rennes, De tribus inimicis', 171), 10959: ('Marbodo de Rennes, Poema de septem Machabaeis', 171),
    9108: ('Pascásio Radberto, De fide spe et charitate', 120), 9109: ('Pascásio Radberto, De partu Virginis', 120), 9115: ('Pascásio Radberto, Expositio in Psalmum XLIV', 120), 9116: ('Pascásio Radberto, In Lamentationes Jeremiae', 120),
    11717: ('Pedro de Blois, Epistolae', 207), 11709: ('Pedro de Blois, De XII utilitatibus tribulationis', 207), 11722: ('Pedro de Blois, Poemata', 207), 11713: ('Pedro de Blois, De divisione et scriptoribus sacrorum', 207), 11706: ('Pedro de Blois, Compendium in Job', 207),
    7549: ('Euquério de Lyon, Formulae spiritalis intelligentiae', 50), 7551: ('Euquério de Lyon, Instructiones', 50), 7688: ('Avito de Viena, De Mosaicae historiae gestis', 59), 7689: ('Avito de Viena, Epistolae', 59),
    # São Pedro Damião (PL 144-145)
    10045: ('São Pedro Damião, Epistolae', 144), 10048: ('São Pedro Damião, Sermones', 144), 10066: ('São Pedro Damião, Collectanea in Vetus Testamentum', 145), 10076: ('São Pedro Damião, De bono status religiosi', 145),
    10080: ('São Pedro Damião, De castitate et mediis eam tuendi', 145), 10119: ('São Pedro Damião, Institutio monialis', 145), 10062: ('São Pedro Damião, Apologeticum de contemptu saeculi', 145), 10102: ('São Pedro Damião, De perfectione monachorum', 145),
    10117: ('São Pedro Damião, Expositio mystica historiarum Libri Geneseos', 145), 10110: ('São Pedro Damião, De variis sacris quaestionibus', 145), 10107: ('São Pedro Damião, De spiritualibus deliciis', 145), 10104: ('São Pedro Damião, De quadragesima', 145),
    10109: ('São Pedro Damião, De variis miraculosis narrationibus', 145), 10123: ('São Pedro Damião, Liber gratissimus', 145), 10121: ('São Pedro Damião, Liber Dominus vobiscum', 145), 10122: ('São Pedro Damião, Liber Gomorrhianus', 145),
    10096: ('São Pedro Damião, De laude flagellorum', 145), 10089: ('São Pedro Damião, De fluxa gloria mundi', 145), 10111: ('São Pedro Damião, De vera felicitate ac sapientia', 145), 10113: ('São Pedro Damião, De vita eremitica', 145), 10079: ('São Pedro Damião, De caelibatu sacerdotum', 145),
}

def disponiveis(obras):
    ok, falhas = {}, []
    for i, v in obras.items():
        try:
            P.garantir(i)
            ok[i] = v
        except Exception as e:  # noqa
            falhas.append(f'{v[0]} (idno {i}): {str(e)[:60]}')
            print('  indisponível', i, v[0])
    return ok, falhas


if __name__ == '__main__':
    OBRAS, FALHAS = disponiveis(OBRAS)
    P.rodar('mod-medievais', 'medievais-passagens-sobre-judite', 'Latinos medievais, passagens sobre Judite (Alcuíno a Pedro de Blois)',
            'Vários autores latinos medievais (Alcuíno, Beda fora do comentário, Haymo, Pascásio, Pedro Damião, Bruno de Segni, Ruperto, Hugo de São Vítor, Honório, Hildeberto, Marbodo, Gerhoh, Pedro Venerável, Pedro de Celle, Pedro de Blois)', 'Medievais', OBRAS, por_obra=3,
            nota_extra='Autor e obra de cada trecho estão no rótulo; volumes da PL de 91 a 207. Beda: as homilias e as demais obras, FORA do comentário (que é do grupo dos latinos). Esperados: Pedro Damião (Judite entre as viúvas e a castidade; De bono status religiosi), Honório de Autun (Sigillum Mariae), Hildeberto, Alcuíno (De virtutibus et vitiis).',
            cap_pistas={1: 'São Boaventura (Opera omnia, Quaracchi; Judite em comentários e sermões): NÃO baixado (fora do Corpus Corporum; sem fonte livre em texto simples achada nesta rodada); conferir em franciscan-archive.org ou documentacatholicaomnia.eu antes da pesquisa do capítulo.'})
    if FALHAS:
        caps = [c for c in P.C.CAPS if os.path.exists(os.path.join(P.C.pasta_base(c), 'medievais-passagens-sobre-judite.md'))]
        P.registrar('mod-medievais', 'Latinos medievais (Alcuíno a Pedro de Blois)', caps, 'palavra-chave APROXIMADA; textos indisponíveis no Corpus Corporum: ' + '; '.join(FALHAS))
