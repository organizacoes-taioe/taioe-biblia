"""São Josemaria Escrivá e Juízes: pistas por capítulo. Grupo `modernos-escriva`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/jz-mod-escriva.py

Duas fontes (só pistas: número do ponto, obra, endereço do escriva.org; sem copiar o texto):
 1. as citações explícitas de Juízes: `pesquisa/fontes/escriva-indice.md` (índice bíblico do site) e `cache/base/escriva/citacoes.json`: NENHUMA (o índice
    não tem a seção «Juízes»; nenhum livro «jz» em citacoes.json);
 2. varredura por nome em espanhol dos 4.546 pontos do corpus (`cache/base/escriva/pontos.json`; Camino, Surco, Forja, Es Cristo que pasa, Amigos de Dios,
    Cartas, Conversaciones…): Sansón, Gedeón, Dalila, Jefté, Débora, Jael, Sísara, Abimelec, Barac, Manoa, el vellocino, «libro de los Jueces». SÓ INDÍCIO (não é citação).
Corpus no repositório principal (fora do worktree): ~/Geremias/Software MEU/taioe/biblia/pesquisa/cache/base/escriva/pontos.json.
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _juizes_comum as C

G = 'modernos-escriva'
PONTOS = os.path.expanduser('~/Geremias/Software MEU/taioe/biblia/pesquisa/cache/base/escriva/pontos.json')
KW = {
    4: r'\bD[eé]bora\b|\bJael\b|S[ií]sara|\bBarac\b',
    6: r'\bGede[oó]n\b|vellocino',
    11: r'\bJeft[eé]\b',
    13: r'\bManoa\b|\bManué\b',
    16: r'\bSans[oó]n\b|\bDalila\b',
    9: r'\bAbimelec\b|\bJot[aá]n\b',
}
EXTRA = r'libro de los Jueces|los Jueces de Israel|\bjueces de Israel'


def indice():
    out, cap, em = {}, None, False
    for l in open(os.path.join(C.RAIZ, 'fontes', 'escriva-indice.md'), encoding='utf-8'):
        if l.startswith('## '):
            em = l.strip() == '## Juízes'
        elif em and l.startswith('### Juízes '):
            cap = int(l.split()[-1])
        elif em and cap and l.startswith('- '):
            out.setdefault(cap, []).append(l[2:].strip())
    return out


def main():
    idx = indice()
    for cap, ls in idx.items():
        for l in ls:
            C.pista(cap, G, f'São Josemaria Escrivá, Jz {cap},{l} (índice bíblico do escriva.org: citação explícita; direito autoral: só a pista, com o link)')
    if not os.path.exists(PONTOS):
        print('sem corpus em', PONTOS)
    else:
        pts = json.load(open(PONTOS, encoding='utf-8'))
        n = 0
        for cap, rx in KW.items():
            r = re.compile(rx)
            ach = [x for x in pts if r.search(' '.join(x['paragrafos']))]
            for x in ach[:8]:
                m = r.search(' '.join(x['paragrafos']))
                C.pista(cap, G, f"Escrivá, {x.get('obra') or '?'}, ponto {x['rotulo']}: menciona «{m.group(0)[:40]}» (só indício de tema, sem citar Jz; conferir) — {x['url']}")
                n += 1
        r = re.compile(EXTRA)
        for x in pts:
            if r.search(' '.join(x['paragrafos'])):
                C.pista(1, G, f"Escrivá, {x.get('obra') or '?'}, ponto {x['rotulo']}: fala dos «Jueces» de Israel (livro inteiro; conferir) — {x['url']}")
                n += 1
        print(n, 'pistas por nome')
    for cap in C.CAPS:
        if cap not in idx:
            C.ausente(cap, G, f'Escrivá: nenhuma citação explícita de Jz {cap} (o índice bíblico do escriva.org não traz o livro de Juízes).')
    C.gravar_extras(G)
    C.finalizar()


if __name__ == '__main__':
    main()
