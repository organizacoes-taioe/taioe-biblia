"""Pré-pesquisa do Êxodo, grupo modernos: pistas por capítulo (Catecismo, Escrivá, liturgia, papas, santos modernos).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/js-mod-pistas.py baixar
    ... js-mod-pistas.py gravar     # grava josue/<ccc>/base/_pistas-modernos.md, _ausentes-modernos.md e liturgia.md
    ... js-mod-pistas.py --ver 3    # mostra na tela o que acharia para Js 3

Só pistas (número, citação, link); Catecismo, papas e Escrivá têm direito autoral e não se copiam. Grupo: «modernos».
Cache (fora do git): pesquisa/cache/exodo/modernos/
  - catecismo/: CIC em português (vatican.va, 27 páginas ISO-8859-1), copiado do cache do Gênesis ou baixado por «baixar».
  - liturgia/: tabelas de Felix Just (catholic-resources.org: Lecionário de 1981 em Index-Sundays, Index-Weekdays,
    2002USL-Sanctoral, 2002USL-Masses-*, e LoH/OfficeOfReadings-Biblical-Index.html para o Ofício das Leituras).
  - do/: Divinum Officium (horas/Latin e missa/Latin: Tempora, Sancti, Commune, TemporaM, SanctiM), extraído do tar.gz
    do GitHub com `tar --wildcards` (17 MB; o tarball não é guardado). Verificado: «Josue» não é lido em nenhuma
    lição de Matinas do Breviário romano (nenhum «De libro Josue»), só citado de passagem (abaixo, DO_MENCOES).
  - papas/, santos/: páginas conferidas à mão (grep por Josu/Giosu/Rahab/Gerico).
Escrivá: nenhuma citação de Josué no corpus (cache/base/escriva: pontos.json, 4.546 pontos; citacoes.json sem livro «js»;
  busca por «Josué|Iosue|Ios|Jos» e «Jericó|Rahab» só acha o cego de Jericó, Lc 18). Registrado em _ausentes.
Armadilhas: as páginas do vatican.va usam entidades HTML (Josu&eacute;): grep por «Josu» e não por «Josué».
"""
import datetime, importlib.util, os, re, sys, time, urllib.request, html

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _exodo_comum as C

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
            if 1 <= a <= b <= 40:
                out.append((list(range(a, b + 1)), f'{a},{m.group(2)}–{b},{m.group(4)}'))
            continue
        m = re.match(r'^(\d{1,2})\s*,\s*(.+)$', p)
        if m:
            c = int(m.group(1))
            if 1 <= c <= 40:
                out.append(([c], f'{c},' + re.sub(r'\s+', '', m.group(2)).replace('–', '-')))
            continue
        m = re.match(r'^(\d{1,2})(?:\s*[-–]\s*(\d{1,2}))?$', p)
        if m:
            a = int(m.group(1))
            b = int(m.group(2)) if m.group(2) else a
            if 1 <= a <= b <= 40:
                out.append((list(range(a, b + 1)), f'{a}' if a == b else f'{a}–{b}'))
    return out


RE_JS = re.compile(r'\b(?:Ex|Êx)\b\.?\s*((?:[\s\d,;.\-–‑]|(?<=\d)[abc](?![A-Za-zÀ-ÿ]))+)')


def refs_js(txt):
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
                    if f'Êx {txt}' not in d['vs']:
                        d['vs'].append(f'Êx {txt}')
                    d['via'].add(via)
        for n, txt in notas.items():
            p = chamada.get(n)
            if p is not None:
                anota(refs_js(txt), p, f'nota {n}')
        for p, l in textos.items():
            anota(refs_js(re.sub(r'\(\d{1,3}\)', '', l)), p, 'texto')
            if re.search(r'Êxodo', l):
                nomes[p] = f
    return out, nomes


def url_cic(f):
    return CIC_URL + f.replace('prologo_', 'prologo%20')


# ---------------------------------------------------------------- Lecionário
VERSO = r'[\dab:,;\s\-–—]'
RE_LECT = re.compile(r'Exod\s+(\d+:' + VERSO + r'*?)(?=\s+\d+\)|\s+or\s+[A-Z]|\s*$|[^\dab:,;\s\-–—])')


def br(ref):
    r = re.sub(r'\s+\d+,?$', '', re.sub(r'\s+', ' ', ref).strip(' ,;')).strip(' ,;')
    r = r.replace(', ', '.').replace(':', ',').replace('—', '–').replace(' or ', ' ou ')
    return 'Êx ' + r


def caps_lect(ref):
    cs = set()
    for parte in ref.split(';'):
        for a, b in re.findall(r'(\d+):[\dab,\s\-]*?(?:[—–]\s*(\d+):)?', parte):
            a = int(a)
            cs.update(range(a, (int(b) if b else a) + 1))
    return sorted(c for c in cs if 1 <= c <= 40)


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
                if len(r) >= 3 and r[0].startswith('Exod '):
                    num, _, anos = r[1].partition('-')
                    ano = '' if not anos else ('anos A, B e C' if anos == 'ABC' else f'ano {anos}')
                    ref = r[0][5:]
                    poe(caps_lect(ref), trad(rotulo(r[2])), num, ano, br(ref))
            elif nome == 'Index-Weekdays.htm':
                if len(r) >= 4 and r[0].startswith('Exod '):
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
        if len(r) >= 3 and r[0].startswith('Exod '):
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
DOM = {  # (rótulo, ano) -> data em que o trecho foi lido na Missa
    ('3º domingo da Quaresma', 'ano A'): '2023/03/12', ('3º domingo da Quaresma', 'ano B'): '2024/03/03',
    ('3º domingo da Quaresma', 'ano C'): '2025/03/23', ('18º domingo do Tempo Comum', 'ano B'): '2024/08/04',
    ('29º domingo do Tempo Comum', 'ano C'): '2025/10/19', ('11º domingo do Tempo Comum', 'ano A'): '2023/06/18',
    ('30º domingo do Tempo Comum', 'ano A'): '2023/10/29', ('24º domingo do Tempo Comum', 'ano C'): '2022/09/11',
    ('Santíssima Trindade', 'ano A'): '2023/06/04', ('Quinta-feira Santa, Missa da Ceia do Senhor', 'anos A, B e C'): '2025/04/17',
    ('quinta-feira da 4ª semana da Quaresma', 'anos I e II'): '2025/04/03',
    ('Santíssimo Corpo e Sangue de Cristo', 'ano B'): '2024/05/30',
    ('Santos Anjos da Guarda (2 de outubro)', 'anos I e II'): '2025/10/02',
}
SEG15 = datetime.date(2025, 7, 14)  # segunda-feira da 15ª semana do Tempo Comum de 2025 (ano I)
SEM_FESTA = {'2025/07/16', '2025/07/26', '2025/07/29'}  # N. Sra. do Carmo, Ss. Joaquim e Ana, Sta. Marta: a festa ocupa o dia
DIAS_I = ['segunda-feira', 'terça-feira', 'quarta-feira', 'quinta-feira', 'sexta-feira', 'sábado']


def data_vn(lab, ano):
    if (lab, ano) in DOM:
        return DOM[(lab, ano)]
    m = re.match(r'(\S+) da (\d+)ª semana do Tempo Comum$', lab)
    if m and ano == 'ano I' and m.group(1) in DIAS_I and 15 <= int(m.group(2)) <= 17:
        d = SEG15 + datetime.timedelta(days=7 * (int(m.group(2)) - 15) + DIAS_I.index(m.group(1)))
        d = d.strftime('%Y/%m/%d')
        return None if d in SEM_FESTA else d
    return None


# ---------------------------------------------------------------- Missal antigo e Breviário (Divinum Officium; cache de Josué)
DO = 'https://github.com/DivinumOfficium/divinum-officium/blob/master/web/www/'
DO_MENCOES = {
    3: [f'Breviário romano antigo, Matinas do 4º domingo da Quaresma (Quad4-0): lição «De libro Exodi», Êx 3,1-6 (a sarça) — {DO}horas/Latin/Tempora/Quad4-0.txt'],
    12: [f'Missal antigo, sexta-feira da Paixão (Quad6-5): 1ª leitura Êx 12,1-11 (o cordeiro pascal) — {DO}missa/Latin/Tempora/Quad6-5.txt'],
    13: [f'Breviário romano antigo, Matinas de 2 de fevereiro (Purificação): lição «De libro Exodi», Êx 13,1-3.11-13 (os primogênitos) — {DO}horas/Latin/Sancti/02-02.txt'],
    14: [f'Missal antigo, Vigília Pascal (Quad6-6): profecia Êx 14,24-31; 15,1 (a travessia do mar) — {DO}missa/Latin/Tempora/Quad6-6.txt'],
    15: [f'Missal antigo, Vigília Pascal (Quad6-6): Êx 15,1-2 (cântico, tracto) — {DO}missa/Latin/Tempora/Quad6-6.txt',
         f'Missal antigo, domingo de Ramos (Quad6-0): 1ª leitura Êx 15,27–16,7 (Elim e o maná) — {DO}missa/Latin/Tempora/Quad6-0.txt'],
    16: [f'Missal antigo, domingo de Ramos (Quad6-0): 1ª leitura Êx 15,27–16,7 (o maná) — {DO}missa/Latin/Tempora/Quad6-0.txt'],
    20: [f'Missal antigo, quarta-feira da 3ª semana da Quaresma (Quad3-3): 1ª leitura Êx 20,12-24 — {DO}missa/Latin/Tempora/Quad3-3.txt'],
    23: [f'Missal antigo e Breviário, Santos Anjos da Guarda (2 de outubro): Êx 23,20-23 — {DO}missa/Latin/Sancti/10-02.txt'],
    24: [f'Missal antigo, quarta-feira da 1ª semana da Quaresma (Quad1-3): 1ª leitura Êx 24,12-18 — {DO}missa/Latin/Tempora/Quad1-3.txt'],
    32: [f'Missal antigo, terça-feira da 4ª semana da Quaresma (Quad4-2): 1ª leitura Êx 32,7-14 — {DO}missa/Latin/Tempora/Quad4-2.txt'],
}
DO_NOTA = ('Missal e Breviário antigos (Divinum Officium, `missa/Latin` e `horas/Latin`): Êx lido na Missa só nos dias acima; nas Matinas só em '
           '3, 13 e 23 (as demais lições do Êxodo no Breviário de Pio V não estão nessa edição digital: conferir no impresso).')

# ---------------------------------------------------------------- Papas (vatican.va, conferidos à mão em 2026-12)
VA = 'https://www.vatican.va/content/'
PAPAS = {
    32: [f'Bento XVI, Audiência geral de 2011-06-01, «O homem em oração (5): A intercessão de Moisés pelo povo (Ex 32,7-14)» — {VA}benedict-xvi/pt/audiences/2011/documents/hf_ben-xvi_aud_20110601.html (cita também Êx 8–10, 24,18, 33–34 de passagem)',
         f'Francisco, Audiência geral de 2018-08-08, «Os Mandamentos 5» (o bezerro de ouro, Êx 32,1; a idolatria) — {VA}francesco/pt/audiences/2018/documents/papa-francesco_20180808_udienza-generale.html'],
    20: [f'Francisco, catequese sobre o Decálogo, Audiências gerais de 2018-06-13 a 2018-11-21 («Os Mandamentos 1» a «14»; um mandamento por audiência; o 1º cobre o Decálogo todo) — {VA}francesco/pt/audiences/2018/documents/papa-francesco_20180613_udienza-generale.html (as demais mudam só a data no endereço)',
         f'Francisco, Audiência geral de 2018-06-20, «Os Mandamentos 2» (a aliança, Êx 19,5-6; 34,28) — {VA}francesco/pt/audiences/2018/documents/papa-francesco_20180620_udienza-generale.html',
         f'Francisco, Audiência geral de 2018-06-27, «Os Mandamentos 3» (o primeiro mandamento, Êx 20,2; memória da libertação, Êx 2,23-25) — {VA}francesco/pt/audiences/2018/documents/papa-francesco_20180627_udienza-generale.html',
         f'Francisco, Audiência geral de 2018-08-22, «Os Mandamentos 6» (o nome de Deus, Êx 20,7) — {VA}francesco/pt/audiences/2018/documents/papa-francesco_20180822_udienza-generale.html',
         f'Francisco, Audiência geral de 2018-09-05, «Os Mandamentos 7» (o sábado, Êx 20,11) — {VA}francesco/pt/audiences/2018/documents/papa-francesco_20180905_udienza-generale.html'],
    19: [f'Francisco, Audiência geral de 2018-06-20, «Os Mandamentos 2»: a aliança do Sinai, Êx 19,5-6 — {VA}francesco/pt/audiences/2018/documents/papa-francesco_20180620_udienza-generale.html'],
    2: [f'Francisco, Audiência geral de 2018-06-27, «Os Mandamentos 3»: Deus ouve o grito do povo (Êx 2,23-25) — {VA}francesco/pt/audiences/2018/documents/papa-francesco_20180627_udienza-generale.html'],
    3: [f'Francisco, Audiência geral de 2018-08-22, «Os Mandamentos 6»: o nome revelado a Moisés (Êx 3,13-15) — {VA}francesco/pt/audiences/2018/documents/papa-francesco_20180822_udienza-generale.html'],
    8: [f'Bento XVI, Audiência geral de 2011-06-01 (de passagem): Moisés reza pelo Faraó durante as pragas (Êx 8–10) — {VA}benedict-xvi/pt/audiences/2011/documents/hf_ben-xvi_aud_20110601.html'],
    33: [f'Bento XVI, Audiência geral de 2011-06-01 (de passagem): Moisés fala com Deus «face a face» (Êx 33,7-23; 34) — {VA}benedict-xvi/pt/audiences/2011/documents/hf_ben-xvi_aud_20110601.html'],
}
PAPAS_NOTA = ('Papas (vatican.va, só as audiências conferidas): Bento XVI, 2011-05 a 06, série «O homem em oração» (só a de 1/6 é sobre o Êxodo; 15 e 22/6 conferidas sem citar o Êxodo); '
              'Francisco, 2018, série dos Mandamentos (audiências 8 a 14, de 12/9 a 21/11, não citam o Decálogo por versículo: ler à mão para Êx 20 antes de usar; '
              'a de 11/7, 18/7 e 25/7 não estão no site). A busca interna do vatican.va não funciona por script; faltam conferir Angelus e homilias '
              '(Páscoa, 3º domingo da Quaresma).')

# ---------------------------------------------------------------- Tomás de Aquino (Suma, New Advent): citações de «Exodus N:v» por artigo
ST_PAGINAS = [1013, 1002] + list(range(2098, 2109)) + [3040, 3081, 3085, 3086, 3087, 3092, 3094, 3098, 3099, 3110, 3122, 3124]
ST_URL = 'https://www.newadvent.org/summa/{}.htm'
ST_NOME = {1: 'I', 2: 'I-II', 3: 'II-II', 4: 'III'}


def suma():
    """{cap: [(rótulo «I-II q. 102 a. 4», versículos, url, nota)]}"""
    out = {}
    for n in ST_PAGINAS:
        try:
            p = C.baixar(ST_URL.format(n), f'modernos/santos/ST{n}.htm', minimo=1000)
        except Exception as e:  # noqa
            print('  Suma', n, 'falhou', e)
            continue
        t = html.unescape(re.sub(r'<[^>]+>', ' ', C.ler(p, 'utf-8')))
        t = re.sub(r'[ \t\xa0]+', ' ', t)
        parte = ST_NOME[n // 1000]
        q = n % 1000
        cortes = [(m.start(), int(m.group(1))) for m in re.finditer(r'Article (\d+)\.', t)]
        vistos = set()
        for m in re.finditer(r'Exodus (\d+):([\d\-,]+)', t):
            cap, vs = int(m.group(1)), m.group(2).strip(',')
            art = None
            for pos, a in cortes:
                if pos < m.start():
                    art = a
            rot = f'{parte} q. {q}' + (f' a. {art}' if art else '')
            if (cap, rot, vs) in vistos or not 1 <= cap <= 40:
                continue
            vistos.add((cap, rot, vs))
            out.setdefault(cap, []).append((rot, vs, ST_URL.format(n)))
    return out


SANTOS_NOTA = ('Santo Tomás: *Suma* I q. 2 e q. 13 (o nome «Qui est», Êx 3,14: I q. 13 a. 11) e I-II qq. 98–108 (a Lei antiga; q. 102 as cerimônias e o tabernáculo, '
               'q. 100 o Decálogo) e II-II (religião, idolatria, juramento, mentira, guerra) varridos por «Exodus N:v» (traduções de New Advent); só lista onde o texto cita o versículo. '
               'Outros santos modernos de domínio público (Afonso, Francisco de Sales, Bossuet, Newman, Belarmino): sem passagem localizada com endereço; nada fabricado.')

# ---------------------------------------------------------------- Escrivá (índice bíblico pesquisa/fontes/escriva-indice.md)
ESCRIVA = os.path.join(C.RAIZ, 'fontes', 'escriva-indice.md')


def escriva():
    out, cap, em = {}, None, False
    for l in open(ESCRIVA, encoding='utf-8'):
        if l.startswith('## '):
            em = l.strip() == '## Êxodo'
        elif em and l.startswith('### Êxodo '):
            cap = int(l.split()[-1])
        elif em and cap and l.startswith('- '):
            out.setdefault(cap, []).append(l[2:].strip())
    return out


# ---------------------------------------------------------------- saída
def montar(cap, cic, lect, loh, st, esc):
    for p in sorted(cic.get(cap, {})):
        d = cic[cap][p]
        via = ', '.join(sorted(d['via']))
        C.pista(cap, G, f"Catecismo § {p}: {'; '.join(d['vs'])} ({via}) — {url_cic(d['arquivo'])}")
    for l in esc.get(cap, []):
        C.pista(cap, G, f'São Josemaria Escrivá, Êx {cap},{l} (índice bíblico do escriva.org; direito autoral: só a pista)')
    for l in DO_MENCOES.get(cap, []):
        C.pista(cap, G, l)
    for l in PAPAS.get(cap, []):
        C.pista(cap, G, l)
    for rot, vs, url in st.get(cap, []):
        C.pista(cap, G, f'Santo Tomás de Aquino, *Suma teológica* {rot}: cita Êx {cap},{vs.replace("-", "–")} — {url}')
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
        C.gravar(cap, 'liturgia', f'Liturgia: onde Êx {cap} é lido (Missa e Ofício das Leituras)',
                 {'Autor': 'Liturgia da Igreja', 'Obra': 'Lecionário da Missa (1981) e Liturgia das Horas (Ofício das Leituras)',
                  'Passagem': f'Êx {cap}', 'Edição': 'tabelas de Felix Just, S.J.',
                  'Fonte': 'https://catholic-resources.org/Lectionary/ e https://catholic-resources.org/LoH/OfficeOfReadings-Biblical-Index.html',
                  'Cobre': f'Êx {cap}', 'Oriental': 'não', 'Língua': 'pt (rótulos traduzidos do inglês)'}, corpo,
                 uso='só pista (locais de leitura)')
    return len(cic.get(cap, {})), len(ls), len(hs), len(st.get(cap, []))


def main():
    a = sys.argv[1:]
    if a[:1] == ['baixar']:
        baixar()
        return
    ver = a[:1] == ['--ver']
    cic, _ = catecismo()
    lect, loh, st, esc = lecionario(), ofício(), suma(), escriva()
    caps = [int(a[1])] if ver else C.CAPS
    tot = [0, 0, 0, 0]
    for cap in caps:
        n = montar(cap, cic, lect, loh, st, esc)
        tot = [x + y for x, y in zip(tot, n)]
        if cap not in esc:
            C.ausente(cap, G, 'Escrivá: nenhuma citação deste capítulo no índice bíblico (escriva.org; só Êx 15, 20 e 22 têm).')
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
