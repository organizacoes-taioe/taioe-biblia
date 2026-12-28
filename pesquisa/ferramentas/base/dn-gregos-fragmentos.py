"""Peças menores gregas de Daniel: Cirilo de Alexandria (fragmentos), Eusébio (fragmentos e Demonstratio VIII,2), Júlio Africano e
Orígenes (as cartas sobre Susana), Cirilo de Jerusalém (Catequese 15) e as sinopses pseudo-Atanásio e pseudo-Crisóstomo.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/dn-gregos-fragmentos.py"""
import importlib, os, re, sys, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _daniel_comum as C
G = importlib.import_module('dn-gregos-comum')
U = lambda s: unicodedata.normalize('NFC', s)


def linhas(rel, a=0, b=None):
    return U('\n'.join(G.do_cache(rel)))


def bruto(rel, a, b):
    L = C.ler(os.path.join(C.RAIZ, 'cache', rel)).split('\n')[a - 1:b - 1]
    return '\n'.join(l.replace('\f', '') for l in L if l.strip() and not l.strip().startswith(G.RODAPE) and not re.fullmatch(r'\s*\d{1,4}\s*', l))


def achar(rel, rx, de=1):
    L = C.ler(os.path.join(C.RAIZ, 'cache', rel)).split('\n')
    return next(i + 1 for i in range(de - 1, len(L)) if re.search(rx, L[i]))


feitos = []


def g(c, arq, tit, autor, obra, passagem, ed, fonte, cobre, corpo, nota=None):
    C.gravar(c, arq, tit, G.campos(autor, obra, passagem, ed, fonte, cobre), corpo, nota)
    feitos.append((c, arq))


F = G.fonte
g(7, 'cirilo-fragmenta-in-danielem', 'São Cirilo de Alexandria, Fragmenta in Danielem', 'São Cirilo de Alexandria (c. 376–444; fragmentos de catenas)',
  'Fragmenta in Danielem', 'Dn 7,10.13', 'PG 70, 1461–1462 (conferir)', F('Cyril of Alexandria_PG 68-77', 'Fragmenta in Danielem.pdf'), 'tudo o que há no texto digital',
  linhas('esd6-10/gregos/cyr-Fragmenta-in-Danielem.pdf.txt'))
t = linhas('esdras/euseb-Fragmenta-in-Danielem.pdf.txt')
cortes = [(3, U('βʹ. Εὐσεβίου')), (7, U('γʹ. Ὡσεὶ')), (9, t[t.index(U('Ἐξολοθρευθήσεται')) - 6:][:12])]
pos = [(t.index(a), c) for c, a in cortes]
for k, (a, c) in enumerate(pos):
    g(c, 'eusebio-fragmenta-in-danielem', 'Eusébio de Cesareia, Fragmenta in Danielem', 'Eusébio de Cesareia (c. 260–339)', 'Fragmenta in Danielem', f'Dn {c}',
      'PG 24, 525–528 ss.', F('Eusebius of Caesarea_PG 19-24', 'Fragmenta in Danielem.pdf') + ' (pasta a conferir)', 'os fragmentos sobre o capítulo',
      t[a:pos[k + 1][0] if k + 1 < len(pos) else len(t)].strip(), 'Cortado pelos lemas.')
rel = 'esdras/euseb-Demonstratio-evangelica.pdf.txt'
a, b = achar(rel, r'8\.2\.1\b'), achar(rel, r'8\.3\.1\b')
g(9, 'eusebio-demonstratio-evangelica', 'Eusébio de Cesareia, Demonstratio evangelica VIII, 2 (as setenta semanas)', 'Eusébio de Cesareia (c. 260–339)',
  'Demonstratio evangelica VIII, 2', 'Dn 9,22-27', 'GCS 23; PG 22 (conferir)', F('Eusebius of Caesarea_PG 19-24', 'Demonstratio evangelica.pdf') + ' (pasta a conferir)',
  'o capítulo 2 do livro VIII inteiro (traz Júlio Africano sobre as semanas, se o cita)', bruto(rel, a, b), 'Do «8.2.1» até antes do «8.3.1».')
g(13, 'julio-africano-epistula-ad-origenem', 'Júlio Africano, Carta a Orígenes (sobre a história de Susana)', 'Sexto Júlio Africano (c. 160–c. 240)',
  'Epistula ad Origenem', 'Dn 13 (e Bel, 14)', 'PG 11, 41–48', F('Julius Africanus_PG 10', 'Epistula ad Origenem.pdf'), 'a carta inteira',
  linhas('2macabeus/afr-Epistula-ad-Origenem.pdf.txt'))
for c in (13, 14):
    g(c, 'origenes-epistula-ad-africanum', 'Orígenes, Carta a Africano (sobre Susana e as adições a Daniel)', 'Orígenes (c. 185–c. 253)',
      'Epistula ad Africanum', 'Dn 13–14', 'PG 11, 47–86', F('Origenes_PG 11-17', 'Epistula ad Africanum.pdf') + ' (pasta a conferir)', 'a carta inteira',
      linhas('esdras/orig-Epistula-ad-Africanum.pdf.txt'), 'A carta trata das partes só gregas de Daniel (Susana, o cântico, Bel).')
rel = 'tobias/cirj-Catecheses-ad-illuminandos.pdf.txt'
a, b = achar(rel, r'(^| )15\.1 '), achar(rel, r'(^| )16\.1 ')
g(7, 'cirilo-jer-catechesis-15', 'São Cirilo de Jerusalém, Catequese 15 (a segunda vinda, sobre Dn 7)', 'São Cirilo de Jerusalém (c. 313–386)',
  'Catechesis XV ad illuminandos', 'Dn 7,9-14 ss.', 'PG 33, 869–916 (conferir)', F('Cyril of Jerusalem_PG 33', 'Catecheses ad illuminandos.pdf') + ' (pasta a conferir)',
  'a catequese inteira (a leitura é Dn 7,9 ss.)', bruto(rel, a, b), 'Começa na linha do «15.1»: o fim da 14 e a abertura podem sobrar nas pontas.')
rel = 'sabedoria/crys-synopsis.pdf.txt'
a = achar(rel, r'ανι\S+ +\S*ρημ')
b = achar(rel, r'Κελε\S+ λαβε', a)
g(1, 'ps-crisostomo-sinopse', 'Pseudo-Crisóstomo, Synopsis scripturae sacrae (Daniel)', 'Pseudo-Crisóstomo (séc. VI?)', 'Synopsis scripturae sacrae',
  'Dn 1–14 (resumo por assuntos)', 'PG 56 (colunas a conferir)', F('John Chrysostom_PG 47-64', 'Synopsis scripturae sacrae.pdf'), 'a seção de Daniel inteira',
  bruto(rel, a, b), 'Resumo do livro; não cortado por capítulo. A última linha pode trazer o título de Oseias.')
rel = 'cantico/ath-synopsis.pdf.txt'
a = achar(rel, r'κβ\S+ .ανι')
b = achar(rel, r'σθ\S+ρ\. ', a + 1)
g(1, 'ps-atanasio-sinopse', 'Pseudo-Atanásio, Synopsis scripturae sacrae (Daniel)', 'Pseudo-Atanásio (séc. V–VI?)', 'Synopsis scripturae sacrae',
  'Dn 1–14 (resumo do livro)', 'PG 28, 283–438', F('Athanasius the Great of Alexandria_ PG 25-28', 'Synopsis scripturae sacrae.pdf'), 'o resumo de Daniel',
  bruto(rel, a, b), 'Resumo geral do livro.')
C.pista(7, 'gregos-fragmentos', 'Pseudo-Crisóstomo, Visio Danielis (cache 2macabeus/crisy-Visio-Danielis): apocalipse bizantino, não comenta o texto; não cortado.')
C.pista(9, 'gregos-fragmentos', 'Júlio Africano, Cronografia, fragmento sobre as setenta semanas (PG 10, 80–82; em Eusébio, Eclogae propheticae III; dado de memória: conferir): não há texto no cache; não cortado.')
C.pista(1, 'gregos-fragmentos', 'Policrônio de Apameia, escólios a Daniel (A. Mai, Scriptorum veterum nova collectio I) e a catena de Amônio (PG 85; dados de memória: conferir): não há texto no cache.')
C.gravar_extras('gregos-fragmentos')
G.registrar('dn-gregos-fragmentos.py', 'Cirilo, Eusébio, Africano, Orígenes (carta), Cirilo Jer. cat. 15, sinopses', [c for c, _ in feitos], len(feitos))
print(len(feitos), [(c, a, os.path.getsize(os.path.join(C.pasta_base(c), a + '.md'))) for c, a in feitos])
