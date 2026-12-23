"""Fecha a pré-pesquisa gregos/orientais de II Macabeus: grava base/_ausentes-gregos-obras.md (as obras sem nenhum arquivo em cada capítulo) e relatorios/relatorio-gregos.md (o sinal de que terminou).

    python3 -I -X utf8 2mc-gregos-relatorio.py

Lê os cabeçalhos dos arquivos de pesquisa/2macabeus/<ccc>/base/ gravados pelos scripts 2mc-gregos-*.py e 2mc-ori-*.py (rodapé «Baixado») e o registro relatorios/achados-gregos.json.
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2macabeus_comum as C

OBRAS = [('Policarpo', 'Policarpo'), ('1–2 Clemente', 'Clemente de Roma'), ('Clemente de Alexandria', 'Clemente de Alexandria'), ('Orígenes', 'Orígenes'), ('Atanásio', 'Atanásio de Alexandria'), ('Basílio', 'Basílio'),
         ('Gregório de Nazianzo', 'Nazianzo'), ('Gregório de Nissa', 'Nissa'), ('Crisóstomo', 'Crisóstomo'), ('Cirilo de Alexandria', 'Cirilo de Alexandria'), ('Eusébio', 'Eusébio'), ('Teodoreto', 'Teodoreto'),
         ('João Damasceno', 'Damasceno'), ('Pseudo-Dionísio', 'Pseudo-Dionísio'), ('Cirilo de Jerusalém', 'Cirilo de Jerusalém'), ('Dídimo', 'Dídimo'), ('Epifânio', 'Epifânio'), ('Hermas', 'Hermas'), ('Constituições Apostólicas', 'Constituições'),
         ('Justino', 'Justino'), ('Irineu', 'Irineu'), ('Teófilo de Antioquia', 'Teófilo'), ('Taciano', 'Taciano'), ('Atenágoras', 'Atenágoras'), ('Gregório Taumaturgo', 'Taumaturgo'), ('Hesíquio', 'Hesíquio'),
         ('Severiano', 'Severiano'), ('Macário', 'Macário'), ('Evágrio', 'Evágrio'), ('Júlio Africano', 'Africano'), ('Nemésio', 'Nemésio'), ('Asterio', 'Asterio'), ('Pedro de Alexandria', 'Pedro'), ('Cronistas', 'Cronistas')]
SEMFONTE = {'Policarpo': 'o trecho de Ad Phil. só em latim', 'Hermas': 'Pastor sem passagem'}
por = {c: {'g': [], 'o': []} for c in C.CAPS}
for c in C.CAPS:
    d = os.path.join(C.JOS, f'{c:03d}', 'base')
    for f in sorted(os.listdir(d)):
        if f.startswith('_') or not f.endswith('.md'):
            continue
        cab = C.ler(os.path.join(d, f))[:3000]
        m = re.search(r'^- Baixado: .*pesquisa/ferramentas/base/(2mc-(?:gregos|ori)-[\w-]+)\.py', cab, re.M)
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
EXTRA_FONTES = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '2mc-gregos-relatorio-fontes.txt'), encoding='utf-8').read().strip()
ach = json.load(open(os.path.join(C.CACHE, 'relatorios', 'achados-gregos.json'), encoding='utf-8'))
L = ['# Relatório gregos/orientais, II Macabeus']
for a in sorted(ach, key=lambda x: x['script']):
    L.append(f"- {a['script']}: {a['obra']}; " + (f"caps {', '.join(map(str, a['caps']))} ({len(a['arquivos'])} arquivos)" if a['arquivos'] else '0 arquivos (só ausentes e pistas)') + (f"; {a['problemas']}" if a['problemas'] else '') + '.')
L.append('- 2mc-gregos-paralelos: só `_pistas-gregos-paralelos.md` (1 Mc, 4 Mc, Hb 11,35, Dn, Tb 12,12, 1 Cor 15,29, Jo 10,22, Ap 5,8 e 6,9, Orígenes, De oratione 11, e os Padres sobre a oração pelos mortos): nada copiado.')
L.append(EXTRA_FONTES)
g = {c: len(por[c]['g']) for c in C.CAPS}
o = {c: len(por[c]['o']) for c in C.CAPS}
L.append('- Contagem de arquivos de gregos por capítulo (sem os orientais), cap:n — ' + '; '.join(f'{c}:{g[c]}' for c in C.CAPS) + f' (total {sum(g.values())}).')
L.append('- Contagem de arquivos orientais (siríacos), cap:n — ' + '; '.join(f'{c}:{o[c]}' for c in C.CAPS) + f' (total {sum(o.values())}).')
fracos = [c for c in C.CAPS if g[c] + o[c] <= 2]
L.append('- Capítulos fracos (até 2 arquivos no total): ' + (', '.join(f'{c} ({g[c]} gregos, {o[c]} orientais)' for c in fracos) if fracos else 'nenhum') + '. Todos os achados são PASSAGENS de máquina (janelas por nome, frase típica e LXX), não comentário: nenhum Padre grego comentou II Macabeus. Falsos positivos prováveis: «Macabeus» que são os sete irmãos e Eleazar (2 Mc 6-7), Antíoco em Dn 8 e 11 (o capítulo 1 recebe tudo o que é geral), Nicanor também de 2 Mc 14-15, Simão/Demétrio/Jônatas homônimos; as passagens descartadas por contexto estão contadas em `_pistas-gregos-<autor>.md` do cap. 1. Capítulo atribuído por palavra-chave, a conferir; passagens que resumem o livro inteiro foram postas no cap. 1.')
os.makedirs(os.path.join(C.CACHE, 'relatorios'), exist_ok=True)
with open(os.path.join(C.CACHE, 'relatorios', 'relatorio-gregos.md'), 'w', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(L) + '\n')
print('\n'.join(L))
