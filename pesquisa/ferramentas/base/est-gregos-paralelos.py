"""Pistas de paralelos de Ester: que capítulo de outros livros com base já traz gregos/orientais úteis para o capítulo de Ester; e onde olhar nos livros ainda sem base (Daniel, Isaías, Jonas, Joel, Ester).

    python3 -I -X utf8 est-gregos-paralelos.py

Não copia nada: só anota, em base/_pistas-gregos-paralelos.md de cada capítulo, onde olhar e quantos arquivos GREGOS (Língua: grc) e ORIENTAIS (Língua: syr) o capítulo-alvo já tem.
Est 3 (Amã, o agagita) ≈ 1 Sm 15 (Agag, rei de Amalec) e Ex 17,8-16 e Dt 25,17-19 (Amalec); Est 4,16 (o jejum de três dias) ≈ Jn 3 e Jl 2; Est 4,17 (oração de Ester) ≈ Dn 3 e 9 e Jdt 9;
Est 5,1-2 (diante do rei) ≈ Jdt 10–12; Est 7 (Amã no patíbulo) ≈ Sl 7,16-17 e 9,16; Est 6 (a honra de Mardoqueu) ≈ Gn 41,42-43 (José) e Dn 5,29; Est 9 (Purim) ≈ Ex 17 e 1 Sm 15.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _ester_comum as C

P = {
 3: [('1samuel', [15], 'Agag, rei de Amalec, e o agagita Amã (Est 3,1 ≈ 1 Sm 15; os Padres veem em Amã o descendente de Amalec)'), ('exodo', [17], 'a guerra eterna contra Amalec (Ex 17,8-16; Est 3 e 9)'), ('deuteronomio', [25], 'apagar a memória de Amalec (Dt 25,17-19)')],
 4: [('juizes', [4, 5], 'a mulher que salva o povo pela própria mão (Jz 4-5 ≈ Est 4-5)'), ('judite', [9], 'a oração de Judite (Jdt 9), irmã da oração de Ester (Est 4,17k-17z)'), ('judite', [8], 'a mulher que arrisca a vida pelo povo (Jdt 8)')],
 5: [('judite', [10, 12], 'a mulher que se enfeita e entra diante do poderoso (Jdt 10,3-4; 12 ≈ Est 5,1-2)'), ('rute', [3], 'a mulher que se prepara e se apresenta (Rt 3,3)')],
 7: [('salmos', [7, 9], 'o malvado cai na cova que cavou (Sl 7,16-17; 9,16 ≈ Est 7,10)')],
 9: [('1samuel', [15], 'Saul poupa Agag; os judeus de Ester não tomam despojo (Est 9,10.15.16 ≈ 1 Sm 15)'), ('exodo', [17], 'Amalec vencido (Ex 17 ≈ Est 9)')],
 6: [('genesis', [41], 'José honrado com anel, veste e carro (Gn 41,42-43 ≈ Est 6,8-11)')],
}
SUB = {'genesis': 'Gn', 'exodo': 'Ex', 'levitico': 'Lv', 'numeros': 'Nm', 'deuteronomio': 'Dt', 'salmos': 'Sl', 'josue': 'Js', 'juizes': 'Jz', 'rute': 'Rt', '1samuel': '1Sm', 'judite': 'Jdt'}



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
 1: 'Dn 1-6 (a corte persa e babilônica; Daniel e Mardoqueu, ambos funcionários do rei estrangeiro) e Esd 4-7 (Artaxerxes): Daniel SEM base nesta pasta; Esdras tem base própria em pesquisa/esdras.',
 2: 'Gn 39-41 (José) e Dn 1 (o jovem judeu na corte, que não revela a fé): SEM base nesta pasta (Daniel); Gênesis tem base.',
 4: 'Dn 3,24-90 e Dn 9 (a oração de quem confessa os pecados do povo), Jn 3 e Jl 2 (jejum, sacos e cinzas): Daniel, Jonas e Joel SEM base nesta pasta; 1 Mc 3,46-54 (a oração em Masfa): SEM base.',
 8: 'Dn 6 (o decreto que não se pode revogar; Daniel salvo) e Dn 3: SEM base nesta pasta.',
 10: 'Dn 7-12 (o sonho e sua explicação) e Gn 41 (o sonho do Faraó; José): Daniel SEM base nesta pasta; Gênesis tem base. Ap 12 (o dragão; a mulher): SEM base.',
}
for cap, tx in SEM.items():
    C.pista(cap, 'gregos-paralelos', tx + ' (indicação de memória, a conferir).')
C.gravar_extras('gregos-paralelos')
C.finalizar()
print(n, 'pistas')
