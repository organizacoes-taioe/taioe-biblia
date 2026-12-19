"""Pistas de paralelos de Neemias: que capítulo de outros livros com base já traz gregos/orientais úteis para o capítulo de Neemias; e onde olhar nos livros ainda sem base (Isaías, Jeremias, Malaquias, Daniel, 1 Esdras, 2 Macabeus).

    python3 -I -X utf8 ne-gregos-paralelos.py

Não copia nada: só anota, em base/_pistas-gregos-paralelos.md de cada capítulo, onde olhar e quantos arquivos GREGOS (Língua: grc) e ORIENTAIS (Língua: syr) o capítulo-alvo já tem, contados pelo cabeçalho dos arquivos.
Ne 7 = Esd 2; Ne 8,1 ≈ Esd 3,1; Ne 8 ≈ 1 Esdr 9,37-55 (Esdras A, apócrifo); Ne 9 (oração) ≈ Esd 9 e Sl 105–106; 135–136; Ne 10,29-31 e 13,23-27 ≈ Esd 9–10 e Dt 7,1-4; Ne 13,1-2 = Dt 23,4-5; Ne 3–4 e 6 ≈ Esd 4,6-23; Ne 5 ≈ Ex 22,24; Lv 25; Dt 15; Ne 12,27-43 ≈ Esd 6,16-18; Ne 11 ≈ 1 Cr 9; Ne 13,15-22 ≈ Jr 17,19-27.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _neemias_comum as C

P = {
 1: [('esdras', [7], 'Artaxerxes e o pedido de Esdras (Esd 7), o outro enviado do rei à Judeia'), ('salmos', [137], 'Sl 137(136) e Sl 126(125): a lembrança de Sião e a vergonha de Jerusalém em ruínas')],
 2: [('esdras', [4], 'a carta dos adversários e a parada da obra, Esd 4,6-23 (o muro de Jerusalém, o rei Artaxerxes)')],
 3: [('esdras', [4], 'a reconstrução do muro (Esd 4,12-16: «reconstroem os muros»)')],
 4: [('esdras', [4], 'a oposição dos povos vizinhos à obra (Esd 4,1-5.6-23)')],
 5: [('exodo', [22], 'o penhor e os juros (Ex 22,24-26)'), ('levitico', [25], 'o resgate e os juros (Lv 25,35-43: o irmão empobrecido, o escravo, o ano jubilar)'), ('deuteronomio', [15, 23], 'a remissão das dívidas (Dt 15) e os juros ao irmão (Dt 23,20-21)')],
 7: [('esdras', [2], 'a lista dos que voltaram, Ne 7,6-72 = Esd 2')],
 8: [('esdras', [3, 7], 'o sétimo mês e a Lei (Esd 3,1-6; 7,6-10)'), ('levitico', [23], 'a festa das Tendas (Lv 23,33-43), citada em Ne 8,14-15'), ('deuteronomio', [31], 'a leitura da Lei na festa (Dt 31,10-13)')],
 9: [('esdras', [9], 'a oração de confissão de Esdras (Esd 9,6-15), paralelo de Ne 9'), ('salmos', [105, 106, 135, 136], 'Sl 105–106 e 135–136: a história da salvação recitada, como em Ne 9')],
 10: [('esdras', [10], 'o juramento de repudiar as mulheres estrangeiras (Esd 10,3-5; Ne 10,31)'), ('deuteronomio', [7], 'a proibição de casar com os povos da terra (Dt 7,1-4)'), ('levitico', [27], 'as dízimas e as primícias (Lv 27,30-33; Nm 18; Ne 10,33-40)')],
 11: [('1cronicas', [9], 'a lista dos que habitaram Jerusalém, paralelo de Ne 11 (1 Cr 9,2-34)')],
 12: [('esdras', [3, 6], 'a dedicação do templo (Esd 6,16-18) e os cantores e levitas (Esd 3,10-11)'), ('2cronicas', [29], 'a purificação e o louvor com instrumentos (2 Cr 29,25-30), que Ne 12,27 evoca')],
 13: [('esdras', [9, 10], 'as mulheres estrangeiras (Esd 9–10; Ne 13,23-27)'), ('deuteronomio', [23, 7], 'Dt 23,4-5 (amonitas e moabitas, Ne 13,1-2) e Dt 7,1-4')],
}
SUB = {'esdras': 'Esd', 'salmos': 'Sl', 'exodo': 'Ex', 'levitico': 'Lv', 'deuteronomio': 'Dt', '1cronicas': '1 Cr', '2cronicas': '2 Cr'}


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
 1: 'Neemias 1 e Daniel 9 (a oração de Daniel, Dn 9,4-19, paralelo da de Neemias, Ne 1,5-11): Daniel SEM base nesta pasta; Jeremias 29,10 e Dt 30,1-5 (Ne 1,8-9 cita a promessa de reunir os dispersos).',
 2: 'Isaías 58,12 e 61,4 («reconstruirás as ruínas antigas»), Zc 2,5-9 (Jerusalém sem muralhas) e Dn 9,25 («reconstruir Jerusalém»: o decreto do 20.º ano de Artaxerxes, Ne 2,1-8, é um dos pontos de partida possíveis das setenta semanas): Isaías, Zacarias e Daniel SEM base nesta pasta; Eusébio, Demonstratio VIII, é o grego que trata do ponto de partida.',
 4: '2 Mac 1,18–2,13 (a «carta» sobre Neemias e o fogo do altar, 2 Mac 1,18-36): lembra Neemias e o fogo sagrado; 2 Macabeus SEM base nesta pasta (indicação de memória, a conferir).',
 6: 'Ez 13,1-9 e Jr 23 (falsos profetas pagos, Noadias e Semaías, Ne 6,10-14): Ezequiel e Jeremias SEM base nesta pasta.',
 8: '1 Esdras 9,37-55 (= Ne 8,1-12, a leitura da Lei por Esdras: livro apócrifo, o «Esdras A») e a lenda de 4 Esd 14 (Esdras restaura os livros): ambos SEM base nesta pasta. Gregos úteis: a Synopsis do Pseudo-Atanásio (ne-gregos-synopsis).',
 9: 'Dn 9 e Ne 1 (orações penitenciais) e Sl 78, 105, 106 (a história recitada); Daniel SEM base nesta pasta.',
 10: 'Ml 2,10-16 e 3,8-10 (dízimos e casamentos mistos), contemporâneo de Ne 13: Malaquias SEM base nesta pasta.',
 12: 'Sl 30(29) (título: «cântico para a dedicação do templo») e Sl 118(117): os Padres gregos os leem em dedicações de muralhas e templos; ver os arquivos dos salmos, se houver.',
 13: 'Jeremias 17,19-27 (o sábado e as portas de Jerusalém, Ne 13,15-22), Malaquias 2,10-16 e Ne 13,26 (Salomão e as mulheres estrangeiras; 1 Rs 11): Jeremias e Malaquias SEM base nesta pasta; 1 Reis tem base própria.',
}
for cap, txt in SEM.items():
    C.pista(cap, 'gregos-paralelos', txt)
    n += 1
C.gravar_extras('gregos-paralelos')
C.finalizar()
print(n, 'pistas')
