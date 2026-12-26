"""São Josemaria Escrivá (escriva.org, original espanhol): pontos que citam Provérbios. Grupo `mod-escriva`.

    python3 -I -X utf8 pesquisa/ferramentas/base/pv-mod-escriva.py

Fonte: `pesquisa/cache/base/escriva/citacoes.json` (livro «pr») e `pontos.json` (4546 pontos já baixados; índice completo em `pesquisa/fontes/escriva-indice.md`).
Cada ponto citado é gravado inteiro (com as notas), no capítulo citado, com o link. Varredura por nome no `pontos.json` («Job», «Satanás… Job»): menções sem
citação formal vão como pista, por capítulo desconhecido (cap. 1). O Gere tem autorização do Opus Dei para usar os textos, com o link do escriva.org. O site inteiro NÃO foi varrido.
"""
import json, os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _proverbios_comum as C
_sp = importlib.util.spec_from_file_location("M", os.path.join(os.path.dirname(os.path.abspath(__file__)), "pv-mod-comum.py"))
M = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(M)

G = 'mod-escriva'
OBRAS = {'camino': 'Camino', 'forja': 'Forja', 'surco': 'Surco', 'amigos-de-dios': 'Amigos de Dios', 'es-cristo-que-pasa': 'Es Cristo que pasa', 'cartas-1': 'Cartas I',
         'en-dialogo-con-el-se%C3%B1or': 'En diálogo con el Señor'}
RX = re.compile(r'Proverbios|Libro de los Proverbios|Prov\.')
if __name__ == '__main__':
    base = os.path.join(C.RAIZ, 'cache', 'base', 'escriva')
    cit = [x for x in json.load(open(os.path.join(base, 'citacoes.json'), encoding='utf-8')) if x['livro'] == 'pr']
    pontos = json.load(open(os.path.join(base, 'pontos.json'), encoding='utf-8'))
    por_cap, vistos = {}, set()
    for x in cit:
        p = pontos[x['p']]
        if (x['cap'], p['url']) in vistos:
            continue
        vistos.add((x['cap'], p['url']))
        por_cap.setdefault(x['cap'], []).append((p, x['versos']))
    n = 0
    for cap, itens in sorted(por_cap.items()):
        partes = []
        for p, vs in itens:
            obra = p['url'].split('/')[4]
            rot = f"{OBRAS.get(obra, obra)}, n. {p['n']}" if p.get('n') else p['url']
            corpo = '\n\n'.join(p['paragrafos'])
            if p.get('notas'):
                corpo += '\n\n**Notas do ponto:**\n\n' + '\n'.join(f'- {k}: {v}' for k, v in p['notas'].items())
            partes.append(f"**[{rot} (cita Provérbios {cap},{'-'.join(str(v) for v in (vs[0], vs[-1]) if True) if len(vs) > 1 else vs[0]}); {p['url']}]**\n\n{corpo}")
        C.gravar(cap, 'escriva-pontos-que-citam-proverbios', f'São Josemaria Escrivá: pontos que citam Provérbios {cap}',
                 {'Autor': 'São Josemaria Escrivá de Balaguer (1902–1975)', 'Obra': '; '.join(sorted({OBRAS.get(p["url"].split("/")[4], p["url"].split("/")[4]) for p, _ in itens})),
                  'Passagem': f'Provérbios {cap}: ' + '; '.join(f"n. {p['n']} (v. {', '.join(map(str, vs))})" for p, vs in itens),
                  'Edição': 'escriva.org (texto oficial, original espanhol); uso autorizado pelo Opus Dei, com o link', 'Fonte': ' ; '.join(p['url'] for p, _ in itens),
                  'Cobre': f'Provérbios {cap}: os pontos inteiros (a citação é só uma parte de cada ponto); índice do site e notas', 'Oriental': 'não', 'Língua': 'es'},
                 '\n\n'.join(partes), nota='Pontos que citam Provérbios pelo índice bíblico do escriva.org (livro «pr»; conferir o versículo na nota). Tradução ao português é nossa, na hora da pesquisa.')
        n += 1
        print(f'Provérbios {cap}: {len(itens)} ponto(s)')
    usados = {u for _, u in vistos}
    m = 0
    for p in pontos:
        t = ' '.join(p.get('paragrafos', []))
        if p['url'] in usados or not RX.search(t):
            continue
        mm = RX.search(t)
        ctx = t[max(0, mm.start() - 120):mm.end() + 160].replace('\n', ' ')
        C.pista(1, G, f"São Josemaria Escrivá, {p.get('obra', '')} n. {p.get('n') or p.get('rotulo') or ''} ({p['url']}): menção ao livro por nome, sem citação no índice («…{ctx}…»); SÓ INDÍCIO, original espanhol, conferir")
        m += 1
    for c in C.CAPS:
        if c not in por_cap:
            C.ausente(c, G, 'São Josemaria Escrivá: nenhum ponto do índice bíblico do escriva.org cita este capítulo de Provérbios (o site inteiro não foi varrido).')
    C.gravar_extras(G)
    C.finalizar()
    M.registrar(G, 'São Josemaria Escrivá (escriva.org)', sorted(por_cap), f'{n} arquivos (citações do índice); {m} menções por nome como pista')
    print(sorted(por_cap), m, 'menções')
