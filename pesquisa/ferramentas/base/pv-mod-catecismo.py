"""Catecismo da Igreja Católica (texto em pt-PT do vatican.va, já em cache `1reis/cic`): números e notas que citam Provérbios. Grupo `mod-catecismo`.

    python3 -I -X utf8 pesquisa/ferramentas/base/pv-mod-catecismo.py

- Números cujo TEXTO traz «(Pr N, v)»: só a frase com a citação (direitos autorais: citação curta), em `catecismo.md` do capítulo, com o número e o link da página.
- Notas de rodapé «Cf. Pr N, v» (a nota diz de quem é o número só pela numeração da nota): pista por capítulo em `_pistas-mod-catecismo.md`, com a página.
Numeração de Provérbios: a do hebraico = NV (igual à nossa). Não varre os Papas nem o Compêndio.
"""
import glob, html, os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _proverbios_comum as C
_sp = importlib.util.spec_from_file_location("M", os.path.join(os.path.dirname(os.path.abspath(__file__)), "pv-mod-comum.py"))
M = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(M)

G = 'mod-catecismo'
CIC = 'https://www.vatican.va/archive/cathechism_po/index_new/'
JOB = re.compile(r'\bPr\s+(\d+)\s*[,.]\s*([\d]+(?:[-–][\d]+)?(?:\s*[.;,]\s*\d+(?:[-–]\d+)?)*)')


def limpo(h):
    h = re.sub(r'(?i)<br\s*/?>', ' ', h)
    h = re.sub(r'<[^>]+>', '', h)
    return re.sub(r'\s+', ' ', html.unescape(h)).strip()


if __name__ == '__main__':
    txt, pistas = {}, {}
    for f in sorted(glob.glob(os.path.join(C.RAIZ, 'cache', '1reis', 'cic', '*_po.html'))):
        pg = os.path.basename(f)
        h = open(f, encoding='utf-8', errors='replace').read()
        for p in re.findall(r'<p[^>]*>(.*?)</p>', h, re.S | re.I):
            t = limpo(p)
            if not re.search(r'\bPr\s+\d', t):
                continue
            m = re.match(r'^(\d+)\.\s+(.*)$', t)
            ehnota = bool(re.match(r'^\d+\.\s*(Cf\.|Cfr|[A-ZÀ-Ú][^«]{0,60}<?)', t)) and not bool(re.search(r'«', t[:400]) and not re.match(r'^\d+\.\s*Cf', t))
            for mm in JOB.finditer(t):
                cap = int(mm.group(1))
                if cap not in C.CAPS:
                    continue
                if re.match(r'^\d+\.\s*(Cf\.|Santo|São|Concílio|Cat\.)', t) and ('«' not in t[:t.find('Job')] ):
                    pistas.setdefault(cap, []).append(f'Catecismo da Igreja Católica, nota {m.group(1) if m else "?"} («{t[:160]}…»): remete a Provérbios {cap},{mm.group(2)} — {CIC}{pg}')
                else:
                    ctx = t[max(0, mm.start() - 160):mm.end() + 20]
                    txt.setdefault(cap, []).append((m.group(1) if m else '?', pg, ctx, mm.group(2)))
    n = 0
    for cap in C.CAPS:
        itens = txt.get(cap, [])
        vistos, partes = set(), []
        for num, pg, ctx, vs in itens:
            if (num, vs) in vistos:
                continue
            vistos.add((num, vs))
            partes.append(f'**Catecismo da Igreja Católica, n. {num}** (cita Provérbios {cap},{vs}; {CIC}{pg}):\n\n«…{ctx}»')
        if partes:
            C.gravar(cap, 'catecismo', f'Catecismo da Igreja Católica: números que citam Provérbios {cap}',
                     {'Autor': 'Catecismo da Igreja Católica (1992; texto em português de Portugal, vatican.va)', 'Obra': 'Catecismo da Igreja Católica', 'Passagem': 'n. ' + ', '.join(sorted({p[0] for p in itens})),
                      'Edição': 'Santa Sé (vatican.va), «cathechism_po» (pt-PT; não é o texto da CNBB)', 'Fonte': ', '.join(sorted({CIC + p[1] for p in itens})),
                      'Cobre': 'só a frase em volta da citação de Provérbios (citação curta: o Catecismo tem direitos autorais; o resto do número fica só no link)', 'Oriental': 'não', 'Língua': 'pt'},
                     '\n\n'.join(partes), nota='Direitos: citação curta. O número é o do parágrafo que traz «(Pr N, v)»; a numeração é a da Vulgata (conferir o versículo).')
            n += 1
            print(f'Provérbios {cap}: {len(partes)} número(s)')
        else:
            C.ausente(cap, G, f'Catecismo da Igreja Católica: nenhum número cita Provérbios {cap} no texto (só as notas, se houver pista).')
        for l in dict.fromkeys(pistas.get(cap, [])):
            C.pista(cap, G, l)
    C.gravar_extras(G)
    C.finalizar()
    M.registrar(G, 'Catecismo da Igreja Católica', [c for c in C.CAPS if c in txt], f'{n} arquivos (citação curta); notas de rodapé como pista; texto pt-PT (conferir)')
    print(n, 'arquivos;', sum(len(v) for v in pistas.values()), 'pistas de notas')
