"""São Josemaria Escrivá (escriva.org, original espanhol): pontos que citam II Macabeus. Grupo `mod-escriva`.

    python3 -I -X utf8 pesquisa/ferramentas/base/2mc-mod-escriva.py

O índice `pesquisa/fontes/escriva-indice.md` traz uma só citação de 2 Macabeus: 6,27-28 em Amigos de Dios n. 77 (Eleazar). O ponto é cortado de `cache/base/escriva/pontos.json` (4546 pontos
já baixados; o site inteiro NÃO foi varrido) e gravado no cap. 6, com o link. Varredura por nome no mesmo arquivo (Macabeo, Eleazar, siete hermanos, Razías, Heliodoro): outras menções vão como pista.
O Gere tem a autorização do Opus Dei para usar os textos, com o link do escriva.org.
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2macabeus_comum as C
import _2macabeus_mod_passagens as P

G = 'mod-escriva'
RX = re.compile(r'Macabe\w+|Eleazar|siete hermanos|Raz[ií]as|Heliodoro')
if __name__ == '__main__':
    pontos = json.load(open(os.path.join(C.RAIZ, 'cache', 'base', 'escriva', 'pontos.json'), encoding='utf-8'))
    n = 0
    achou = {}
    for p in pontos:
        t = ' '.join(p.get('paragrafos', []))
        if 'amigos-de-dios/77/' in p['url']:
            achou[6] = p
            continue
        m = RX.search(t)
        if m:
            ctx = t[max(0, m.start() - 120):m.end() + 160].replace('\n', ' ')
            # Eleazar também é nome de outros (Éx, Nm, Mt 1,15); só vale com Macabeos / anciano / siete hermanos
            if m.group(0) == 'Eleazar' and not re.search(r'Macabe|anciano|siete hermanos', t):
                continue
            C.pista(7 if re.search(r'siete hermanos', ctx) else 6, G, f"São Josemaria Escrivá, {p.get('obra', '')} {p.get('rotulo') or ''} ({p['url']}): menção por nome, sem capítulo («…{ctx}…»); SÓ INDÍCIO, original espanhol, conferir")
            n += 1
    for cap, p in achou.items():
        corpo = '**[Amigos de Dios, n. 77: «Fortaleza, serenidad, paciencia, magnanimidad»; original espanhol; o ponto inteiro, com a nota]**\n\n' + '\n\n'.join(p['paragrafos'])
        if p.get('notas'):
            corpo += '\n\n**Notas do ponto:**\n\n' + '\n'.join(f'- {x}' if isinstance(x, str) else f'- {json.dumps(x, ensure_ascii=False)}' for x in p['notas'])
        C.gravar(cap, 'escriva-amigos-de-dios-77', 'São Josemaria Escrivá, Amigos de Dios, n. 77 (Eleazar, 2 Mc 6,27-28)',
                 {'Autor': 'São Josemaria Escrivá de Balaguer (1902–1975)', 'Obra': 'Amigos de Dios (homilia «Virtudes humanas»), n. 77', 'Passagem': 'n. 77: a fortaleza; cita 2 Mc 6,27-28 (Eleazar)',
                  'Edição': 'escriva.org (texto oficial, original espanhol); uso autorizado pelo Opus Dei, com o link', 'Fonte': p['url'],
                  'Cobre': 'o ponto inteiro (a citação de 2 Mc 6,27-28 aparece no 3.º parágrafo)', 'Oriental': 'não', 'Língua': 'es'}, corpo,
                 nota='Única citação de 2 Macabeus no índice do escriva.org; o resto do ponto trata da fortaleza. Tradução ao português é nossa, na hora da pesquisa.')
    for c in C.CAPS:
        if c not in achou:
            C.ausente(c, G, 'São Josemaria Escrivá: nenhum ponto do índice do escriva.org (nem a varredura por nome nos 4546 pontos já baixados) cita este capítulo de II Macabeus; o site inteiro não foi varrido.')
    C.gravar_extras(G)
    C.finalizar()
    P.registrar(G, 'São Josemaria Escrivá (escriva.org)', sorted(achou), f'1 arquivo (Amigos de Dios 77, cap. 6); {n} menção(ões) por nome como pista')
    print(sorted(achou), n, 'menções')
