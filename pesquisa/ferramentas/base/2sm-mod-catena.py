"""Santo Tomás de Aquino, *Catena aurea* (Mateus, Lucas): lectios que comentam o que II Samuel narra. Grupo `mod-catena`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2sm-mod-catena.py

Fonte: Corpus Thomisticum, https://www.corpusthomisticum.org/cmt01.html (Mt 1–2) e clc012.html (Lc 1 l. 2–cap. 2); latim; cache em cache/1samuel/modernos/santos/ (usado pelo `baixar`).
Cada lectio começa em «[N] Catena in Mt., cap. 1 l. 4». Cortes (a lectio inteira):
  - 2 Sm 11 (Davi, Betsabé e Urias): Mt 1,6 «ex ea quae fuit Uriae» (cap. 1 l. 4: Agostinho, Remígio, Ambrósio sobre o pecado de Davi e o nome omitido de Betsabé);
  - 2 Sm 7 (a promessa a Davi: «Deus lhe dará o trono de Davi seu pai», 2 Sm 7,12-16): Lc 1,32-33 (cap. 1 l. 10);
  - pistas: Mt 1 l. 4 também em 2 Sm 12 (Lucas faz subir a genealogia por Natã, o profeta que expiou o pecado de Davi, 2 Sm 12).
A Catena é compilação: cada fala é de um Padre ou da Glosa, citado no início. Mt 22,41-45 e Mc 12,35-37 (Davi «em espírito») citam o Sl 109, não 2 Sm: fora.
"""
import html, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2samuel_comum as C

G = 'mod-catena'
U = 'https://www.corpusthomisticum.org/{}.html'
MARCA = re.compile(r'\[\d+\] Catena in (?:Mt|Mc|Lc)\., cap\. (\d+) l\. (\d+)')


def texto(n):
    p = C.baixar(U.format(n), f'modernos/santos/{n}.html', minimo=20000)
    h = open(p, encoding='latin-1').read()
    h = re.sub(r'(?is)<script.*?</script>', '', h)
    h = re.sub(r'</?(I|B)>', '', h, flags=re.I)
    h = re.sub(r'(?i)<br\s*/?>|</p>', '\n', h)
    t = html.unescape(re.sub(r'<[^>]+>', '', h))
    return re.sub(r'[ \t]+', ' ', t)


def lectio(t, cap, l):
    ms = list(MARCA.finditer(t))
    for k, m in enumerate(ms):
        if m.group(1) == str(cap) and m.group(2) == str(l):
            e = ms[k + 1].start() if k + 1 < len(ms) else len(t)
            return t[m.start():e].strip()
    raise KeyError((cap, l))


def main():
    tm, tl = texto('cmt01'), texto('clc012')
    mt = lectio(tm, 1, 4)
    lc = lectio(tl, 1, 10)
    C.gravar(11, 'tomas-catena-aurea-mt-1-6-uria', 'Santo Tomás de Aquino, Catena aurea: «ex ea quae fuit Uriae» (Mt 1,6) e 2 Sm 11',
             {'Autor': 'Santo Tomás de Aquino (1225–1274), compilação de Padres (Agostinho, Remígio, Ambrósio, Crisóstomo, Glosa)',
              'Obra': 'Catena aurea in Matthaeum',
              'Passagem': '2 Sm 11 (Davi, Betsabé e Urias), lido por Mt 1,6 («David autem rex genuit Salomonem ex ea quae fuit Uriae»)',
              'Edição': 'Corpus Thomisticum (edição eletrônica, latim); conferir os direitos antes do site',
              'Fonte': U.format('cmt01'),
              'Cobre': '2 Sm 11: a lectio inteira (cap. 1 l. 4 de Mt), que traz também Salomão e Roboão',
              'Oriental': 'não', 'Língua': 'la'}, f'**[Catena aurea in Matthaeum, cap. 1 l. 4; URL {U.format("cmt01")}]**\n\n' + mt,
             nota='Cada fala é de um Padre citado no início («Augustinus», «Remigius», «Ambrosius»…): a atribuição é a da Catena.')
    C.gravar(7, 'tomas-catena-aurea-lc-1-32-trono-de-davi', 'Santo Tomás de Aquino, Catena aurea: «o trono de Davi seu pai» (Lc 1,32-33) e 2 Sm 7',
             {'Autor': 'Santo Tomás de Aquino (1225–1274), compilação de Padres (Ambrósio, Crisóstomo, Cirilo, Basílio, Beda)',
              'Obra': 'Catena aurea in Lucam',
              'Passagem': '2 Sm 7,12-16 (a promessa a Davi), lido por Lc 1,32-33 («dabit illi Dominus Deus sedem David patris eius»)',
              'Edição': 'Corpus Thomisticum (edição eletrônica, latim); conferir os direitos antes do site',
              'Fonte': U.format('clc012'),
              'Cobre': '2 Sm 7: a lectio inteira (cap. 1 l. 10 de Lc), que trata de toda a anunciação a Maria',
              'Oriental': 'não', 'Língua': 'la'}, f'**[Catena aurea in Lucam, cap. 1 l. 10; URL {U.format("clc012")}]**\n\n' + lc,
             nota='Cada fala é de um Padre citado no início: a atribuição é a da Catena. Só uma parte da lectio trata do trono de Davi.')
    C.pista(12, G, f'Catena aurea in Matthaeum, cap. 1 l. 4: Agostinho nota que Lucas faz a genealogia subir por Natã, o profeta pelo qual Deus expiou o pecado de Davi (2 Sm 12): lectio gravada em 011/base/tomas-catena-aurea-mt-1-6-uria.md — {U.format("cmt01")}')
    C.pista(7, G, f'Catena aurea in Matthaeum, cap. 1 l. 1–2 (Mt 1,1 «filho de Davi»; a promessa feita a Davi): não gravado — {U.format("cmt01")}')
    C.gravar_extras(G)
    C.finalizar()


if __name__ == '__main__':
    main()
