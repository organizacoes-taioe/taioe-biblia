"""Pistas de paralelos: que capítulo de outros livros (2 Crônicas, Salmos…) já tem base e traz gregos/orientais úteis para o capítulo de Esdras; e onde olhar nos livros ainda sem base (Neemias, Ageu, Zacarias, Isaías, Jeremias, Daniel).

    python3 -I -X utf8 esd-gregos-paralelos.py

Não copia nada: só anota, em base/_pistas-gregos-paralelos.md de cada capítulo, onde olhar e quantos arquivos GREGOS (Língua: grc) e ORIENTAIS (Língua: syr) o capítulo-alvo já tem, contados pelo cabeçalho dos arquivos.
Esd 1,1-3 = 2 Cr 36,22-23; Esd 2 ≈ Ne 7,6-72; Esd 3,1 ≈ Ne 7,72–8,1; Esd 7–10 (Esdras e a Lei) liga com Ne 8–10; Esd 5–6 com Ag 1–2 e Zc 1–8; Esd 1 com Is 44,28–45,13 e Jr 25,11-12; 29,10; Dn 9,24-27.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _esdras_comum as C

P = {
 1: [('2cronicas', [36], 'o edito de Ciro (2 Cr 36,22-23 = Esd 1,1-3) e os setenta anos de Jeremias (2 Cr 36,21; Jr 25,11; 29,10)'),
     ('salmos', [126], 'Sl 126(125): «quando o Senhor trouxe de volta os cativos de Sião» (a volta do exílio)')],
 2: [('2cronicas', [36], 'a volta dos exilados, o retorno sob Ciro (2 Cr 36,23)')],
 3: [('2cronicas', [36], 'a reconstrução do altar e do templo, o 7.º mês (paralelo geral; 2 Cr 36,23: «construir-lhe um templo»)')],
 5: [('2cronicas', [36], 'a volta e o templo (2 Cr 36,23)')],
 6: [('2cronicas', [35], 'a Páscoa de Josias (2 Cr 35,1-19), comparada à Páscoa do segundo templo (Esd 6,19-22)')],
}
SUB = {'2cronicas': '2 Cr', 'salmos': 'Sl'}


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
 1: 'Isaías 44,28–45,13 (Ciro, «meu pastor» e «ungido»), Jeremias 25,11-12 e 29,10 (os setenta anos), Daniel 9 (setenta semanas) e Ag/Zc: livros SEM base nesta pasta; Teodoreto, Cirilo, Procópio, Crisóstomo e Eusébio comentam lá.',
 2: 'Neemias 7,6-72 repete esta lista (Esd 2); Neemias: livro SEM base nesta pasta; os Padres que comentam a lista dos retornados (Orígenes, Crisóstomo) estão ligados ao livro de Neemias.',
 3: 'Ageu 2,3 e Zacarias 4,9-10: os que viram o primeiro templo choram (Esd 3,12) e «não desprezeis o dia das pequenas coisas»; Ageu e Zacarias: SEM base nesta pasta; Cirilo, In XII prophetas, e Teodoreto, In XII prophetas.',
 4: 'Esd 4,6-23 (cartas dos adversários, Artaxerxes) e Ne 4 e 6: Neemias, SEM base nesta pasta.',
 5: 'Ageu 1–2 e Zacarias 1–8 (Esd 5,1-2; 6,14: os profetas Ageu e Zacarias, Zorobabel e Josué): Ageu e Zacarias, SEM base nesta pasta; Cirilo, Teodoreto, Crisóstomo (In oraculum Zachariae) e Jerônimo comentam lá.',
 7: 'Neemias 8 (Esdras lê a Lei) e a lenda de 4 Esd 14; Daniel 9 e o decreto de Artaxerxes como início das setenta semanas: Neemias e Daniel, SEM base nesta pasta.',
 8: 'Neemias 7,5 ss. e Esd 8,21-23 (o jejum no rio Aava) (jejum de preparação da viagem): Neemias sem pasta de base.',
 9: 'Neemias 9 (oração de confissão) e Dn 9 (oração de Daniel); Ne 13,23-27 (mulheres estrangeiras) e Dt 7,1-4: Neemias e Daniel, SEM base nesta pasta; Dt 7: ver pesquisa/deuteronomio quando houver base.',
 10: 'Neemias 13,23-31 e Ml 2,10-16 (casamentos mistos) e Dt 7,1-4; Malaquias e Neemias, SEM base nesta pasta.',
}
for cap, txt in SEM.items():
    C.pista(cap, 'gregos-paralelos', txt)
    n += 1
C.pista(5, 'gregos-paralelos', 'Esdras A (apócrifo, «III Esdras»): 1 Esdr 2 ≈ Esd 1; 1 Esdr 5,7–9,55 ≈ Esd 2–10 e Ne 8; os três pajens e Zorobabel (1 Esdr 3–4) só existem no Esdras A: os gregos que os citam (a Synopsis, p. ex.) ficam como pista, não como base de Esd.')
C.gravar_extras('gregos-paralelos')
C.finalizar()
print(n, 'pistas')
