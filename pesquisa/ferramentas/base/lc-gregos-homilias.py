"""Homilias gregas sobre perícopes próprias de Lucas (khazarzar), cada uma no capítulo da perícope; mais os fragmentos de Eusébio e de
Damasceno. Downloads feitos por curl em cache/lucas/kh. Uso: python3 -I -X utf8 pesquisa/ferramentas/base/lc-gregos-homilias.py"""
import glob, importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _lucas_comum as C
G = importlib.import_module('lc-gregos-comum')
CA = os.path.join(C.RAIZ, 'cache')
KH = os.path.join(C.CACHE, 'kh')


def texto(n):
    p = os.path.join(KH, n + '.pdf.txt')
    if not os.path.exists(p):
        p = sorted(glob.glob(os.path.join(CA, '*', n + '.pdf.txt')))[0]
    return '\n'.join(G.limpar(C.ler(p))[1:])


CR = ('crisostomo', 'São João Crisóstomo', 'John Chrysostom_PG 47-64')
PSCR = ('ps-crisostomo', 'Atribuída a São João Crisóstomo (autenticidade duvidosa ou espúria)', 'John Chrysostom_PG 47-64')
AN = ('anfiloquio', 'Santo Anfilóquio de Icônio', 'Amphilochius Iconiensis_PG 39')
HE = ('hesiquio', 'São Hesíquio de Jerusalém', 'Hesychius_PG 93')
NI = ('gregorio-nissa', 'São Gregório de Nissa (a homilia da Anunciação é espúria)', 'Gregory of Nyssa_PG 44-46')
SE = ('severiano', 'Severiano de Gábala (transmitida entre as obras de Crisóstomo)', 'Severianus_PG 65')
DA = ('damasceno', 'São João Damasceno (atribuída)', 'John of Damascus_PG 94-96')
CJ = ('cirilo-jerusalem', 'Atribuída a São Cirilo de Jerusalém', 'Cyrillus Hierosolymitanus_PG 33')
# (arquivo, capítulo, autor, perícope, título)
H = [('cris-In-annuntiationem-beatae-virginis', 1, PSCR, '1,26-38', 'Sobre a Anunciação'),
     ('nissa-In-annuntiationem', 1, NI, '1,26-38', 'Sobre a Anunciação'),
     ('dam-annuntiationem', 1, DA, '1,26-38', 'Sobre a Anunciação'),
     ('hes-deipara-i', 1, HE, '1,26-56', 'Sobre Maria, Mãe de Deus, I'),
     ('hes-praecursoris', 1, HE, '1,5-25', 'Sobre a concepção do Precursor'),
     ('cris-De-nativitate-Joannis-Baptistae', 1, PSCR, '1,57-80', 'Sobre o nascimento do Batista'),
     ('cris-In-nativitatem-Joannis-Baptistae', 1, PSCR, '1,57-80', 'Sobre o nascimento do Batista (outra)'),
     ('cris-De-nativitate', 2, PSCR, '2,1-20', 'Sobre o Natal'),
     ('cris-Oratio-de-hypapante', 2, PSCR, '2,22-39', 'Sobre a Apresentação'),
     ('cris-De-occursu-domini', 2, PSCR, '2,22-39', 'Sobre a Apresentação e Simeão'),
     ('nissa-De-occursu', 2, NI, '2,22-39', 'De occursu Domini'),
     ('anf-In-occursum', 2, AN, '2,22-39', 'Sobre a Apresentação'),
     ('cirj-occursum', 2, CJ, '2,22-39', 'Sobre a Apresentação'),
     ('hes-Homilia-i-de-Hypapante', 2, HE, '2,22-39', 'Sobre a Apresentação, I'),
     ('hes-Homilia-ii-de-Hypapante', 2, HE, '2,22-39', 'Sobre a Apresentação, II'),
     ('anf-In-mulierem-peccatricem', 7, AN, '7,36-50', 'Sobre a pecadora e o fariseu'),
     ('cris-De-meretrice', 7, PSCR, '7,36-50', 'Sobre o fariseu e a pecadora'),
     ('cris-In-pharisaeum-et-meretricem', 7, PSCR, '7,36-50', 'Sobre o fariseu e a pecadora (outra)'),
     ('cris-In-meretricem-et-in-pharisaeum', 7, PSCR, '7,36-50', 'Sobre a pecadora e o fariseu (outra)'),
     ('cris-In-parabolam-Samaritani', 10, PSCR, '10,30-37', 'Sobre o bom samaritano'),
     ('cris-In-Martham-Mariam-et-Lazarum', 10, PSCR, '10,38-42 (conferir: pode tratar de Jo 11)', 'Sobre Marta, Maria e Lázaro'),
     ('cris-In-parabolam-de-filio-prodigo', 15, PSCR, '15,11-32', 'Sobre o filho pródigo'),
     ('cris1-De-Lazaro', 16, CR, '16,19-31', 'De Lazaro, homilias 1–7 (PG 48, 963–1054)'),
     ('cris1-De-Lazaro-et-divite', 16, PSCR, '16,19-31', 'Sobre Lázaro e o rico'),
     ('cris-De-pharisaeo', 18, PSCR, '18,9-14', 'Sobre o fariseu'),
     ('cris-In-publicanum-et-pharisaeum', 18, PSCR, '18,9-14', 'Sobre o publicano e o fariseu'),
     ('cris-In-Zacchaeum-publicanum', 19, PSCR, '19,1-10', 'Sobre Zaqueu'),
     ('anf-In-Zacchaeum', 19, AN, '19,1-10', 'Sobre Zaqueu'),
     ('sev-De-caeco-et-Zacchaeo', 19, SE, '18,35–19,10', 'Sobre o cego e Zaqueu'),
     ('cris-De-cruce-et-latrone-i', 23, CR, '23,39-43', 'De cruce et latrone, I'),
     ('cris-De-cruce-et-latrone', 23, PSCR, '23,39-43', 'Sobre a cruz e o ladrão'),
     ('cris-In-latronem', 23, PSCR, '23,39-43', 'Sobre o ladrão')]
AST = {1: 16, 2: 16, 3: 12, 13: 7}
caps, n_arq, prob = [], 0, []
usados = {}
for arq, c, (slug, autor, pasta), per, tit in H:
    try:
        t = texto(arq)
    except IndexError:
        prob.append(f'sem arquivo: {arq}')
        continue
    k = f'{slug}-' + re.sub(r'^(cris1?|nissa|dam|hes|anf|cirj|sev)-', '', arq).lower()
    pdf = re.sub(r'^(cris1?|nissa|dam|hes|anf|cirj|sev)-', '', arq).replace('-', ' ') + '.pdf'
    C.gravar(c, k, f'{autor.split(" (")[0]}, {tit}', G.campos(autor, tit, f'Lc {per}', 'PG (texto digitado do khazarzar)', G.kh(pasta, pdf), 'a homilia inteira'), t,
             'Atribuição ao capítulo pelo título (perícope).')
    caps.append(c)
    n_arq += 1
    usados.setdefault(c, []).append(k)
# Astério de Amaseia: homilias «n.t.1»
t = texto('ast-Homiliae')
ms = list(re.finditer(r'(?<![\d.])(\d{1,2})\.t\.1\s', t))
for i, m in enumerate(ms):
    n = int(m.group(1))
    if i == 0 or n in AST:
        for num, ini, fim in ([(1, 0, m.start())] if i == 0 and n != 1 else []) + ([(n, m.start(), ms[i + 1].start() if i + 1 < len(ms) else len(t))] if n in AST else []):
            c = AST[num]
            C.gravar(c, f'asterio-homilia-{num}', f'Santo Astério de Amaseia, Homilia {num}', G.campos('Santo Astério de Amaseia (c. 350–c. 410)', f'Homilia {num}', f'Lc {c}', 'PG 40; ed. Datema, texto digitado',
                     G.kh('Asterius Amasenus_PG 40', 'Homiliae.pdf'), 'a homilia inteira'), t[ini:fim].strip(), 'Edição moderna (Datema, 1970): citação curta.')
            caps.append(c)
            n_arq += 1
# Eusébio: fragmentos, cortados pelos lemas
t = texto('eus-Fragmenta-in-Lucam')
ini = G.cadeia_lemas(t, 1)
ini[1] = 0
o = sorted(ini, key=ini.get)
for n, c in enumerate(o):
    a = t.rfind('\n', 0, ini[c]) + 1
    b = t.rfind('\n', 0, ini[o[n + 1]]) + 1 if n + 1 < len(o) else len(t)
    if t[a:b].strip():
        d = G.dominante(c, t[a:b])
        if d not in (True, None):
            prob.append(f'eusébio {c}: mede mais {d[0]} ({d[1]}×{d[2]})')
        C.gravar(c, 'eusebio-fragmenta-in-lucam', 'Eusébio de Cesareia, Fragmenta in Lucam', G.campos('Eusébio de Cesareia (c. 260–339)', 'Commentarii in Lucam (fragmentos)', f'Lc {c}', 'PG 24, 529–606',
                 G.kh('Eusebius Caesariensis_PG 19-24', 'Fragmenta in Lucam.pdf'), 'os fragmentos do capítulo'), t[a:b].strip(), 'Corte pelos lemas, por script (aproximado).')
        caps.append(c)
        n_arq += 1
C.gravar(3, 'damasceno-fragmenta-in-lucam', 'São João Damasceno, Fragmenta in Lucam', G.campos('São João Damasceno (c. 675–749)', 'Fragmenta in Lucam', 'Lc 3,16', 'PG 95, 233',
         G.kh('John of Damascus_PG 94-96', 'Fragmenta in Lucam.pdf'), 'o fragmento'), texto('dam-Fragmenta-in-Lucam'))
for c, q in ((12, 'São Basílio, Homilia in illud «Destruam horrea mea» (PG 31, 261): não está na pasta de Basílio do khazarzar; não cortada.'),
             (1, 'São Romano, o Melodista (kontákia do Natal, da Anunciação etc.), Sofrônio, Germano e André de Creta: sem texto no cache nem pasta achada no khazarzar; não cortados.'),
             (6, 'Tito de Bostra, escólios sobre Lucas (Sickenberger, TU 21,1, 1901): archive.org bub_gb_SvEXAAAAYAAJ; OCR grego do Google, não cortado. Vale para o livro todo.'),
             (16, 'Crisóstomo «In Lazarum» i–iii e Anfilóquio/Hesíquio sobre Lázaro tratam de Jo 11 (Lázaro de Betânia): ficam para João.')):
    C.pista(c, 'gregos', q)
C.gravar_extras('gregos')
C.finalizar()
G.registrar('lc-gregos-homilias.py', 'Homilias gregas por perícope (Crisóstomo e atribuídas, Anfilóquio, Hesíquio, Nissa, Astério etc.), Eusébio, Damasceno', caps, n_arq, '; '.join(prob))
print(n_arq, prob, len(ms), [int(m.group(1)) for m in ms])
