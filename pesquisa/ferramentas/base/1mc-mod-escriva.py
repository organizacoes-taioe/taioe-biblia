"""São Josemaria Escrivá (escriva.org, original espanhol): pontos que citam I Macabeus. Grupo `mod-escriva`.

    python3 -I -X utf8 pesquisa/ferramentas/base/1mc-mod-escriva.py

Só pistas. O índice `pesquisa/fontes/escriva-indice.md` NÃO traz nenhuma citação de 1 Macabeus (só «2 Macabeus 6, 27-28» em Amigos de Dios n. 77, que é de 2 Mc: Eleazar).
Varredura por nome em `cache/base/escriva/pontos.json` (Macabeo, Matatías, Antíoco; ver o 1 Mc em «Judas Macabeo»): pistas no cap. 1, só indício. O Gere tem a autorização do Opus Dei
para usar os textos, com o link do escriva.org. Todos os capítulos: ausente.
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1macabeus_comum as C
import _1macabeus_mod_passagens as P

G = 'mod-escriva'
RX = re.compile(r'Macabe\w+|Matat[ií]as|Antíoco|Judas Macabeo')
if __name__ == '__main__':
    pontos = json.load(open(os.path.join(C.RAIZ, 'cache', 'base', 'escriva', 'pontos.json'), encoding='utf-8'))
    n = 0
    for p in pontos:
        t = ' '.join(p.get('paragrafos', []))
        m = RX.search(t)
        if m:
            ctx = t[max(0, m.start() - 120):m.end() + 160].replace('\n', ' ')
            e2 = bool(re.search(r'Eleazar|siete hermanos|siete hijos|madre', ctx))
            C.pista(1, G, f"São Josemaria Escrivá, {p.get('obra', '')} {p.get('rotulo') or ''} ({p['url']}): menciona os Macabeus sem citar capítulo («…{ctx}…»)" + (' — É DE 2 Mc (Eleazar / os sete irmãos)' if e2 else '') + '; SÓ INDÍCIO, original espanhol, conferir')
            n += 1
    for c in C.CAPS:
        C.ausente(c, G, 'São Josemaria Escrivá: nenhum ponto do escriva.org cita este capítulo de I Macabeus (índice do site, notas e texto; a única citação dos Macabeus é 2 Mc 6,27-28).')
    C.gravar_extras(G)
    P.registrar(G, 'São Josemaria Escrivá (escriva.org)', [], f'só pistas; nenhum capítulo de 1 Mc citado; {n} menção(ões) por nome (cap. 1)')
    print(n, 'menções')
