"""Santo Ambrósio, passagens sobre o Êxodo (PL 14–16, Corpus Corporum), por capítulo. Grupo `latinos-ambrosio`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ex-lat-ambrosio.py

Ambrósio não tem comentário ao Êxodo. Passagens por nota de Migne «(Exod. N, v)» e por palavra-chave (_exodo_mod_passagens.py): De mysteriis 6971
e De sacramentis 6976 (mar Vermelho, Mara, maná, rocha: Êx 14–17), De officiis 6974, Expositio Evangelii secundum Lucam 6965, De Spiritu Sancto 6967,
De fide 21369, Hexaemeron 6958, Enarrationes in XII psalmos 6956, De Jacob 6950, De poenitentia 6975, De virginibus 21380, De Tobia 6951,
De fuga saeculi 6954, Apologia David 6945, Epistulae 21400/6979, Commentarius in Cantica 6963, Sermones 7019. Arquivo: ambrosio-passagens-sobre-o-exodo.md.
Dois grupos de pistas: o que sobra sem capítulo e o que Ambrósio comenta no De mysteriis (sem lema).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _exodo_comum as C
import _exodo_mod_passagens as P

OBRAS = {
    6971: ('De mysteriis', 16), 6976: ('De sacramentis', 16), 6974: ('De officiis ministrorum', 16), 6965: ('Expositio Evangelii secundum Lucam', 15),
    6967: ('De Spiritu Sancto', 16), 21369: ('De fide', 16), 6958: ('Hexaemeron', 14), 6956: ('Enarrationes in XII psalmos', 14),
    6950: ('De Jacob et vita beata', 14), 6975: ('De poenitentia', 16), 21380: ('De virginibus', 16), 6951: ('De Tobia', 14),
    6954: ('De fuga saeculi', 14), 6945: ('Apologia prophetae David', 14), 21400: ('Epistolae (classis I)', 16), 6979: ('Epistolae (classis II)', 16),
    6963: ('Commentarius in Cantica canticorum', 15), 7019: ('Sermones', 17), 21372: ('De institutione virginis', 16),
}
REGRAS = [
    (3, r'\bin rubo\b|\brubum\b|\brubus\b|ego sum qui sum|ardentem rubum'),
    (7, r'virga Moysi.{0,40}(serpent|colubr)|magi Pharaonis'),
    (8, r'decem plagis|decem plagas|plagas Aegypti|plagis Aegypti|sciniph|ranae|ranas'),
    (12, r'agnum (occid|paschae)|phase\b|sanguine agni|postes (domorum|domus)|pascha ?(Hebr|Judae|Domini)'),
    (14, r'mare Rubrum|maris Rubri|mari Rubro|per mare (siccum|transi)|transitus maris|transitum maris|submersi (sunt )?Aegyptii|Aegyptii submers|columna nubis|columna ignis|Pharaoh? .{0,40}(mari|submers)'),
    (15, r'aquam amaram|aqua amara|\bMara\b|lignum .{0,30}(mitt|aqua|dulc)|canticum.{0,20}Moys|cantemus Domino'),
    (16, r'\bmanna\b|\bmannae\b|coturnic|panem de caelo'),
    (17, r'petram percuss|percussa petra|petra percussa|\bAmalec\b|manus Moysi|ex petra.{0,30}aqua|aquam de petra'),
    (20, r'decem praecept|decalog|tabulis lapideis|tabulas (legis|lapide)'),
    (28, r'vestem sacerdotal|rationale iudicii|superhumerale|tunica talaris|vestis pontificis'),
    (32, r'vitulum (aureum|conflatilem|fusilem)|vitulus aureus|caput vituli|adoraverunt vitulum|fecerunt vitulum'),
    (25, r'\barca testamenti\b|propitiatori|cherubim .{0,30}arc'),
    (34, r'facie Moysi|velamen.{0,30}(Moys|facie)|cornuta'),
]
res = P.achar(OBRAS, REGRAS, por_obra=5)
n = 0
for cap in C.CAPS:
    tr = res.get(cap)
    if not tr:
        C.ausente(cap, 'latinos-ambrosio', f'Ambrósio: nenhuma passagem localizada sobre Êx {cap} nas obras varridas (por nota de Migne ou palavra-chave).')
        continue
    kb = P.gravar_cap(cap, 'ambrosio-passagens-sobre-o-exodo', 'Santo Ambrósio, passagens sobre o Êxodo',
                      'Santo Ambrósio de Milão (c. 340–397)', OBRAS, tr,
                      curto='Ambrósio', nota_extra='Ambrósio não tem comentário contínuo ao Êxodo; o De mysteriis e o De sacramentis (batismo e eucaristia) lêem o mar Vermelho, Mara, o maná e a rocha.')
    n += 1
    print(f'Êx {cap:2d}: {len(tr)} trecho(s) {kb//1024} KB')
C.pista(14, 'latinos-ambrosio', 'Ambrósio, De mysteriis (PL 16, 389–410; idno 6971) §§ 12–13 e De sacramentis I–II (PL 16, 417–): a travessia do mar Vermelho, Mara, o maná e a rocha como figuras do batismo e da eucaristia; os cortes por palavra-chave podem ter deixado parágrafos de fora.')
C.gravar_extras('latinos-ambrosio')
C.finalizar()
print(n, 'arquivos')
