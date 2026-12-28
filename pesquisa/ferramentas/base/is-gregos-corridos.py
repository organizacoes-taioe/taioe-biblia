"""Comentários corridos gregos de Isaías já no cache: Eusébio, Cirilo, Teodoreto (cortados pelos lemas da LXX),
pseudo-Basílio (1–16) e Crisóstomo (1–8) (cortados pela numeração cap.seção do texto).
Uso (da raiz do repositório): python3 -I -X utf8 pesquisa/ferramentas/base/is-gregos-corridos.py [euseb|cir|teod|bas|crisx]"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _isaias_comum as C
G = importlib.import_module('is-gregos-comum')
EU = 'edição moderna: citação curta'

OBRAS = {
    'euseb': ('esdras/euseb-Commentarius-in-Isaiam.pdf.txt', 'eusebio-in-isaiam', 'Eusébio de Cesareia',
              'Eusébio de Cesareia (c. 260–339)', 'Commentarius in Isaiam',
              f'J. Ziegler, GCS Eusebius IX, 1975 (texto digital de khazarzar) — {EU}; cf. PG 24, 89–526',
              G.fonte('Eusebius Caesariensis_PG 19-24', 'Commentarius in Isaiam.pdf'), None),
    'cir': ('esdras/cir-Commentarius-in-Isaiam-prophetam.pdf.txt', 'cirilo-in-isaiam', 'São Cirilo de Alexandria',
            'São Cirilo de Alexandria (c. 376–444)', 'Commentarius in Isaiam prophetam', 'PG 70',
            G.fonte('Cyril of Alexandria_PG 68-77', 'Commentarius in Isaiam prophetam.pdf'), 70),
    'teod': ('tobias/teodoreto-Commentaria-in-Isaiam.pdf.txt', 'teodoreto-in-isaiam', 'Teodoreto de Cirro',
             'Teodoreto de Cirro (c. 393–c. 458)', 'Commentaria in Isaiam',
             f'texto digital de khazarzar, com os fólios do códice (ed. A. Möhle, 1932; cf. SC 276, 295, 315) — {EU}',
             G.fonte('Theodoretus of Cyrrhus_PG 80-84', 'Commentaria in Isaiam.pdf'), None),
}
MARC = {
    'bas': ('tobias/bas-Enarratio-in-prophetam-Isaiam.pdf.txt', 'pseudo-basilio-in-isaiam', 'Pseudo-Basílio (In Isaiam)',
            'Pseudo-Basílio de Cesareia (séc. IV?; atribuído a São Basílio)', 'Enarratio in prophetam Isaiam', 'PG 30, 117–668',
            G.fonte('Basilius Caesariensis_PG 29-32', 'Enarratio in prophetam Isaiam.pdf'), 16),
    'crisx': ('esdras/crisx-In-Isaiam.pdf.txt', 'crisostomo-in-isaiam', 'São João Crisóstomo',
              'São João Crisóstomo (c. 349–407)', 'Commentarius in Isaiam (caps. 1–8,10)', 'PG 56, 11–94',
              G.fonte('John Chrysostom_PG 47-64', 'In Isaiam.pdf'), 8),
}


# começos conferidos pelo conteúdo (o 1º lema achado por script era posterior ao v. 2)
MANUAL = {
    'euseb': {8: 'Συντελέσας ὁ λόγος τὰ γενησόμενα ἐν ταῖς καταλεχθείσαις', 37: 'Τῆς ἱστορίας διὰ τὸ σαφὲς μηδεμιᾶς'},
    'teod': {7: 'Ἀλλ\' ὁ μὲν Ἰωάθαμ εὐσεβείας τρόφιμος', 20: 'Τούτοις ἔτι συνάπτει ὁ προφήτης ὡς στρατηγοῦ',
             37: 'Ταὐτὸ δὲ τοῦτο καὶ ὁ πάντα ἄριστος', 38: 'Ὁ δὲ Ἐζεκίας κατὰ τοῦτον τὸν καιρὸν'},
}
CONFERIDOS = {'euseb': {7, 8, 10, 16, 20, 36, 37, 65}, 'teod': {7, 20, 37, 38}}


def gravar(cap, arq, titulo, autor, obra, ed, font, cobre, passagem, corpo, nota):
    C.gravar(cap, arq, f'{titulo}, {obra.split(" (")[0]}', G.campos(autor, obra, passagem, ed, font, cobre), corpo, nota)


def corrido(k):
    rel, arq, tit, autor, obra, ed, font, vol = OBRAS[k]
    t = '\n'.join(G.do_cache(rel))
    segs, extra = G.cortar_corrido(t, MANUAL.get(k), r'(?<![\d.])[12]\.\d{1,3}(?=\s)' if k == 'euseb' else None)
    prob = []
    b64 = G.borda64(segs)
    for c, (seg, v) in sorted(segs.items()):
        e = ed
        if vol:
            cs = G.colunas(seg, t, vol)
            if cs:
                e = f'{ed}, ~col. {cs}'
        nota = 'Corte por script nos lemas da LXX (fronteiras aproximadas; o trecho começa na frase ou na seção do primeiro lema achado).'
        if v > 2 and c not in CONFERIDOS.get(k, ()):
            nota += f' Primeiro lema achado: v. {v}; o começo do capítulo pode estar no arquivo anterior.'
            prob.append(f'{c} começa no v. {v}')
        if c in CONFERIDOS.get(k, ()):
            nota += ' Começo do capítulo conferido pelo conteúdo.'
            if (k, c) == ('euseb', 16):
                nota += ' Não há comentário separado a 16,1–3: o texto passa de 15,9 a 16,4.'
        if c == 63 and b64:
            nota += ' ' + G.NOTA_63
        if c == 64 and b64:
            nota += ' ' + G.NOTA_64
        if c == 8 and extra:
            nota += ' ' + G.NOTA_8
        if c == 9 and extra:
            nota += ' Abre com o comentário ao v. 8,23 (= Vulgata 9,1), que também está no cap. 8.'
            seg = extra + '\n\n[fim do comentário a 8,23]\n\n' + seg
        cobre = 'o capítulo inteiro'
        if k == 'cir' and c in (53, 55):
            cobre = 'incompleto (lacuna do texto digital: PG 70, 1177–1232)'
            nota += ' O PDF salta da col. 1176 para a 1233: falta o fim do cap. 53, o cap. 54 e 55,1–9.'
        gravar(c, arq, tit, autor, obra, e, font, cobre, f'Is {c}', seg, nota)
    faltam = [c for c in C.CAPS if c not in segs]
    if faltam:
        prob.append(f'sem lema (não separados): {G.faixa(faltam)}')
    C.finalizar()
    if k == 'cir':
        for c in (53, 54, 55):
            C.pista(c, 'gregos-cirilo', 'São Cirilo de Alexandria, In Isaiam, PG 70, 1177–1232 (fim de 53, todo o 54, 55,1–9): falta no PDF do khazarzar; a buscar no volume da PG 70 (archive.org).')
        C.gravar_extras('gregos-cirilo')
        prob.append('lacuna do PDF: PG 70, 1177–1232 (53 fim, 54, 55,1–9)')
    G.registrar(f'is-gregos-corridos.py {k}', f'{tit}, {obra}', list(segs), len(segs), '; '.join(prob))
    print(k, len(segs), prob)


def marcado(k):
    rel, arq, tit, autor, obra, ed, font, ultimo = MARC[k]
    linhas = G.do_cache(rel)
    t = '\n'.join(linhas)
    ini = {}
    for m in re.finditer(r'(?<![\d.])(\d{1,2})\.(\d{1,3}) ?(?=\D)', t):
        c = int(m.group(1))
        if c <= ultimo and c not in ini and (not ini or c == max(ini) + 1):
            ini[c] = m.start()
    ordem = sorted(ini)
    ini[ordem[0]] = 0
    for n, c in enumerate(ordem):
        seg = t[ini[c]:ini[ordem[n + 1]] if n + 1 < len(ordem) else len(t)].strip()
        nota = 'Corte pela numeração capítulo.seção do próprio texto.' + (' O proêmio vai no cap. 1.' if c == 1 else '')
        if k == 'bas':
            nota += ' Autoria de São Basílio contestada.'
        cobre = 'o capítulo inteiro'
        if k == 'crisx' and c == 8:
            cobre = 'vv. 1–10 (o grego conservado acaba em 8,10)'
        gravar(c, arq, tit, autor, obra, ed, font, cobre, f'Is {c}', seg, nota)
    C.finalizar()
    G.registrar(f'is-gregos-corridos.py {k}', f'{tit}, {obra}', ordem, len(ordem), '')
    print(k, ordem)


for k in sys.argv[1:] or ['euseb', 'cir', 'teod', 'bas', 'crisx']:
    (corrido if k in OBRAS else marcado)(k)
