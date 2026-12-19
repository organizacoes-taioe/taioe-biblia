"""Fecha a pré-pesquisa gregos/orientais de Tobias: grava base/_ausentes-gregos-obras.md (as obras sem nenhum arquivo em cada capítulo) e relatorios/relatorio-gregos.md (o sinal de que terminou).

    python3 -I -X utf8 tb-gregos-relatorio.py

Lê os cabeçalhos dos arquivos de pesquisa/tobias/<ccc>/base/ gravados pelos scripts tb-gregos-*.py e tb-ori-*.py (rodapé «Baixado») e o registro relatorios/achados-gregos.json.
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _tobias_comum as C

OBRAS = [('Policarpo', 'Policarpo'), ('1–2 Clemente', 'Clemente de Roma'), ('Clemente de Alexandria', 'Clemente de Alexandria'), ('Orígenes', 'Orígenes'), ('Atanásio', 'Atanásio de Alexandria'), ('Basílio', 'Basílio'),
         ('Gregório de Nazianzo', 'Nazianzo'), ('Gregório de Nissa', 'Nissa'), ('Crisóstomo', 'Crisóstomo'), ('Cirilo de Alexandria', 'Cirilo de Alexandria'), ('Eusébio', 'Eusébio'), ('Teodoreto', 'Teodoreto'),
         ('João Damasceno', 'Damasceno'), ('Pseudo-Dionísio', 'Pseudo-Dionísio'), ('Cirilo de Jerusalém', 'Cirilo de Jerusalém'), ('Dídimo', 'Dídimo'), ('Epifânio', 'Epifânio'), ('Hermas', 'Hermas'), ('Constituições Apostólicas', 'Constituições')]
SEMFONTE = {'Policarpo': 'o trecho de Tb 4,10 em Ad Phil. 10,2 só sobrevive em latim', 'Hermas': 'Pastor sem passagem'}
por = {c: {'g': [], 'o': []} for c in C.CAPS}
for c in C.CAPS:
    d = os.path.join(C.JOS, f'{c:03d}', 'base')
    for f in sorted(os.listdir(d)):
        if f.startswith('_') or not f.endswith('.md'):
            continue
        cab = C.ler(os.path.join(d, f))[:3000]
        m = re.search(r'^- Baixado: .*pesquisa/ferramentas/base/(tb-(?:gregos|ori)-[\w-]+)\.py', cab, re.M)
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
L = ['# Relatório gregos/orientais, Tobias']
for a in sorted(ach, key=lambda x: x['script']):
    L.append(f"- {a['script']}: {a['obra']}; " + (f"caps {', '.join(map(str, a['caps']))} ({len(a['arquivos'])} arquivos)" if a['arquivos'] else '0 arquivos (só ausentes e pistas)') + (f"; {a['problemas']}" if a['problemas'] else '') + '.')
L.append('- tb-gregos-paralelos: só `_pistas-gregos-paralelos.md`: Gn 2, 24 e 29, Ex 20 e 23, Dt 14-15 e 26, Lv 21-22, Nm 19 e Sl 34, 91, 145-148 com a contagem de gregos/orientais que já têm base; Jó, Pr, Eclo, Is, Jn, Na, Am, Mt, Lc, Jo, At, Ap, Enoque sem base nesta pasta (pista). Nada copiado.')
L.append('- Fontes: os PDFs da PG vieram do cache de outros livros ou do Wayback do khazarzar (falhas e capturas truncadas em 1 MiB anotadas em cada script). Não há Peshitta de Tobias no ETCBC: a busca siríaca é só por NOME (tb-ori-siriaco).')
L.append('- Falhou: Dídimo, Commentarii in Job (captura do Wayback truncada em 1 MiB; recusada). Policarpo, Ad Phil. 10,2 (Tb 4,10; 12,9) não tem o grego (perdido; só latim): pista; a Didaqué (1,2; 4,5-8) não está na PG do khazarzar: pista. Os PDFs da PG de Gregório de Nissa, Nazianzo, Basílio, Cirilo de Alexandria, Teodoreto, Pseudo-Dionísio e Damasceno foram varridos e NÃO trouxeram passagem de Tobias (ficam em _ausentes-gregos-<autor>.md).')
L.append('- Achados mais fortes (conferir no texto): Orígenes, De oratione 11 e 14 (Rafael e os sete anjos, Tb 12,12-15; caps 3, 7 e 12) e Contra Celsum (o «segredo do rei», Tb 12,7, citado como «escrito em Tobit»); Atanásio, Apologia contra Arianos 11 (Tb 12,7), Ep. festal 39 (Tobias entre os livros «lidos», não do cânon) e Synopsis scripturae sacrae (resumo capítulo a capítulo de Tobias: Aiacar, Sara, Asmodeu, Ragüel, os dez talentos); Clemente de Alexandria, Stromata I 21,124 (o livro inteiro resumido) e Fragmenta (sete anjos em Tobias); 2 Clemente 16,4 (Tb 4,10; 12,8-9); Crisóstomo (De Acta, In Phil., Ecl. ex div. hom.: «ἐλεημοσύνη ἐκ θανάτου ῥύεται»; Ad pop. Ant. e In Ps.: «ὃ μισεῖς, ἄλλῳ μὴ ποιήσῃς», Tb 4,15); Constituições Apostólicas (Tb 4,15); Cirilo de Jerusalém, Anfilóquio e Epifânio (listas do cânon sem Tobias, só ausência).')
L.append('- Siríaco: a busca é só por nome (sem Peshitta de Tobias para achar citações); Raguel foi descartado (também é Jetro/Reuel); sobram Tobias de Edessa (Doutrina de Addai, Crônica de Zuqnin), provável falso positivo, e uma menção em bar Hebreu. Efrém e Afraates: nenhuma menção a Tobit no corpus; fora da comunhão: só com «Uso: só pista».')
g = {c: len(por[c]['g']) for c in C.CAPS}
o = {c: len(por[c]['o']) for c in C.CAPS}
L.append('- Contagem de arquivos de gregos por capítulo (sem os orientais), cap:n — ' + '; '.join(f'{c}:{g[c]}' for c in C.CAPS) + f' (total {sum(g.values())}).')
L.append('- Contagem de arquivos orientais (siríacos), cap:n — ' + '; '.join(f'{c}:{o[c]}' for c in C.CAPS) + f' (total {sum(o.values())}).')
fracos = [c for c in C.CAPS if g[c] + o[c] <= 2]
L.append('- Capítulos fracos (até 2 arquivos no total): ' + (', '.join(f'{c} ({g[c]} gregos, {o[c]} orientais)' for c in fracos) if fracos else 'nenhum') + '. Todos os achados são PASSAGENS de máquina (janelas por nome, frase típica e LXX), não comentário: nenhum Padre grego comentou Tobias. Capítulo atribuído por palavra-chave, a conferir; passagens que resumem o livro inteiro foram postas no cap. 1.')
os.makedirs(os.path.join(C.CACHE, 'relatorios'), exist_ok=True)
with open(os.path.join(C.CACHE, 'relatorios', 'relatorio-gregos.md'), 'w', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(L) + '\n')
print('\n'.join(L))
