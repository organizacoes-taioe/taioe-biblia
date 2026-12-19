"""Pistas de paralelos de Tobias: que capítulo de outros livros com base já traz gregos/orientais úteis para o capítulo de Tobias; e onde olhar nos livros ainda sem base (Jó, Provérbios, Eclesiástico, Isaías, Jonas, Naum, Mt, Lc, Atos, Apocalipse).

    python3 -I -X utf8 tb-gregos-paralelos.py

Não copia nada: só anota, em base/_pistas-gregos-paralelos.md de cada capítulo, onde olhar e quantos arquivos GREGOS (Língua: grc) e ORIENTAIS (Língua: syr) o capítulo-alvo já tem, contados pelo cabeçalho dos arquivos.
Tb 1,6-8 ≈ Dt 14,22-29; 26,12-15 (dízimos); Tb 2,1-10 ≈ Jó 2,9-10 (a esposa, a prova do justo cego); Tb 3,17; 5,4-22 ≈ Ex 23,20-23 e Gn 24,7.40 (o anjo que vai adiante); Tb 4,3-4.12 ≈ Ex 20,12; Dt 5,16; Gn 24 (casar na parentela);
Tb 4,10; 12,9 ≈ Pr 10,2; 11,4; Eclo 3,30; 29,12; Tb 4,15 ≈ Mt 7,12; Lc 6,31; Tb 7-8 ≈ Gn 24 e Gn 2,18-24; Tb 12,12-15 ≈ Ap 8,2-4; At 10,4; Tb 13,16-17 ≈ Is 54,11-12; Ap 21; Tb 14,4.8 ≈ Jn e Na.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _tobias_comum as C

P = {
 1: [('deuteronomio', [14, 26], 'as dízimas e primícias de Tb 1,6-8 (Dt 14,22-29; 26,12-15; Nm 18)'), ('levitico', [21, 22], 'a impureza do contato com os mortos (Tb 2,9: Tobit se purifica depois de enterrar; Lv 21,1-4)')],
 2: [('numeros', [19], 'a purificação de quem toca em morto (Nm 19,11-22; Tb 2,9)'), ('genesis', [24], 'a vinda da noiva e o anjo (Gn 24,7), paralelo da jornada de Tb 5–9')],
 3: [('genesis', [24], 'a prece do servo de Abraão e o anjo adiante (Gn 24,7.12-14), que Tb 3,17 e 5,4 retomam')],
 4: [('deuteronomio', [14, 15], 'a esmola ao pobre (Dt 15,7-11; 14,28-29), base de Tb 4,7-11'), ('exodo', [20, 22], 'honra aos pais (Ex 20,12) e o salário do pobre/penhor (Ex 22,24-26)')],
 5: [('exodo', [23], 'o anjo que vai adiante (Ex 23,20-23), que acompanha Tobias em Tb 5,4-22'), ('genesis', [24], 'o servo e o anjo na viagem (Gn 24,7.40)')],
 6: [('genesis', [24], 'o encontro com a noiva no caminho (Gn 24,15-27)')],
 7: [('genesis', [24, 29], 'o casamento arranjado (Gn 24,50-53; 29,15-30: Laban e Raguel)')],
 8: [('genesis', [2], 'a ajuda semelhante a Adão (Gn 2,18-24), na oração nupcial de Tb 8,6')],
 12: [('salmos', [34, 91], 'o anjo do Senhor (Sl 34(33),8; 91(90),11), paralelo do anjo de Tb 12,12-15')],
 13: [('salmos', [145, 146, 147, 148], 'o hino de louvor (Sl 145–148) e Ap 21 (Jerusalém de pedras preciosas)')],
}
SUB = {'genesis': 'Gn', 'exodo': 'Ex', 'levitico': 'Lv', 'numeros': 'Nm', 'deuteronomio': 'Dt', 'salmos': 'Sl'}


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
 1: 'Tobias e Jó: Jó 1–2 (o justo provado); Amós 8,10 (Tb 2,6: «converterei vossas festas em luto»): Jó e Amós SEM base nesta pasta; Tb 1,3-8 ≈ Dt 14 e 26 (ver acima).',
 2: 'Jó 2,9-10 (a esposa que escarnece o justo: Tb 2,14) e 1,21: Jó SEM base nesta pasta. Aiacar (Ahiqar): a história de Aiacar, Aman e Nadab (Tb 1,21-22; 11,18; 14,10), conhecida em siríaco, árabe, armênio e aramaico de Elefantina: ver Pseudo-Efrém e o Digital Syriac Corpus (tb-ori-siriaco).',
 3: 'Sara e Asmodeu (Tb 3,8.17; 6,14-17): paralelo de Gn 6 e Nm 25? Não há; ver o Testamento de Salomão (Asmodeu), apócrifo grego, SEM base aqui (indicação de memória, a conferir).',
 4: 'Pr 10,2; 11,4 («a justiça livra da morte»), Eclo 3,30; 29,12 (a esmola «livra de todo mal») e 40,24; Mt 7,12 e Lc 6,31 (regra de ouro, positiva); Mt 6,19-21 (o tesouro no céu: Tb 4,9) e Lc 11,41; 12,33; At 10,4.31 e 2 Cor 9,6-12: Provérbios, Eclesiástico, Mt, Lc, Atos SEM base nesta pasta (2 Coríntios tem base própria em pesquisa/2corintios).',
 6: 'Jó 1,6; 2,1 e Mc 5 (o exorcismo): o demônio ligado e expulso (Tb 8,3; cf. Ap 20,1-3); Mc 5 SEM base nesta pasta.',
 11: 'Mt 9,27-31; Jo 9 (a cura do cego pelo barro e a fé): o colírio de fel e a cura de Tobit (Tb 11,11-13), em paralelo com Jo 9,6-7 nos Padres (Agostinho, Crisóstomo): Jo SEM base nesta pasta.',
 12: 'Ap 8,2-4 (os sete anjos diante de Deus e a oração dos santos oferecida por um anjo; Ap 1,4; 5,6), At 10,4 (as orações e esmolas de Cornélio «subiram em memória»), Mt 18,10 (os anjos que contemplam a face do Pai) e Hb 1,14: Apocalipse, Atos, Mt e Hb SEM base nesta pasta. Enoque 20,1-8 (os sete arcanjos, Rafael «um dos santos anjos»; apócrifo, grego e etíope): SEM base.',
 13: 'Is 54,11-12 e 60,10-14 (Jerusalém de safiras e esmeraldas), Ap 21,10-27 e Sl 87: Isaías e Apocalipse SEM base nesta pasta; 1 Sm 2,6 e Sb 16,13 («tu fazes descer às portas do Hades e subir»: Tb 13,2).',
 14: 'Jn 3–4 (Nínive) e Na 1–3 (a queda de Nínive: Tb 14,4.8, onde o texto longo põe «Jonas», a versão breve «Naum»): Jonas e Naum SEM base nesta pasta; Aiacar e Aman (Tb 14,10: «viu o que Aman fez a Aiacar»): ver Tb 2.',
}
C.gravar_extras('gregos-paralelos')
C.finalizar()
print(n, 'pistas')
