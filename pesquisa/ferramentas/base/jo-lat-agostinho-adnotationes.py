"""Santo Agostinho, Annotationes (Adnotationes) in Iob liber unus (PL 34, 825–886; augustinus.it), por capítulo de Jó.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/jo-lat-agostinho-adnotationes.py

Cada parágrafo é «N. (cap, vv) lema + nota»; a obra vai do cap. 1 ao 39 (Agostinho cita pela Vetus Latina / LXX; conferir). Corte exato pelo (cap).
"""
import os, re, html, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jo_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'jo-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)
GRUPO = 'lat-b-agostinho'
URL = 'https://www.augustinus.it/latino/annotazioni_giobbe/annotazioni_giobbe_libro.htm'
t = C.ler(C.baixar(URL, 'aug_adn_job_libro.htm', minimo=50000), enc='windows-1252')
por = {}
for m in re.finditer(r'<P ALIGN="JUSTIFY">(.*?)</P>', t, flags=re.S | re.I):
    b = m.group(1)
    b = re.sub(r'</?I>', '_', b)
    b = re.sub(r'<FONT[^>]*>.*?</FONT>', lambda x: ' [' + html.unescape(re.sub(r'<[^>]+>', '', x.group(0))).strip() + ']', b, flags=re.S | re.I)
    b = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', b))).strip()
    mm = re.match(r'(\d+)\.\s*\((\d+),\s*([^)]*)\)\s*(.*)$', b)
    if mm:
        por.setdefault(int(mm.group(2)), []).append((mm.group(3), b))
for n in C.CAPS:
    if n not in por:
        C.ausente(n, GRUPO, 'Agostinho, Annotationes in Iob: a obra termina no cap. 39, sem nota a este capítulo')
        continue
    vv = por[n][0][0]
    campos = {'Autor': 'Santo Agostinho (354–430)', 'Obra': 'Annotationes in Iob liber unus (Adnotationes)',
              'Passagem': f'Jó {n} (nota {n}, vv. {vv}; Agostinho segue a Vetus Latina / LXX)',
              'Edição': 'PL 34, 825–886 (sem a coluna por capítulo; conferir na PL)', 'Fonte': URL,
              'Cobre': f'a nota do capítulo (vv. {vv} da numeração dele)', 'Oriental': 'não', 'Língua': 'la'}
    C.gravar(n, 'agostinho-annotationes-in-iob', 'Santo Agostinho, Annotationes in Iob', campos, '\n\n'.join(b for _, b in por[n]),
             'Obra breve (notas esparsas) que Agostinho ditou em Hipona como fichas de leitura; cada «N. (cap, vv)» = o capítulo de Jó pela numeração da Vetus Latina; _x_ = lema de Jó. Os números entre [ ] são as remissões que o augustinus.it põe em nota. ' + C.NUMERACAO)
    print(n, len(por[n]))
C.gravar_extras(GRUPO)
C.finalizar()
G.registrar(C, 'jo-lat-agostinho-adnotationes.py', 'Agostinho, Annotationes in Iob (PL 34, augustinus.it)', ['agostinho-annotationes-in-iob'], 'obra de 39 notas, uma por capítulo 1–39; sem 40–42')
