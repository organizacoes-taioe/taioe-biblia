"""Fecha a pré-pesquisa gregos/orientais de Esdras: grava base/_ausentes-gregos-obras.md (as obras sem nenhum arquivo em cada capítulo) e relatorios/relatorio-gregos.md (o sinal de que terminou).

    python3 -I -X utf8 esd-gregos-relatorio.py

Lê os cabeçalhos dos arquivos de pesquisa/esdras/<ccc>/base/ gravados pelos scripts esd-gregos-*.py e esd-ori-*.py (rodapé «Baixado») e o registro relatorios/achados-gregos.json.
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _esdras_comum as C

OBRAS = [('Teodoreto', 'Teodoreto'), ('Procópio', 'Procópio'), ('Crisóstomo', 'Crisóstomo'), ('Basílio', 'Basílio'), ('Gregório de Nazianzo', 'Nazianzo'), ('Gregório de Nissa', 'Nissa'),
         ('Atanásio', 'Atanásio de Alexandria'), ('Pseudo-Atanásio (Synopsis)', 'Pseudo-Atanásio'), ('Cirilo de Alexandria', 'Cirilo'), ('Orígenes', 'Orígenes'), ('Eusébio', 'Eusébio'),
         ('Hipólito', 'Hipólito'), ('Efrém, o Sírio', 'Eph'), ('Afraates', 'Aphrahat')]
SEMFONTE = {'Hipólito': 'sem fonte grega acessível (a pasta do khazarzar só tem o ANF em inglês)', 'Procópio': 'sem comentário a Esdras na PG 87', 'Teodoreto': 'sem comentário nem Quaestiones a Esdras (só o paralelo de 2 Cr 36 no cap. 1)'}
por = {c: {'g': [], 'o': []} for c in C.CAPS}
for c in C.CAPS:
    d = os.path.join(C.JOS, f'{c:03d}', 'base')
    for f in sorted(os.listdir(d)):
        if f.startswith('_') or not f.endswith('.md'):
            continue
        cab = C.ler(os.path.join(d, f))[:3000]
        m = re.search(r'^- Baixado: .*pesquisa/ferramentas/base/(esd-(?:gregos|ori)-[\w-]+)\.py', cab, re.M)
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
L = ['# Relatório gregos/orientais, Esdras']
for a in sorted(ach, key=lambda x: x['script']):
    L.append(f"- {a['script']}: {a['obra']}; " + (f"caps {', '.join(map(str, a['caps']))} ({len(a['arquivos'])} arquivos)" if a['arquivos'] else '0 arquivos (só ausentes e pistas)') + (f"; {a['problemas']}" if a['problemas'] else '') + '.')
L.append('- esd-gregos-paralelos: só `_pistas-gregos-paralelos.md`: 2 Cr 36 (e 35) e Sl 126 com a contagem de gregos/orientais que já têm base; Neemias, Ageu, Zacarias, Isaías 44–45, Jeremias 25 e 29, Daniel 9 e Dt 7 sem base nesta pasta (indicados como pista). Nada copiado.')
L.append('- Esdras A (apócrifo; 1 Esdr 3–4, os três pajens de Dario, Zorobabel e «a verdade vence»): só como pista (_pistas-gregos-*.md, cap. 2); a Synopsis do Pseudo-Atanásio o conta como causa da volta.')
L.append('- Fontes não baixadas ou truncadas: ver a coluna «problemas» de cada script; capturas do Wayback truncadas em 1 MiB são recusadas (por isso Orígenes e Eusébio usam a captura de 2023 quando a de 2024 veio truncada).')
g = {c: len(por[c]['g']) for c in C.CAPS}
o = {c: len(por[c]['o']) for c in C.CAPS}
L.append('- Contagem de arquivos de gregos por capítulo (sem os orientais), cap:n — ' + '; '.join(f'{c}:{g[c]}' for c in C.CAPS) + f' (total {sum(g.values())}).')
L.append('- Contagem de arquivos orientais (siríacos), cap:n — ' + '; '.join(f'{c}:{o[c]}' for c in C.CAPS) + f' (total {sum(o.values())}).')
fracos = [c for c in C.CAPS if g[c] + o[c] <= 2]
L.append('- Capítulos fracos (até 2 arquivos no total): ' + (', '.join(f'{c} ({g[c]} gregos, {o[c]} orientais)' for c in fracos) if fracos else 'nenhum') + '. Quase todos os achados são de máquina (janelas por palavra-chave e LXX) e de obras que citam o episódio, não de comentário a Esdras: nenhum Padre grego deixou comentário a Esdras; o grosso útil é Eusébio (Ciro e as setenta semanas), Cirilo (In XII prophetas: Zorobabel e o templo, paralelo de Esd 3 e 5–6) e Crisóstomo (Adv. Judaeos, In Danielem).')
os.makedirs(os.path.join(C.CACHE, 'relatorios'), exist_ok=True)
with open(os.path.join(C.CACHE, 'relatorios', 'relatorio-gregos.md'), 'w', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(L) + '\n')
print('\n'.join(L))
