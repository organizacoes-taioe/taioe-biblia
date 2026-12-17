"""Pistas de paralelos: que capítulo de 1–2 Reis (e de Gênesis, Êxodo, Salmos, 1–2 Samuel, Números) já tem base e traz os mesmos gregos/orientais para o capítulo de 2 Cr.

    python3 -I -X utf8 2cr-gregos-paralelos.py

Não copia nada: só anota, em base/_pistas-gregos-paralelos.md de cada capítulo, onde olhar (a base de lá existe em pesquisa/<livro>/<ccc>/base/) e quantos arquivos GREGOS (Língua: grc) e ORIENTAIS
(Língua: syr, também só pista quando for de fora da comunhão) cada capítulo-alvo já tem, contados pelo cabeçalho dos arquivos. 2 Cr 1–36 repete em boa parte 1 Rs 3–22 e 2 Rs 8–25 (e Is 36–39, Jr 52, Esd 1: sem base nesta pasta).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2cronicas_comum as C

P = {
 1: [('1reis', [3], 'Salomão em Gabaon e o pedido de sabedoria (1 Rs 3,4-15)'), ('1reis', [10], 'os cavalos e carros vindos do Egito (1 Rs 10,26-29)')],
 2: [('1reis', [5], 'a aliança com Hiram e a madeira do Líbano (1 Rs 5,15-32; hebr. 2,1-17 = LXX 2,2-18)'), ('1reis', [7], 'Hiram-Abi, o artífice (1 Rs 7,13-14)')],
 3: [('1reis', [6], 'a construção do templo e suas medidas (1 Rs 6)'), ('1reis', [7], 'as colunas Jaquin e Boaz (1 Rs 7,15-22)'), ('genesis', [22], 'o monte Moriá (Gn 22,2; 2 Cr 3,1)'), ('exodo', [25, 26, 36], 'o véu e os querubins do tabernáculo')],
 4: [('1reis', [7], 'o mar de bronze, as bacias e os utensílios (1 Rs 7,23-51)'), ('exodo', [25, 27, 30, 37, 38], 'candelabro, mesa e altar do tabernáculo')],
 5: [('1reis', [8], 'a arca levada ao templo e a nuvem (1 Rs 8,1-11)')],
 6: [('1reis', [8], 'a oração de Salomão (1 Rs 8,12-61; «o céu dos céus não te contém»)'), ('salmos', [132], 'Sl 132,8-10 = 2 Cr 6,41-42')],
 7: [('1reis', [8, 9], 'a dedicação do templo; a aparição a Salomão (1 Rs 8,62-66; 9,1-9)'), ('salmos', [136], 'o refrão «porque é eterna a sua misericórdia» (2 Cr 7,3)')],
 8: [('1reis', [9], 'as cidades e a filha do faraó (1 Rs 9,10-28)')],
 9: [('1reis', [10, 11], 'a rainha de Sabá e a glória de Salomão (1 Rs 10); morte de Salomão (11,41-43)')],
 10: [('1reis', [12], 'a assembleia de Siquém e o cisma (1 Rs 12,1-19)')],
 11: [('1reis', [12], 'Semaías e os bezerros de Jeroboão (1 Rs 12,21-33); os levitas deixam Israel')],
 12: [('1reis', [14], 'Sesac e Roboão (1 Rs 14,21-31)')],
 13: [('1reis', [15], 'Abias de Judá (1 Rs 15,1-8); a guerra com Jeroboão (hebr. 13,23 = LXX 14,1)')],
 14: [('1reis', [15], 'Asa e a reforma (1 Rs 15,9-15)')],
 15: [('1reis', [15], 'Asa, a aliança e a mãe Maaca (1 Rs 15,9-16)')],
 16: [('1reis', [15], 'Asa, Baasa e Ben-Adad (1 Rs 15,16-24)')],
 17: [('1reis', [15, 22], 'Josafá (1 Rs 15,24; 22,41-51)')],
 18: [('1reis', [22], 'Acab, Josafá e o profeta Micaías (1 Rs 22,1-40)')],
 19: [('1reis', [22], 'Josafá (1 Rs 22,41-51)')],
 20: [('1reis', [22], 'Josafá e as naus de Társis (1 Rs 22,41-51)'), ('2reis', [3], 'a campanha contra Moab (2 Rs 3)')],
 21: [('2reis', [8], 'Joram de Judá e a revolta de Edom (2 Rs 8,16-24)'), ('2reis', [1], 'Elias (2 Rs 1)')],
 22: [('2reis', [8, 9], 'Ocozias, Jeú e a morte de Ocozias (2 Rs 8,25-29; 9,16-29)'), ('2reis', [11], 'Atalia mata a descendência real (2 Rs 11,1-3)')],
 23: [('2reis', [11], 'Joiada, Joás e Atalia (2 Rs 11)')],
 24: [('2reis', [12], 'Joás e a restauração do templo (2 Rs 12); o apedrejamento de Zacarias só em 2 Cr 24,20-22 (Mt 23,35)')],
 25: [('2reis', [14], 'Amasias (2 Rs 14,1-20)')],
 26: [('2reis', [15], 'Ozias/Azarias (2 Rs 15,1-7); 2 Cr 26,16-21: o incenso e a lepra só aqui e em 2 Rs 15,5')],
 27: [('2reis', [15], 'Joatão (2 Rs 15,32-38)')],
 28: [('2reis', [16], 'Acaz (2 Rs 16)'), ('2reis', [15], 'a guerra de Peca e Rason (2 Rs 15,37)')],
 29: [('2reis', [18], 'Ezequias e a reforma (2 Rs 18,1-6)')],
 30: [('2reis', [18], 'Ezequias (2 Rs 18,4-6); a grande Páscoa só em 2 Cr 30')],
 31: [('2reis', [18], 'Ezequias e as destruições dos lugares altos (2 Rs 18,4)')],
 32: [('2reis', [18, 19, 20], 'Senaqueribe, a doença de Ezequias e Babilônia (2 Rs 18,13–20,21; Is 36–39: sem base nesta pasta)')],
 33: [('2reis', [21], 'Manassés e Amon (2 Rs 21); a prisão e a conversão de Manassés (2 Cr 33,11-13) e a Oração de Manassés (LXX, Odes 12) só aqui')],
 34: [('2reis', [22], 'Josias e o livro da Lei (2 Rs 22)'), ('2reis', [23], 'a aliança e a reforma (2 Rs 23,1-20)')],
 35: [('2reis', [23], 'a Páscoa de Josias e Meguido (2 Rs 23,21-30)')],
 36: [('2reis', [23, 24, 25], 'os últimos reis e a queda de Jerusalém (2 Rs 23,31–25,30; Jr 52 e Esd 1: sem base nesta pasta)')],
}
SUB = {'1reis': '1 Rs', '2reis': '2 Rs', 'genesis': 'Gn', 'exodo': 'Ex', 'salmos': 'Sl'}


def conta(livro, c):
    d = os.path.join(C.RAIZ, livro, f'{c:03d}', 'base')
    if not os.path.isdir(d):
        return None
    g, o = [], []
    for f in sorted(os.listdir(d)):
        if f.startswith('_') or not f.endswith('.md'):
            continue
        cab = C.ler(os.path.join(d, f))[:1500]
        m = re.search(r'^- Língua: (\S+)', cab, re.M)
        if m and m.group(1) == 'grc':
            g.append(f[:-3])
        elif m and m.group(1) == 'syr':
            o.append(f[:-3])
    return g, o


n = 0
tot = {}
for cap, itens in P.items():
    for livro, caps, nota in itens:
        partes, ng, no = [], 0, 0
        for c in caps:
            r = conta(livro, c)
            if r is None:
                partes.append(f'{SUB[livro]} {c}: SEM pasta de base')
                continue
            g, o = r
            ng += len(g)
            no += len(o)
            partes.append(f'{SUB[livro]} {c}: {len(g)} gregos ({", ".join(g) or "—"}), {len(o)} orientais ({", ".join(o) or "—"})')
        tot[cap] = tot.get(cap, 0) + ng + no
        C.pista(cap, 'gregos-paralelos', f'{nota}. Base já existente em pesquisa/{livro}/<ccc>/base/: ' + '; '.join(partes) + '. Os gregos e os orientais de lá valem aqui; NÃO foram copiados.')
        n += 1
C.pista(33, 'gregos-paralelos', 'A Oração de Manassés (Vulgata, apêndice; LXX, Odes 12; Constituições Apostólicas II,22; Didascalia siríaca) não está na NV nem no cânon de 2 Cr: pista para o cap. 33 (Padres que a citam sobre a penitência de Manassés).')
C.pista(36, 'gregos-paralelos', 'Parte do fim de 2 Cr 36,22-23 é igual ao começo de Esd 1,1-3 (edito de Ciro); Jr 25,11 e 29,10 (os setenta anos): Teodoreto, Procópio, Crisóstomo e Jerônimo comentam em Jeremias e Esdras (sem base nesta pasta).')
C.pista(5, 'gregos-paralelos', 'Sl 132(131) e Sl 136(135), citados nos caps. 5–7, e o refrão «porque é eterno o seu amor» (5,13; 7,3.6): ver os gregos dos Salmos 135–136 (base de Salmos, quando houver).')
C.gravar_extras('gregos-paralelos')
C.finalizar()
print(n, 'pistas')
print('arquivos gregos+orientais já existentes nos paralelos, por capítulo de 2 Cr:', {c: tot.get(c, 0) for c in C.CAPS})
