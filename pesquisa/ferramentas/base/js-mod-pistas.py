"""Pré-pesquisa de Josué, grupo modernos: pistas por capítulo (Catecismo, Escrivá, liturgia, papas, santos modernos).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/js-mod-pistas.py baixar
    ... js-mod-pistas.py gravar     # grava josue/<ccc>/base/_pistas-modernos.md, _ausentes-modernos.md e liturgia.md
    ... js-mod-pistas.py --ver 3    # mostra na tela o que acharia para Js 3

Só pistas (número, citação, link); Catecismo, papas e Escrivá têm direito autoral e não se copiam. Grupo: «modernos».
Cache (fora do git): pesquisa/cache/josue/modernos/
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
import importlib.util, os, re, sys, time, urllib.request, html

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _josue_comum as C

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
            if 1 <= a <= b <= 24:
                out.append((list(range(a, b + 1)), f'{a},{m.group(2)}–{b},{m.group(4)}'))
            continue
        m = re.match(r'^(\d{1,2})\s*,\s*(.+)$', p)
        if m:
            c = int(m.group(1))
            if 1 <= c <= 24:
                out.append(([c], f'{c},' + re.sub(r'\s+', '', m.group(2)).replace('–', '-')))
            continue
        m = re.match(r'^(\d{1,2})(?:\s*[-–]\s*(\d{1,2}))?$', p)
        if m:
            a = int(m.group(1))
            b = int(m.group(2)) if m.group(2) else a
            if 1 <= a <= b <= 24:
                out.append((list(range(a, b + 1)), f'{a}' if a == b else f'{a}–{b}'))
    return out


RE_JS = re.compile(r'\b(?:Js|Jos)\b\.?\s*((?:[\s\d,;.\-–‑]|(?<=\d)[abc](?![A-Za-zÀ-ÿ]))+)')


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
                    if f'Js {txt}' not in d['vs']:
                        d['vs'].append(f'Js {txt}')
                    d['via'].add(via)
        for n, txt in notas.items():
            p = chamada.get(n)
            if p is not None:
                anota(refs_js(txt), p, f'nota {n}')
        for p, l in textos.items():
            anota(refs_js(re.sub(r'\(\d{1,3}\)', '', l)), p, 'texto')
            if re.search(r'Josué', l):
                nomes[p] = f
    return out, nomes


def url_cic(f):
    return CIC_URL + f.replace('prologo_', 'prologo%20')


# ---------------------------------------------------------------- Lecionário
VERSO = r'[\dab:,;\s\-–—]'
RE_LECT = re.compile(r'Josh(?:ua)?\s+(\d+:' + VERSO + r'*?)(?=\s+\d+\)|\s+or\s+[A-Z]|\s*$|[^\dab:,;\s\-–—])')


def br(ref):
    r = re.sub(r'\s+', ' ', ref).strip(' ,;')
    r = r.replace(', ', '.').replace(':', ',').replace('—', '–').replace(' or ', ' ou ')
    return 'Js ' + r


def caps_lect(ref):
    cs = set()
    for parte in ref.split(';'):
        for a, b in re.findall(r'(\d+):[\dab,\s\-]*?(?:[—–]\s*(\d+):)?', parte):
            a = int(a)
            cs.update(range(a, (int(b) if b else a) + 1))
    return sorted(c for c in cs if 1 <= c <= 24)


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
                if len(r) >= 3 and r[0].startswith('Josh '):
                    num, _, anos = r[1].partition('-')
                    ano = '' if not anos else ('anos A, B e C' if anos == 'ABC' else f'ano {anos}')
                    ref = r[0][5:]
                    poe(caps_lect(ref), rotulo(r[2]), num, ano, br(ref))
            elif nome == 'Index-Weekdays.htm':
                if len(r) >= 4 and r[0].startswith('Josh '):
                    ref = r[0][5:]
                    poe(caps_lect(ref), rotulo(r[1]), r[3], GEN.ANO_FER.get(r[2], r[2]), br(ref))
            elif nome == '2002USL-Sanctoral.htm':
                if len(r) >= 6:
                    for cel in r[4:]:
                        for m in RE_LECT.finditer(cel):
                            poe(caps_lect(m.group(1)), rotulo(r[2]), r[0], '', br(m.group(1)))
            else:
                if len(r) < 2:
                    continue
                for cel in r[1:]:
                    for m in RE_LECT.finditer(cel):
                        antes = cel[:m.start()]
                        nums = re.findall(r'(\d{3}[A-E]?):', antes)
                        num = nums[-1] if nums else (re.match(r'\D*(\d{3}[A-E]?)', r[0]) or [None, ''])[1]
                        poe(caps_lect(m.group(1)), rotulo(r[0]), num, '', br(m.group(1)))
    return out


def ofício():
    """Ofício das Leituras (Liturgia das Horas, 1971): {cap: [(dia, volume.página, ref)]}"""
    out = {}
    tb = ML.Tabelas()
    tb.feed(open(os.path.join(LIT, 'OfficeOfReadings-Biblical-Index.html'), encoding='utf-8', errors='replace').read())
    for r in tb.rows:
        if len(r) >= 3 and r[0].startswith('Josh '):
            ref = r[0][5:]
            m = re.match(r'(\d+)(?:th|st|nd|rd) Week in Ord\. Time, (\w+)', r[1])
            dia = (f'{DIAS[m.group(2)]} da {m.group(1)}ª semana do Tempo Comum' if m and m.group(2) in DIAS else r[1])
            for c in caps_lect(ref.replace(';', ';')):
                out.setdefault(c, []).append((dia, r[2], br(ref)))
    return out


DIAS = {'Monday': 'segunda-feira', 'Tuesday': 'terça-feira', 'Wednesday': 'quarta-feira', 'Thursday': 'quinta-feira',
        'Friday': 'sexta-feira', 'Saturday': 'sábado', 'Sunday': 'domingo'}

# datas de amostra para o link do Vatican News (Palavra do Dia), conferidas em 2026-11-28 (página abre)
VN = 'https://www.vaticannews.va/pt/palavra-do-dia/{}.html'
DATAS = {  # (rótulo, referência) -> data em que o trecho é lido na Missa
    ('4º domingo da Quaresma', 'Js 5,9a.10-12'): '2025/03/30',
    ('21º domingo do Tempo Comum', 'Js 24,1-2a.15-17.18b'): '2024/08/25',
    ('quinta-feira da 19ª semana do Tempo Comum', 'Js 3,7-10a.11.13-17'): '2023/08/17',
    ('sexta-feira da 19ª semana do Tempo Comum', 'Js 24,1-13'): '2023/08/18',
    ('sábado da 19ª semana do Tempo Comum', 'Js 24,14-29'): '2023/08/19',
}

# ---------------------------------------------------------------- Divinum Officium (verificado em cache/josue/modernos/do)
DO = 'https://github.com/DivinumOfficium/divinum-officium/blob/master/web/www/'
DO_MENCOES = {   # cap: [linhas]  (o Josué de passagem em leituras do Missal e do Breviário antigos)
    1: [f'Missal antigo, sábado das Têmporas da Quaresma (Quad6-6, também em Quad6-6r): Dt 31,22-30 fala de Josué e do «Confortare et esto robustus» '
        f'(eco de Js 1,6-9; é Deuteronômio, não Josué) — {DO}missa/Latin/Tempora/Quad6-6.txt',
        f'Missal antigo, quarta-feira da 1ª semana da Quaresma (Quad1-3): Ex 24,12-18 nomeia «Josue minister ejus» — {DO}missa/Latin/Tempora/Quad1-3.txt'],
    2: [f'Breviário romano, Matinas de quarta-feira da 4ª semana depois da Páscoa (Pasc4-3): lição de Tg 2,25 («Rahab meretrix … justificata est»), '
        f'que lê Js 2 — {DO}horas/Latin/Tempora/Pasc4-3.txt'],
}
DO_AUSENTE = ('Breviário romano (Divinum Officium, horas/Latin Tempora, Sancti, Commune, TemporaM, SanctiM): nenhuma lição de Matinas '
              'tirada do livro de Josué (nenhum «De libro Josue»; os livros históricos lidos são Reis, Macabeus, Judite, Ester, Tobias, Jó). '
              'No Missal antigo (missa/Latin) também não há leitura de Josué, só as menções acima. Confirmar no Breviário de Pio V impresso.')

# ---------------------------------------------------------------- pistas à mão (conferidas)
PAPAS = {
    1: ['Bento XVI, Audiência geral de 2012-05-02 (a oração de Santo Estêvão, At 7): cita de passagem Josué ao lado de Davi e Salomão, '
        'ligados à construção do templo (At 7,45; pista geral) — https://www.vatican.va/content/benedict-xvi/pt/audiences/2012/documents/hf_ben-xvi_aud_20120502.html'],
}
PAPAS_NOTA = ('Papas (João Paulo II, Bento XVI, Francisco, Leão XIV): busca no vatican.va (WebSearch e leitura de Angelus dos domingos em que '
              'Js 5 e Js 24 são lidos, 21º dom. B e 4º da Quaresma C; audiências, homilias da Terra Santa de 2000, 2009 e 2014) não achou '
              'comentário dedicado a Josué, Raab ou Jericó; só o item acima. A busca interna do vatican.va («Josué», «Raab») não foi feita '
              '(não há como raspá-la): fazer à mão antes do capítulo.')
SANTOS = {
    1: ['Santo Tomás de Aquino, *Suma* I-II q. 105 a. 1: Josué posto à frente do povo no lugar de Moisés (Js 1) — https://www.newadvent.org/summa/2105.htm'],
    6: ['Santo Tomás de Aquino, *Suma* II-II q. 40 a. 2: os sacerdotes mandados tocar as trombetas na batalha (Js 6,4) — https://www.newadvent.org/summa/3040.htm'],
    8: ['Santo Tomás de Aquino, *Suma* II-II q. 40 a. 3 (emboscadas na guerra justa; cita Santo Agostinho, *Quaest. in Hept.* VI, e Js 8,2) — https://www.newadvent.org/summa/3040.htm'],
}
SANTOS_NOTA = ('Santo Tomás, *Suma* II-II q. 110 (a mentira) não cita Raab no texto do New Advent (conferido); a mentira de Raab (Js 2) aparece em '
               'Agostinho (*Contra mendacium*) e Gregório (*Moralia* XVIII), que são de outros grupos. Afonso de Ligório, Francisco de Sales, Bossuet, '
               'Newman, Belarmino: não se achou passagem clara sobre Josué que desse para localizar com URL (nenhuma fabricada).')


# ---------------------------------------------------------------- saída
def montar(cap, cic, nomes, lect, loh):
    for p in sorted(cic.get(cap, {})):
        d = cic[cap][p]
        via = ', '.join(sorted(d['via']))
        C.pista(cap, G, f"Catecismo § {p}: {'; '.join(d['vs'])} ({via}) — {url_cic(d['arquivo'])}")
    if cap == 1:
        for p, f in sorted(nomes.items()):
            if p not in {q for c in cic for q in cic[c]}:
                C.pista(cap, G, f'Catecismo § {p}: cita o nome de Josué sem versículo (lista do cânon ou teofanias; pista geral) — {url_cic(f)}')
    for l in DO_MENCOES.get(cap, []):
        C.pista(cap, G, l)
    for l in PAPAS.get(cap, []):
        C.pista(cap, G, l)
    for l in SANTOS.get(cap, []):
        C.pista(cap, G, l)
    ls = lect.get(cap, [])
    hs = loh.get(cap, [])
    if ls or hs:
        L = []
        for lab, num, ano, ref in sorted(ls, key=lambda x: (int(re.sub(r'\D', '', x[1]) or 9999), x[0])):
            extra = ', '.join(x for x in (ano, f'Lecionário {num}' if num else '') if x)
            d = DATAS.get((lab, ref))
            L.append(f'- Missa: {lab}' + (f' ({extra})' if extra else '') + f': {ref}' + (f' — leitura do dia: {VN.format(d)}' if d else ''))
        for dia, vp, ref in hs:
            L.append(f'- Ofício das Leituras (Liturgia das Horas, 1971), {dia}: {ref} (vol. e página da edição inglesa {vp})')
        corpo = '\n'.join(L) + ('\n\nTabelas de Felix Just (catholic-resources.org): Lecionário de 1981 e `LoH/OfficeOfReadings-Biblical-Index.html`; '
                                'os links da Palavra do Dia são só para ler o texto do dia (a tradução da CNBB tem direito: não copiar). '
                                'Conferir o lecionário e a Liturgia das Horas do Brasil.\n')
        C.gravar(cap, 'liturgia', f'Liturgia: onde Js {cap} é lido (Missa e Ofício das Leituras)',
                 {'Autor': 'Liturgia da Igreja', 'Obra': 'Lecionário da Missa (1981) e Liturgia das Horas (Ofício das Leituras)',
                  'Passagem': f'Js {cap}', 'Edição': 'tabelas de Felix Just, S.J.',
                  'Fonte': 'https://catholic-resources.org/Lectionary/ e https://catholic-resources.org/LoH/OfficeOfReadings-Biblical-Index.html',
                  'Cobre': f'Js {cap}', 'Oriental': 'não', 'Língua': 'pt (rótulos traduzidos do inglês)'}, corpo,
                 nota=DO_AUSENTE if cap == 1 else None, uso='só pista (locais de leitura)')
    return len(cic.get(cap, {})), len(ls), len(hs)


def main():
    a = sys.argv[1:]
    if a[:1] == ['baixar']:
        baixar()
        return
    ver = a[:1] == ['--ver']
    cic, nomes = catecismo()
    lect, loh = lecionario(), ofício()
    caps = [int(a[1])] if ver else C.CAPS
    tot = [0, 0, 0]
    for cap in caps:
        n = montar(cap, cic, nomes, lect, loh)
        tot = [x + y for x, y in zip(tot, n)]
        if cap == 1 or True:
            C.ausente(cap, G, 'Escrivá: nenhuma citação de Josué no corpus (4.546 pontos do escriva.org; ver docstring do script).')
    if ver:
        for k, v in C._extras.items():
            print(k, *v, sep='\n  ')
        return
    C.ausente(1, G, DO_AUSENTE)
    C.pista(1, G, PAPAS_NOTA)
    C.pista(1, G, SANTOS_NOTA)
    C.gravar_extras(G)
    C.finalizar()
    print('Catecismo/Missa/Ofício (capítulo×item):', tot)


if __name__ == '__main__':
    main()
