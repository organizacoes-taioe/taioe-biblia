"""São Josemaria Escrivá e o Levítico: pistas por capítulo. Grupo `modernos-escriva`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/lv-mod-escriva.py

Duas fontes (só pistas: número do ponto, obra, endereço do escriva.org; sem copiar o texto):
 1. as citações explícitas do Levítico: `pesquisa/fontes/escriva-indice.md` (índice bíblico do site; Lv 6,12 em Cartas II, Carta 6, n. 10; Lv 22,20 em Amigos de Deus 55)
    e `cache/base/escriva/citacoes.json` do repositório principal (as mesmas duas, mais a nota «Lev XXII, 20»);
 2. varredura por palavra-chave em espanhol dos 4.546 pontos do corpus (`cache/base/escriva/pontos.json`; pontos de Camino, Surco, Forja, Es Cristo que pasa, Amigos de Dios,
    Cartas, Conversaciones…): leproso, chivo expiatorio, año jubilar, primicias, holocausto… SÓ INDÍCIO DE TEMA (não é citação do Levítico): conferir à mão.
Corpus no repositório principal (fora do worktree): ~/Geremias/Software MEU/taioe/biblia/pesquisa/cache/base/escriva/pontos.json.
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _levitico_comum as C

G = 'modernos-escriva'
PONTOS = os.path.expanduser('~/Geremias/Software MEU/taioe/biblia/pesquisa/cache/base/escriva/pontos.json')
KW = {
    11: r'animales (puros|impuros)|alimentos impuros',
    12: r'purificaci[oó]n de (nuestra )?se[nñ]ora|presentaci[oó]n .{0,30}templo|dos tortolitas|par de tórtolas|un par de palominos',
    13: r'\blepros[oa]s?\b|\blepra\b',
    14: r'\blepros[oa]s?\b.{0,80}(sacerdote|purific|curad)|mu[eé]strate al sacerdote|mostraos a los sacerdotes',
    16: r'chivo expiatorio|d[ií]a de la expiaci[oó]n|sumo sacerdote.{0,60}santo de los santos|santo de los santos',
    17: r'comer(ás)? sangre|la vida de la carne est[aá] en la sangre',
    19: r'sed santos|seréis santos|ser[eé]is santos|amar[aá]s a tu pr[oó]jimo|no odiar[aá]s a tu hermano|no guardar[aá]s rencor',
    23: r'fiesta de los tabern[aá]culos|primicias de la mies|a[nñ]o jubilar|pascua .{0,20}primicias',
    25: r'a[nñ]o jubilar|a[nñ]o sab[aá]tico|a[nñ]o del jubileo|\bjubileo\b',
    26: r'andar[eé] en medio de vosotros|ser[eé] vuestro Dios',
    27: r'diezmos?\b|primicias',
}


def indice():
    out, cap, em = {}, None, False
    for l in open(os.path.join(C.RAIZ, 'fontes', 'escriva-indice.md'), encoding='utf-8'):
        if l.startswith('## '):
            em = l.strip() == '## Levítico'
        elif em and l.startswith('### Levítico '):
            cap = int(l.split()[-1])
        elif em and cap and l.startswith('- '):
            out.setdefault(cap, []).append(l[2:].strip())
    return out


def main():
    idx = indice()
    for cap, ls in idx.items():
        for l in ls:
            C.pista(cap, G, f'São Josemaria Escrivá, Lv {cap},{l} (índice bíblico do escriva.org: citação explícita; direito autoral, autorização do Opus Dei: só a pista, com o link)')
    if not os.path.exists(PONTOS):
        print('sem corpus em', PONTOS)
    else:
        pts = json.load(open(PONTOS, encoding='utf-8'))
        n = 0
        for cap, rx in KW.items():
            r = re.compile(rx, re.I)
            ach = []
            for x in pts:
                t = ' '.join(x['paragrafos'])
                if r.search(t):
                    ach.append(x)
            for x in ach[:8]:
                m = r.search(' '.join(x['paragrafos']))
                C.pista(cap, G, f"Escrivá, {x.get('obra') or '?'}, ponto {x['rotulo']}: palavra-chave «{m.group(0)[:40]}» (só indício de tema; conferir) — {x['url']}")
                n += 1
            if len(ach) > 8:
                C.pista(cap, G, f'(mais {len(ach) - 8} pontos do corpus com a mesma palavra-chave, não listados)')
        print(n, 'pistas por palavra-chave')
    for cap in C.CAPS:
        if cap not in idx:
            C.ausente(cap, G, f'Escrivá: nenhuma citação explícita de Lv {cap} (índice bíblico do escriva.org: só Lv 6,12 e 22,20).')
    C.gravar_extras(G)
    C.finalizar()


if __name__ == '__main__':
    main()
