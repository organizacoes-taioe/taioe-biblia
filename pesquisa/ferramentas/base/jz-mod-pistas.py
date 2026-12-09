"""Pré-pesquisa de Juízes, grupo modernos: pistas por capítulo (Catecismo, Escrivá, liturgia, papas, Missal antigo).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/jz-mod-pistas.py baixar
    ... jz-mod-pistas.py            # grava juizes/<ccc>/base/_pistas-modernos.md, _ausentes-modernos.md e liturgia.md
    ... jz-mod-pistas.py --ver 6   # mostra na tela o que acharia para Jz 6

Só pistas (número, citação, link); Catecismo, papas e Escrivá têm direito autoral e não se copiam. A Suma de Tomás está em `jz-mod-suma.py`.
Cache (fora do git): pesquisa/cache/juizes/modernos/ — catecismo/ (CIC pt-PT do vatican.va), liturgia/ (tabelas de Felix Just: Lecionário de 1981 e Ofício
das Leituras), do/ (Divinum Officium: Missal e Breviário antigos), papas/ (documentos conferidos). Copiados de cache/josue/modernos; sem cópia, rodar «baixar»
(catecismo e liturgia; `do/` e `papas/` não se baixam por este script).
Escrivá: em `jz-mod-escriva.py` (índice bíblico e corpus).
"""
import datetime, importlib.util, os, re, sys, time, urllib.request, html

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _juizes_comum as C

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(C.CACHE, 'modernos')
CIC = os.path.join(CACHE, 'catecismo')
LIT = os.path.join(CACHE, 'liturgia')
CIC_URL = 'https://www.vatican.va/archive/cathechism_po/index_new/'
LECT_URL = 'https://catholic-resources.org/Lectionary/'
LECT = ['Index-Sundays.htm', 'Index-Weekdays.htm', '2002USL-Sanctoral.htm', '2002USL-Masses-Commons.htm',
        '2002USL-Masses-Rituals.htm', '2002USL-Masses-Various.htm', '2002USL-Masses-Votives.htm']
LOH_URL = 'https://catholic-resources.org/LoH/OfficeOfReadings-Biblical-Index.html'
UA = {'User-Agent': 'Mozilla/5.0 (pesquisa Biblia Taioe)'}
G = 'modernos'


def _modulo(nome):
    spec = importlib.util.spec_from_file_location(nome.replace('-', '_'), os.path.join(HERE, nome + '.py'))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


MC = _modulo('mod-catecismo')
ML = _modulo('mod-liturgia')
MC.CACHE = CIC


def _nomes_do_genesis():
    """Reaproveita DIA, ANO_FER, NOMES, rotulo() do gen-modernos-pistas.py (rótulos das tabelas em português)."""
    g = _modulo('gen-modernos-pistas')
    return g


GEN = _nomes_do_genesis()
rotulo = GEN.rotulo


def baixar():
    MC.baixar()
    os.makedirs(LIT, exist_ok=True)
    for nome, url in [(n, LECT_URL + n) for n in LECT] + [('OfficeOfReadings-Biblical-Index.html', LOH_URL)]:
        p = os.path.join(LIT, nome)
        if os.path.exists(p) and os.path.getsize(p) > 2000:
            continue
        req = urllib.request.Request(url, headers=UA)
        dados = urllib.request.urlopen(req, timeout=60).read()
        if len(dados) < 2000:
            raise RuntimeError(f'{nome}: resposta curta')
        open(p, 'wb').write(dados)
        print('baixado', nome)
        time.sleep(1)


# ---------------------------------------------------------------- Catecismo
def _caps_de(corpo):
    out = []
    corpo = corpo.replace('‑', '-')
    for parte in corpo.split(';'):
        p = parte.strip(' .,')
        if not p:
            continue
        m = re.match(r'^(\d{1,2})\s*,\s*([\dabc]+(?:\s*[-–]\s*[\dabc]+)?)\s*[-–]\s*(\d{1,2})\s*,\s*([\dabc]+)$', p)
        if m:
            a, b = int(m.group(1)), int(m.group(3))
            if 1 <= a <= b <= 21:
                out.append((list(range(a, b + 1)), f'{a},{m.group(2)}–{b},{m.group(4)}'))
            continue
        m = re.match(r'^(\d{1,2})\s*,\s*(.+)$', p)
        if m:
            c = int(m.group(1))
            if 1 <= c <= 21:
                out.append(([c], f'{c},' + re.sub(r'\s+', '', m.group(2)).replace('–', '-')))
            continue
        m = re.match(r'^(\d{1,2})(?:\s*[-–]\s*(\d{1,2}))?$', p)
        if m:
            a = int(m.group(1))
            b = int(m.group(2)) if m.group(2) else a
            if 1 <= a <= b <= 21:
                out.append((list(range(a, b + 1)), f'{a}' if a == b else f'{a}–{b}'))
    return out


RE_JS = re.compile(r'\b(?:Jz|Jud|Judg)\b\.?\s*((?:[\s\d,;.\-–‑]|(?<=\d)[abc](?![A-Za-zÀ-ÿ]))+)')


def refs_jz(txt):
    res = []
    for m in RE_JS.finditer(txt):
        corpo = m.group(1)
        if re.match(r'\s*[A-Za-zÀ-ÿ]', txt[m.end():]):
            corpo = re.sub(r'[;,]\s*[1-3]\s*$', '', corpo)
        res.extend(_caps_de(corpo))
    return res


def catecismo():
    """({cap: {par: {...}}}, {par: arquivo} dos parágrafos que só citam o nome «Josué»)"""
    out, nomes = {}, {}
    for f in sorted(os.listdir(CIC)):
        if not f.endswith('_po.html') or f.startswith('prima'):
            continue
        t = MC.limpa(open(os.path.join(CIC, f), 'rb').read())
        linhas = [re.sub(r'\s+', ' ', l).strip() for l in t.split('\n') if l.strip()]
        ini = None
        for i, l in enumerate(linhas[:-1]):
            if re.match(r'^1(?:\.\s?|\s)(?!\d)', l) and re.match(r'^2(?:\.\s?|\s)(?!\d)', linhas[i + 1]):
                ini = i
        if ini is None:
            continue
        notas = {}
        for l in linhas[ini:]:
            m = re.match(r'^(\d{1,3})\.?\s*(.*)', l)
            if m and m.group(2):
                notas.setdefault(int(m.group(1)), m.group(2))
        par, chamada, textos = None, {}, {}
        for l in linhas[:ini]:
            m = re.match(r'^(\d{1,4})\.\s', l)
            if m and 1 <= int(m.group(1)) <= 2865:
                par = int(m.group(1))
            if par is None:
                continue
            for c in re.finditer(r'\((\d{1,3})\)', l):
                chamada.setdefault(int(c.group(1)), par)
            textos[par] = textos.get(par, '') + ' ' + l

        def anota(caps_txt, p, via):
            for caps, txt in caps_txt:
                for c in caps:
                    d = out.setdefault(c, {}).setdefault(p, {'vs': [], 'via': set(), 'arquivo': f})
                    if f'Jz {txt}' not in d['vs']:
                        d['vs'].append(f'Jz {txt}')
                    d['via'].add(via)
        for n, txt in notas.items():
            p = chamada.get(n)
            if p is not None:
                anota(refs_jz(txt), p, f'nota {n}')
        for p, l in textos.items():
            anota(refs_jz(re.sub(r'\(\d{1,3}\)', '', l)), p, 'texto')
            if re.search(r'Juízes', l):
                nomes[p] = f
    return out, nomes


def url_cic(f):
    return CIC_URL + f.replace('prologo_', 'prologo%20')


# ---------------------------------------------------------------- Lecionário
VERSO = r'[\dab:,;\s\-–—]'
RE_LECT = re.compile(r'Judg\s+(\d+:' + VERSO + r'*?)(?=\s+\d+\)|\s+or\s+[A-Z]|\s*$|[^\dab:,;\s\-–—])')


def br(ref):
    r = re.sub(r'\s+\d+,?$', '', re.sub(r'\s+', ' ', ref).strip(' ,;')).strip(' ,;')
    r = r.replace(', ', '.').replace(':', ',').replace('—', '–').replace(' or ', ' ou ')
    return 'Jz ' + r


def caps_lect(ref):
    cs = set()
    for parte in ref.split(';'):
        for a, b in re.findall(r'(\d+):[\dab,\s\-]*?(?:[—–]\s*(\d+):)?', parte):
            a = int(a)
            cs.update(range(a, (int(b) if b else a) + 1))
    return sorted(c for c in cs if 1 <= c <= 21)


def lecionario():
    out, vistos = {}, set()

    def poe(caps, lab, num, ano, ref):
        for c in caps:
            k = (c, num, ref, lab)
            if k in vistos:
                continue
            vistos.add(k)
            out.setdefault(c, []).append((lab, num, ano, ref))
    for nome in LECT:
        p = os.path.join(LIT, nome)
        if not os.path.exists(p):
            print('  falta', nome, '(rodar «baixar»)')
            continue
        tb = ML.Tabelas()
        tb.feed(open(p, encoding='utf-8', errors='replace').read())
        for r in tb.rows:
            r = [re.sub(r'\s+', ' ', c).strip() for c in r]
            if nome == 'Index-Sundays.htm':
                if len(r) >= 3 and r[0].startswith('Judg '):
                    num, _, anos = r[1].partition('-')
                    ano = '' if not anos else ('anos A, B e C' if anos == 'ABC' else f'ano {anos}')
                    ref = r[0][5:]
                    poe(caps_lect(ref), trad(rotulo(r[2])), num, ano, br(ref))
            elif nome == 'Index-Weekdays.htm':
                if len(r) >= 4 and r[0].startswith('Judg '):
                    ref = r[0][5:]
                    poe(caps_lect(ref), trad(rotulo(r[1])), r[3], GEN.ANO_FER.get(r[2], r[2]), br(ref))
            elif nome == '2002USL-Sanctoral.htm':
                if len(r) >= 6:
                    for cel in r[4:]:
                        for m in RE_LECT.finditer(cel):
                            poe(caps_lect(m.group(1)), trad(rotulo(r[2])), r[0], '', br(m.group(1)))
            else:
                if len(r) < 2:
                    continue
                for cel in r[1:]:
                    for m in RE_LECT.finditer(cel):
                        antes = cel[:m.start()]
                        nums = re.findall(r'(\d{3}[A-E]?):', antes)
                        num = nums[-1] if nums else (re.match(r'\D*(\d{3}[A-E]?)', r[0]) or [None, ''])[1]
                        poe(caps_lect(m.group(1)), trad(rotulo(r[0])), num, '', br(m.group(1)))
    return out


def ofício():
    """Ofício das Leituras (Liturgia das Horas, 1971): {cap: [(dia, volume.página, ref)]}"""
    out = {}
    tb = ML.Tabelas()
    tb.feed(open(os.path.join(LIT, 'OfficeOfReadings-Biblical-Index.html'), encoding='utf-8', errors='replace').read())
    for r in tb.rows:
        if len(r) >= 3 and r[0].startswith('Judg '):
            ref = r[0][5:]
            m = re.match(r'(\d+)(?:th|st|nd|rd) Week in Ord\. Time, (\w+)', r[1])
            dia = (f'{DIAS[m.group(2)]} da {m.group(1)}ª semana do Tempo Comum' if m and m.group(2) in DIAS else trad(r[1]))
            for c in caps_lect(ref.replace(';', ';')):
                out.setdefault(c, []).append((dia, r[2], br(ref)))
    return out


DIAS = {'Monday': 'segunda-feira', 'Tuesday': 'terça-feira', 'Wednesday': 'quarta-feira', 'Thursday': 'quinta-feira',
        'Friday': 'sexta-feira', 'Saturday': 'sábado', 'Sunday': 'domingo'}

# ---------------------------------------------------------------- rótulos em português
TRAD = {
    'Easter Vigil (3rd Reading)': 'Vigília Pascal (3ª leitura)',
    'Easter Vigil (3rd Response - note 4)': 'Vigília Pascal (salmo responsorial da 3ª leitura)',
    'Holy Thursday: Mass of the Lord’s Supper': 'Quinta-feira Santa, Missa da Ceia do Senhor',
    'Pentecost Sunday: Vigil Mass (Option 2)': 'Vigília de Pentecostes (opção 2)',
    'Sunday after Pentecost: Holy Trinity': 'Santíssima Trindade',
    'Oct 2: Holy Guardian Angels': 'Santos Anjos da Guarda (2 de outubro)',
    'The Holy Guardian Angels': 'Santos Anjos da Guarda (2 de outubro)',
    '983-988: The Most Holy Name of Jesus': 'Missa votiva do Santíssimo Nome de Jesus',
    '969-975: The Mystery of the Holy Cross': 'Missa votiva do Mistério da Santa Cruz',
    '989-994: The Most Precious Blood of our Lord Jesus Christ': 'Missa votiva do Preciosíssimo Sangue',
    '995-1000: The Most Sacred Heart of Jesus': 'Missa votiva do Sagrado Coração',
    '719-724: Common of Pastors': 'Comum dos Pastores',
    '756-760: 2. Conferral of Infant Baptism': 'Rito do Batismo de crianças',
    '746: Second Scrutiny': 'Segundo escrutínio (RICA)',
    'Lent, Week 3, opt. Mass': 'Missa opcional da 3ª semana da Quaresma',
    'Thursday after Ash Wednesday': 'quinta-feira depois das Cinzas',
    'Friday after Ash Wednesday': 'sexta-feira depois das Cinzas',
    'Saturday after Ash Wednesday': 'sábado depois das Cinzas',
    'Dec. 28: Holy Innocents, Martyrs': '28 de dezembro, Santos Inocentes',
    'Feb. 2: Presentation of the Lord': '2 de fevereiro, Apresentação do Senhor',
    'Easter Sunday, 1st Reading': 'Domingo da Páscoa, 1ª leitura',
    'Thursday after Trinity Sunday: Corpus Christi': 'Corpus Christi (quinta-feira depois da Trindade)',
}
SEM = {'Mon': 'segunda-feira', 'Tues': 'terça-feira', 'Wed': 'quarta-feira', 'Thurs': 'quinta-feira', 'Fri': 'sexta-feira', 'Sat': 'sábado'}
SEM2 = {'Monday': 'segunda-feira', 'Tuesday': 'terça-feira', 'Wednesday': 'quarta-feira', 'Thursday': 'quinta-feira',
        'Friday': 'sexta-feira', 'Saturday': 'sábado'}


def trad(lab):
    lab = lab.replace(' [rótulo da tabela, em inglês]', '')
    if lab in TRAD:
        return TRAD[lab]
    m = re.match(r'Ord\. Time, Week (\d+), (\w+) \(resp\. - note 2\)$', lab)
    if m:
        return f'{SEM[m.group(2)]} da {m.group(1)}ª semana do Tempo Comum (salmo responsorial)'
    m = re.match(r'(\d)(?:st|nd|rd|th) Sunday of Lent$', lab)
    if m:
        return f'{m.group(1)}º domingo da Quaresma'
    m = re.match(r'(\d)(?:st|nd|rd|th) Week of Lent, (\w+)$', lab)
    if m:
        return f'{SEM2[m.group(2)]} da {m.group(1)}ª semana da Quaresma'
    return lab


# ---------------------------------------------------------------- Palavra do Dia (Vatican News): datas conferidas na rodada de 2026-12
VN = 'https://www.vaticannews.va/pt/palavra-do-dia/{}.html'
DOM = {}  # (rótulo, ano) -> data da leitura na Missa (Palavra do Dia, Vatican News): a conferir à mão para Juízes


def data_vn(lab, ano):
    return DOM.get((lab, ano))


# ---------------------------------------------------------------- Missal antigo e Breviário (Divinum Officium; cache de Josué, `do/`)
DO = 'https://github.com/DivinumOfficium/divinum-officium/blob/master/web/www/'
DO_MENCOES = {}
DO_NOTA = ('Missal e Breviário antigos (Divinum Officium, `missa/Latin` e `horas/Latin`, varridos por «Judic»/«Iudic» e pelos nomes Samson, Gedeon, Jephte, Debbora, Jahel, Sisara, Abimelech): '
           'nenhuma leitura de Juízes na Missa nem no texto digital do Breviário (as lições de Matinas de Juízes, no Breviário de Pio V, não estão nessa edição digital: conferir no impresso). '
           'O único achado é Pent03-2 (1 Sm 12,11: «Jerobaal, Badan e Jefté»), que é de Samuel; «Jud» das rubricas é a Epístola de Judas.')

# ---------------------------------------------------------------- Papas e Concílio (vatican.va, pt; conferidos por script em 2026-12 no cache papas/)
VA = 'https://www.vatican.va/content/'
PAPAS = {
    3: [f'Francisco, Evangelii gaudium § 187 («Os filhos de Israel clamaram… o Senhor enviou-lhes um salvador», Jz 3,15: o clamor do pobre) — {VA}francesco/pt/apost_exhortations/documents/papa-francesco_esortazione-ap_20131124_evangelii-gaudium.html',
        f'Leão XIV, Dilexi te § 8 (o clamor dos pobres: «o Senhor enviou-lhes um salvador», Jz 3,15) — {VA}leo-xiv/pt/apost_exhortations/documents/20251004-dilexi-te.html'],
    6: [f'Francisco, Gaudete et exsultate § 3 (Gedeão entre as testemunhas de Hb 11, a «nuvem de testemunhas», cf. Hb 11,32; sem citar Jz) — {VA}francesco/pt/apost_exhortations/documents/papa-francesco_esortazione-ap_20180319_gaudete-et-exsultate.html'],
}
PAPAS_NOTA = ('Papas e Concílio (vatican.va, pt): varridos por «Jz»/«Juízes»/Sansão/Gedeão/Débora/Jefté/Jael os documentos do cache papas/ (Deus caritas est, Verbum Domini, Sacramentum caritatis, Tertio millennio adveniente, '
              'Veritatis splendor, Evangelium vitae, Centesimus annus, Novo millennio ineunte, Evangelii gaudium, Laudato si’, Fratelli tutti, Gaudete et exsultate, Misericordiae vultus, Amoris laetitia, Dilexi te '
              'e Lumen gentium, Dei Verbum, Gaudium et spes, Sacrosanctum concilium, Presbyterorum ordinis): só os dois achados acima citam Juízes (Jz 3,15). '
              'Não varridos: audiências, Angelus e homilias (a busca interna do vatican.va não funciona por script); encíclicas anteriores a 1960 sem página em português. '
              'Sem outros candidatos localizados; nada de memória entra como texto.')

SANTOS_NOTA = ('Santo Tomás de Aquino: a *Suma* inteira (83 páginas do Corpus Thomisticum) varrida por «Judic. N» e pelos nomes em `jz-mod-suma.py`: peças que citam Juízes cortadas por capítulo (`tomas-suma-pecas-que-citam-juizes.md`), '
               'as pistas por nome em `_pistas-modernos-suma.md`. Boaventura, Francisco de Sales, Newman, Afonso, Bossuet, Belarmino: sem passagem localizada com endereço '
               '(não há índice bíblico online confiável); nada fabricado. A CONFERIR (de memória, sem endereço): Afonso de Ligório, *Le glorie di Maria* e Bossuet, sermões marianos, aplicam Jael e Débora a Maria; Newman e Bossuet, Sansão e Gedeão como figuras de Cristo.')


# ---------------------------------------------------------------- Escrivá (índice bíblico pesquisa/fontes/escriva-indice.md)
ESCRIVA = os.path.join(C.RAIZ, 'fontes', 'escriva-indice.md')


def escriva():
    out, cap, em = {}, None, False
    for l in open(ESCRIVA, encoding='utf-8'):
        if l.startswith('## '):
            em = l.strip() == '## Juízes'
        elif em and l.startswith('### Juízes '):
            cap = int(l.split()[-1])
        elif em and cap and l.startswith('- '):
            out.setdefault(cap, []).append(l[2:].strip())
    return out


# ---------------------------------------------------------------- saída
def montar(cap, cic, lect, loh, esc):
    for p in sorted(cic.get(cap, {})):
        d = cic[cap][p]
        via = ', '.join(sorted(d['via']))
        C.pista(cap, G, f"Catecismo § {p}: {'; '.join(d['vs'])} ({via}) — {url_cic(d['arquivo'])}")
    for l in esc.get(cap, []):
        C.pista(cap, G, f'São Josemaria Escrivá, Jz {cap},{l} (índice bíblico do escriva.org; direito autoral: só a pista)')
    for l in DO_MENCOES.get(cap, []):
        C.pista(cap, G, l)
    for l in PAPAS.get(cap, []):
        C.pista(cap, G, l)
    ls = lect.get(cap, [])
    hs = loh.get(cap, [])
    if ls or hs:
        L = []
        for lab, num, ano, ref in sorted(ls, key=lambda x: (int(re.sub(r'\D', '', x[1]) or 9999), x[0])):
            extra = ', '.join(x for x in (ano, f'Lecionário {num}' if num else '') if x)
            d = data_vn(lab, ano)
            L.append(f'- Missa: {lab}' + (f' ({extra})' if extra else '') + f': {ref}' + (f' — leitura do dia: {VN.format(d)}' if d else ''))
        for dia, vp, ref in hs:
            L.append(f'- Ofício das Leituras (Liturgia das Horas, 1971), {dia}: {ref} (vol. e página da edição inglesa {vp})')
        corpo = '\n'.join(L) + ('\n\nTabelas de Felix Just (catholic-resources.org): Lecionário de 1981 e `LoH/OfficeOfReadings-Biblical-Index.html`; '
                                'os links da Palavra do Dia são só para ler o texto do dia (a tradução da CNBB tem direito: não copiar). '
                                'Conferir o lecionário e a Liturgia das Horas do Brasil.\n')
        C.gravar(cap, 'liturgia', f'Liturgia: onde Jz {cap} é lido (Missa e Ofício das Leituras)',
                 {'Autor': 'Liturgia da Igreja', 'Obra': 'Lecionário da Missa (1981) e Liturgia das Horas (Ofício das Leituras)',
                  'Passagem': f'Jz {cap}', 'Edição': 'tabelas de Felix Just, S.J.',
                  'Fonte': 'https://catholic-resources.org/Lectionary/ e https://catholic-resources.org/LoH/OfficeOfReadings-Biblical-Index.html',
                  'Cobre': f'Jz {cap}', 'Oriental': 'não', 'Língua': 'pt (rótulos traduzidos do inglês)'}, corpo,
                 uso='só pista (locais de leitura)')
    return len(cic.get(cap, {})), len(ls), len(hs), len(esc.get(cap, []))


def main():
    a = sys.argv[1:]
    if a[:1] == ['baixar']:
        baixar()
        return
    ver = a[:1] == ['--ver']
    cic, _ = catecismo()
    lect, loh, esc = lecionario(), ofício(), {}  # Escrivá: lv-mod-escriva.py
    caps = [int(a[1])] if ver else C.CAPS
    tot = [0, 0, 0, 0]
    for cap in caps:
        n = montar(cap, cic, lect, loh, esc)
        tot = [x + y for x, y in zip(tot, n)]
    if ver:
        for k, v in C._extras.items():
            print(k, *v, sep='\n  ')
        return
    C.ausente(1, G, DO_NOTA)
    C.pista(1, G, PAPAS_NOTA)
    C.pista(1, G, SANTOS_NOTA)
    C.gravar_extras(G)
    C.finalizar()
    print('Catecismo/Missa/Ofício/Suma (capítulo×item):', tot)


if __name__ == '__main__':
    main()
