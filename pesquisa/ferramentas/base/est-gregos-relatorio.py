"""Fecha a pré-pesquisa gregos/orientais de Ester: grava base/_ausentes-gregos-obras.md (as obras sem nenhum arquivo em cada capítulo) e relatorios/relatorio-gregos.md (o sinal de que terminou).

    python3 -I -X utf8 est-gregos-relatorio.py

Lê os cabeçalhos dos arquivos de pesquisa/judite/<ccc>/base/ gravados pelos scripts est-gregos-*.py e est-ori-*.py (rodapé «Baixado») e o registro relatorios/achados-gregos.json.
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _ester_comum as C

OBRAS = [('Policarpo', 'Policarpo'), ('1–2 Clemente', 'Clemente de Roma'), ('Clemente de Alexandria', 'Clemente de Alexandria'), ('Orígenes', 'Orígenes'), ('Atanásio', 'Atanásio de Alexandria'), ('Basílio', 'Basílio'),
         ('Gregório de Nazianzo', 'Nazianzo'), ('Gregório de Nissa', 'Nissa'), ('Crisóstomo', 'Crisóstomo'), ('Cirilo de Alexandria', 'Cirilo de Alexandria'), ('Eusébio', 'Eusébio'), ('Teodoreto', 'Teodoreto'),
         ('João Damasceno', 'Damasceno'), ('Pseudo-Dionísio', 'Pseudo-Dionísio'), ('Cirilo de Jerusalém', 'Cirilo de Jerusalém'), ('Dídimo', 'Dídimo'), ('Epifânio', 'Epifânio'), ('Hermas', 'Hermas'), ('Constituições Apostólicas', 'Constituições')]
SEMFONTE = {'Policarpo': 'o trecho de Ad Phil. só em latim', 'Hermas': 'Pastor sem passagem'}
por = {c: {'g': [], 'o': []} for c in C.CAPS}
for c in C.CAPS:
    d = os.path.join(C.JOS, f'{c:03d}', 'base')
    for f in sorted(os.listdir(d)):
        if f.startswith('_') or not f.endswith('.md'):
            continue
        cab = C.ler(os.path.join(d, f))[:3000]
        m = re.search(r'^- Baixado: .*pesquisa/ferramentas/base/(est-(?:gregos|ori)-[\w-]+)\.py', cab, re.M)
        if not m:
            continue
        lg = re.search(r'^- Língua: (\S+)', cab, re.M)
        aut = re.search(r'^- Autor: (.*)$', cab, re.M).group(1)
        por[c]['o' if lg and lg.group(1) == 'syr' else 'g'].append((f, aut))
GR = 'gregos-obras'
for c in C.CAPS:
    autores = ' | '.join(a for _, a in por[c]['g'] + por[c]['o'])
    sem = [nome for nome, chave in OBRAS if chave not in autores]
    if sem:
        C.ausente(c, GR, 'Sem nenhum arquivo neste capítulo (varridas ou conferidas): ' + '; '.join(n + (f' ({SEMFONTE[n]})' if n in SEMFONTE else '') for n in sem) + '.')
C.gravar_extras(GR)
ach = json.load(open(os.path.join(C.CACHE, 'relatorios', 'achados-gregos.json'), encoding='utf-8'))
L = ['# Relatório gregos/orientais, Ester']
for a in sorted(ach, key=lambda x: x['script']):
    L.append(f"- {a['script']}: {a['obra']}; " + (f"caps {', '.join(map(str, a['caps']))} ({len(a['arquivos'])} arquivos)" if a['arquivos'] else '0 arquivos (só ausentes e pistas)') + (f"; {a['problemas']}" if a['problemas'] else '') + '.')
L.append('- est-gregos-paralelos: só `_pistas-gregos-paralelos.md`: contagem de gregos/orientais já existentes em Gn, Ex, Dt, Jz, Rt, 1 Sm, Sl, Jdt; Daniel, Jonas, Joel, 1 Macabeus, Ap sem base nesta pasta (pista). Nada copiado.')
L.append('- Fontes: os PDFs da PG vieram do cache de outros livros ou do Wayback do khazarzar (falhas e capturas truncadas em 1 MiB anotadas em cada script). A Peshitta de Ester (ETCBC, Esther) serve para achar citações em siríaco (est-ori-siriaco), além da busca por nome. Metódio (PG 18) e Hipólito (PG 10): sem pasta capturada no Wayback; pista.')
g = {c: len(por[c]['g']) for c in C.CAPS}
o = {c: len(por[c]['o']) for c in C.CAPS}
L.append('- Contagem de arquivos de gregos por capítulo (sem os orientais), cap:n — ' + '; '.join(f'{c}:{g[c]}' for c in C.CAPS) + f' (total {sum(g.values())}).')
L.append('- Contagem de arquivos orientais (siríacos), cap:n — ' + '; '.join(f'{c}:{o[c]}' for c in C.CAPS) + f' (total {sum(o.values())}).')
fracos = [c for c in C.CAPS if g[c] + o[c] <= 2]
L.append('- Capítulos fracos (até 2 arquivos no total): ' + (', '.join(f'{c} ({g[c]} gregos, {o[c]} orientais)' for c in fracos) if fracos else 'nenhum') + '. Todos os achados são PASSAGENS de máquina (janelas por nome, frase típica e LXX), não comentário: nenhum Padre grego comentou Ester. Capítulo atribuído por palavra-chave, a conferir; passagens que resumem o livro inteiro foram postas no cap. 1.')
os.makedirs(os.path.join(C.CACHE, 'relatorios'), exist_ok=True)
with open(os.path.join(C.CACHE, 'relatorios', 'relatorio-gregos.md'), 'w', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(L) + '\n')
print('\n'.join(L))
