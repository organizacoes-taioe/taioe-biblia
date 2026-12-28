#!/usr/bin/env python3
"""São Lourenço de Bríndisi, Mariale (Opera omnia I): os lugares sobre a porta fechada (Ez 44,1-3). OCR do archive.org,
item operaomnia_voli_mariale_laurentiiabrundusio (brindisi_mariale_djvu.txt em cache/ezequiel).

    python3 -I -X utf8 pesquisa/ferramentas/base/ez-mod-brindisi.py
"""
import importlib.util, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import _ezequiel_comum as C
_sp = importlib.util.spec_from_file_location('M', os.path.join(AQUI, 'ez-mod-comum.py'))
M = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(M)
F = C.caminho('brindisi_mariale_djvu.txt')
L = C.ler(F).split('\n')
RX = re.compile(r'(?i)por[lt]a (haec|ter|semper )?\s*(clausa|cla-)|templ\w* Ezechielis|[Pp]orta haec clausa|[Ee]zechie\w+ legimus: Du')
feitos, partes = -1, []
for z, l in enumerate(L):
    if z > 38000 or z <= feitos or not RX.search(l + ' ' + (L[z + 1] if z + 1 < len(L) else '')):
        continue
    a, b = max(0, z - 18), min(len(L), z + 24)
    seg = re.sub(r'\n\s*\n+', '\n\n', '\n'.join(L[a:b])).strip()
    if re.search(r'[Ee]ze[ce]h', seg):
        partes.append(f'**[linhas {a + 1}–{b} do OCR]**\n\n{seg}')
        feitos = b
    if len(partes) == 8:
        break
C.gravar(44, 'brindisi-mariale', 'São Lourenço de Bríndisi, Mariale: a porta fechada (Ez 44,1-3)',
         {'Autor': 'São Lourenço de Bríndisi (1559–1619)', 'Obra': 'Mariale (Opera omnia, vol. I)', 'Passagem': f'Ez 44,1-3; {len(partes)} lugar(es)', 'Edição': 'Opera omnia I, Pádua 1928 (de memória: conferir), OCR do archive.org',
          'Fonte': 'https://archive.org/details/operaomnia_voli_mariale_laurentiiabrundusio', 'Cobre': 'janelas em volta das menções da porta fechada (corte APROXIMADO)', 'Oriental': 'não', 'Língua': 'la'},
         '\n\n'.join(partes), nota='OCR não corrigido.')
C.finalizar()
M.registrar('ez-mod-brindisi', 'São Lourenço de Bríndisi, Mariale', [44], f'{len(partes)} janelas; OCR')
print(len(partes))
