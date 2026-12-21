"""Poetas e autores da castidade/virgindade latinos (Prudêncio, Dracôncio, Sedúlio, Venâncio Fortunato, Aldelmo etc.), passagens sobre Judite (PL, Corpus Corporum), por capítulo. Grupo `mod-poetas`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/jdt-mod-poetas.py

Por citação de Migne «(Judith. N, v)» e palavra-chave (APROXIMADO; _judite_mod_passagens.py). Em verso, a citação de Migne é rara: valem as palavras-chave (Judite, Holofernes, Betúlia).
Arquivo: poetas-passagens-sobre-judite.md. Esperados: Prudêncio (Psychomachia, a Castidade e Judite), Aldelmo (De laudibus virginitatis, Judite entre as virgens e viúvas), Dracôncio, Sedúlio.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _judite_mod_passagens as P

OBRAS = {
    7700: ('Prudêncio, Carmina', 59), 7703: ('Prudêncio, Contra Symmachum', 60), 7704: ('Prudêncio, Dittochaeum', 60), 7705: ('Prudêncio, Peristephanon', 60), 7706: ('Prudêncio, Psychomachia', 60),
    7701: ('Dracôncio, Carmen de Deo', 60), 7702: ('Dracôncio, Satisfactio ad Guntharium', 60), 8271: ('Dracôncio, Hexameron', 60),
    7055: ('Sedúlio, Carmen Paschale', 19), 7056: ('Sedúlio, Carmen de incarnatione', 19),
    8325: ('Venâncio Fortunato, Miscellanea', 88), 8338: ('Venâncio Fortunato, Vita S. Radegundis', 88),
    7752: ('Santo Ênodio de Pavia, Carmina', 63), 7720: ('São Paulino de Nola, Poemata', 61), 7880: ('Arator, De actibus apostolorum', 68),
    8342: ('Aldelmo, De laudibus virginitatis', 89), 8343: ('Aldelmo, De laudibus virginum', 89), 8346: ('Aldelmo, Epistolae', 89), 8344: ('Aldelmo, De octo principalibus vitiis', 89), 21377: ('Aldelmo, De septenario et de metris', 89),
}
if __name__ == '__main__':
    P.rodar('mod-poetas', 'poetas-passagens-sobre-judite', 'Poetas latinos (Prudêncio, Dracôncio, Sedúlio, Venâncio, Aldelmo…), passagens sobre Judite',
            'Vários poetas e autores latinos (Prudêncio, Dracôncio, Sedúlio, Venâncio Fortunato, Aldelmo)', 'Poetas', OBRAS, por_obra=4,
            nota_extra='O autor e a obra de cada trecho estão no rótulo (PL 19 Sedúlio; 59-60 Prudêncio e Dracôncio; 88 Venâncio; 89 Aldelmo). Judite como exemplo de castidade e da vitória do espírito contra o vício.')
