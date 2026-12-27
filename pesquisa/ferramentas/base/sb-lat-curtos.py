"""Textos curtos do Corpus Corporum (cache): Agostinho, Speculum, «De libro Sapientiae» (idno 7313), e Isidoro, Prooemia (8215).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/sb-lat-curtos.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('sb-lat-comum')
C = T.C
L = C.cc_linhas(7313)
a = next(i for i, l in enumerate(L) if l.strip() == 'DE LIBRO SAPIENTIAE.')
b = next(i for i in range(a, len(L)) if L[i].strip() == 'DE ECCLESIASTICO.')
z = next(i for i in range(b - 1, a, -1) if L[i].startswith('Nunc jam de libro'))
intro = '\n'.join(L[a - 10:a])
corpo = '\n'.join(L[a:z])
pedacos = re.split(r'(?=\[(?:Cap\. )?[IVXL]+\.?\])', corpo)
por = {}
for p in pedacos:
    m = re.match(r'\[(?:Cap\. )?([IVXL]+)\.?\]', p)
    if m:
        por.setdefault(C.romano(m.group(1)), []).append(p.strip())
partes = [(c, (intro + '\n\n' if c == 1 else '') + '\n\n'.join(v), 'só os versículos do capítulo que Agostinho escolheu como preceitos (sem comentário)')
          for c, v in por.items()]
T.gravar('agostinho-speculum', 'Santo Agostinho (354–430)', 'Speculum, De libro Sapientiae', partes,
         C.edicao_pl(34, C.cortar(L, a - 10, z)) if False else 'PL 34, 946–948', C.cc_url(7313),
         'Florilégio de preceitos: quase só texto bíblico (latim antigo), útil para o texto, não como comentário. O cap. 1 traz a nota de Agostinho sobre o autor.')
