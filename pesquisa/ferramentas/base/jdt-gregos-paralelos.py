"""Pistas de paralelos de Judite: que capítulo de outros livros com base já traz gregos/orientais úteis para o capítulo de Judite; e onde olhar nos livros ainda sem base (Ester, Daniel, 1 Macabeus, Isaías, Joel, Naum, Lc, 1 Pedro).

    python3 -I -X utf8 jdt-gregos-paralelos.py

Não copia nada: só anota, em base/_pistas-gregos-paralelos.md de cada capítulo, onde olhar e quantos arquivos GREGOS (Língua: grc) e ORIENTAIS (Língua: syr) o capítulo-alvo já tem.
Jdt 8,16 ≈ Nm 23,19; Jdt 8,26-27 ≈ Gn 22; 25–28 (Abraão, Isaac e Jacó provados); Jdt 9,2-4 ≈ Gn 34 (Simeão e Siquém); Jdt 9,7 e 16,2 ≈ Ex 15,3; Jdt 9,10; 13,15; 16,5 ≈ Jz 4,9 (Jael e Débora) e Jz 9,53-54;
Jdt 13 ≈ 1 Sm 17 (Davi e Golias); Jdt 4,9-15 ≈ Jn 3 e Jl 2; Jdt 5,6-19 ≈ Js 24 e Sl 78 (história de Israel); Jdt 16,13-17 ≈ Ex 15 e Sl 98; Jdt 15,12 ≈ Ex 15,20 (Miriam).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _judite_comum as C

P = {
 5: [('josue', [24], 'o resumo da história de Israel por Aquior (Js 24,2-13), que Jdt 5,6-19 retoma'), ('genesis', [11, 12], 'Abraão saído de Ur dos caldeus (Jdt 5,6-8; Gn 11-12)'), ('exodo', [14], 'a travessia do Mar Vermelho (Jdt 5,13; Ex 14)')],
 7: [('numeros', [20, 21], 'a sede no deserto e a água (Jdt 7,20-28 ≈ Nm 20,2-13; 21,4-9)')],
 8: [('numeros', [23], 'Deus não é homem para mentir ou ameaçar (Jdt 8,16 ≈ Nm 23,19)'), ('genesis', [22], 'Abraão provado (Jdt 8,26 ≈ Gn 22)'), ('exodo', [16, 17], 'a murmuração no deserto, que Jdt 8,12-27 usa contra os anciãos (Ex 16-17; Nm 14)')],
 9: [('genesis', [34], 'Simeão vinga Dina (Jdt 9,2-4 ≈ Gn 34)'), ('exodo', [14, 15], 'o Senhor que esmaga as guerras (Jdt 9,7 ≈ Ex 15,3)'), ('juizes', [4, 5], 'a mão de uma mulher (Jdt 9,10 ≈ Jz 4,9)')],
 10: [('rute', [3], 'a mulher que se prepara e se enfeita para o encontro noturno (Jdt 10,3-4 ≈ Rt 3,3)')],
 13: [('juizes', [4, 5], 'Jael e a cabeça de Sísera (Jdt 13 ≈ Jz 4,17-22; 5,24-27)'), ('1samuel', [17], 'Davi corta a cabeça de Golias com a própria espada (Jdt 13,6-8.15 ≈ 1 Sm 17,51)')],
 15: [('exodo', [15], 'Miriam e as mulheres dançam (Jdt 15,12-13 ≈ Ex 15,20-21)'), ('juizes', [5], 'o cântico de Débora (Jz 5) e os cânticos de vitória das mulheres')],
 16: [('exodo', [15], 'o cântico de Judite (Jdt 16,1-17 ≈ Ex 15,1-18 e Jz 5)'), ('juizes', [5], 'o cântico de Débora (Jz 5) como modelo do hino de Judite'), ('salmos', [96, 98], 'o cântico novo (Jdt 16,1; Sl 96; 98)')],
 4: [('juizes', [6], 'o povo clama ao Senhor na angústia (Jdt 4,9-15 ≈ Jz 6,6-7)')],
}
SUB = {'genesis': 'Gn', 'exodo': 'Ex', 'levitico': 'Lv', 'numeros': 'Nm', 'deuteronomio': 'Dt', 'salmos': 'Sl', 'josue': 'Js', 'juizes': 'Jz', 'rute': 'Rt', '1samuel': '1Sm'}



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
for cap, itens in P.items():
    for livro, caps, nota in itens:
        partes = []
        for c in caps:
            r = conta(livro, c)
            if r is None:
                partes.append(f'{SUB[livro]} {c}: SEM pasta de base')
                continue
            g, o = r
            partes.append(f'{SUB[livro]} {c}: {len(g)} gregos ({", ".join(g) or "—"}), {len(o)} orientais ({", ".join(o) or "—"})')
        C.pista(cap, 'gregos-paralelos', f'{nota}. Base já existente em pesquisa/{livro}/<ccc>/base/: ' + '; '.join(partes) + '. Os gregos e os orientais de lá valem aqui; NÃO foram copiados.')
        n += 1
SEM = {
 1: 'Jdt 1: Nabucodonosor «rei dos assírios em Nínive» (Dn 1-4; Esd 4; 2 Rs 24-25): Daniel e Esdras com base própria em pesquisa/ (Esdras); Naum 1-3 (a queda de Nínive): SEM base nesta pasta.',
 3: 'Is 10,5-19 (a Assíria vara da ira de Deus) e Is 36-37 (Senaquerib diante de Jerusalém): Isaías SEM base nesta pasta.',
 4: 'Jl 2,12-17 e Jn 3 (jejum, sacos e cinzas; o povo e os animais): Joel e Jonas SEM base nesta pasta; 1 Mc 3,46-54 (a oração em Masfa): SEM base.',
 8: 'Dn 3 e 13 (Susana, outra mulher provada; Daniel), Est 4-5 (Ester que arrisca a vida pelo povo) e Tb 3 (a oração de Sara): Ester e Daniel SEM base nesta pasta; Tobias tem base própria em pesquisa/tobias.',
 9: 'Est 4,17 (a oração de Ester, LXX), Dn 3,24-90 e Sl 78: Ester e Daniel SEM base nesta pasta.',
 10: 'Est 5,1 (Ester se enfeita e entra diante do rei) e Dn 13 (Susana): SEM base nesta pasta.',
 12: 'Est 2 e Dn 1 (comer à mesa do rei e os alimentos puros): SEM base nesta pasta; Jdt 12,2 (Judite pede comida própria) ≈ Dn 1,8.',
 13: 'Lc 1,42 (Isabel: «bendita és tu entre as mulheres», eco de Jdt 13,18): Lucas SEM base nesta pasta; Gn 3,15 (a cabeça esmagada) nos Padres, como figura de Maria e da Igreja: Gênesis tem base.',
 15: '1 Mc 4,24 e 2 Mc 10,38 (cânticos de vitória) e Lc 1,46-55 (o Magnificat, paralelo de Jdt 16): SEM base nesta pasta.',
 16: 'Ap 15,3 (cântico de Moisés e do Cordeiro) e Lc 1,46-55 (Magnificat): Apocalipse e Lucas SEM base nesta pasta.',
}
for cap, tx in SEM.items():
    C.pista(cap, 'gregos-paralelos', tx + ' (indicação de memória, a conferir).')
C.gravar_extras('gregos-paralelos')
C.finalizar()
print(n, 'pistas')
