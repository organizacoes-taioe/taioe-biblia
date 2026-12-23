"""Pedro de Blois (c. 1135–c. 1211), Compendium in Iob (ao rei Henrique II; PL 207, 795–826; OCR do archive.org patrologiaecursu0207mign), por capítulo de Jó.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/jo-lat-pedro-blois.py

Não é comentário corrido: resume a vida de Jó e comenta só alguns pontos, com títulos «Cap. I», «Cap. III» e «Cap. XLII» no texto. Dedicatória e Cap. I (com Jó 2:
dividido por vocabulário da NV, aproximado) → Jó 1 e 2; «Cap. III» → Jó 3; «Cap. XLII» → Jó 42 (os outros capítulos de Jó ele não trata).
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jo_comum as C
_sp = importlib.util.spec_from_file_location('H', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'jo-lat-comum.py'))
H = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(H)
URL = 'https://archive.org/details/patrologiaecursu0207mign'
GRUPO = 'lat-b-blois'
p = C.baixar('https://archive.org/download/patrologiaecursu0207mign/patrologiaecursu0207mign_djvu.txt', 'pl207_djvu.txt', minimo=1000000)
L = C.ler(p).split('\n')
a0 = next(i for i in range(64800, 65000) if re.match(r'^\s*COMPENDIUM IN JOB\.\s*$', L[i]) and 'AD HENRICUM' in ' '.join(L[i:i + 4]))
c1 = next(i for i in range(a0, a0 + 400) if re.match(r'^\s*Cap\. I\. Vir erat', L[i]))
c3 = next(i for i in range(c1, c1 + 3000) if re.match(r'^\s*Ca[rp]\. III\. Post haec', L[i]))
c42 = next(i for i in range(c3, c3 + 300) if re.match(r'^\s*Cap\. XLII\.', L[i]))
fim = next(i for i in range(c42 + 20, c42 + 300) if re.match(r'^\s*(PETRI BLESENSIS OPUSCULA|CONTRA PERFIDIAM)', L[i]))
cad, bl = H.cortar_vocab(C, L, c1, c3, N=2, tam=25)
por = H.por_capitulo(bl, cad)
corte = {1: (a0, por[1][1] if 1 in por else c3), 3: (c3, c42), 42: (c42, fim)}
if 2 in por:
    corte[2] = por[2]
print(a0, c1, c3, c42, fim, {k: v for k, v in corte.items()})
for cap, (a, b) in sorted(corte.items()):
    corpo = re.sub(r'\n{3,}', '\n\n', '\n'.join(L[a:b]).strip('\n'))
    campos = {'Autor': 'Pedro de Blois (c. 1135–c. 1211)', 'Obra': 'Compendium in Iob' + (' (com a dedicatória a Henrique II)' if cap == 1 else ''),
              'Passagem': f'Jó {cap}' + (' (a vida de Jó resumida; só alguns versículos comentados)' if cap in (1, 2) else ''),
              'Edição': 'PL 207, 795–826 (Migne; OCR do archive.org)', 'Fonte': URL,
              'Cobre': 'não é comentário corrido: resumo da vida de Jó com reflexões; ' + {1: 'os caps. 1–2 (corte entre 1 e 2 aproximado)', 2: 'o fim dos caps. 1–2 (corte aproximado)', 3: 'o parágrafo «Cap. III. Post haec aperuit Job os suum»', 42: 'o fecho «Cap. XLII. Dominus autem benedixit»'}[cap],
              'Oriental': 'não', 'Língua': 'la'}
    C.gravar(cap, 'pedro-de-blois-compendium-in-iob', 'Pedro de Blois, Compendium in Iob', campos, corpo,
             'OCR ruim (notas de rodapé de Migne e colunas misturadas); conferir antes de citar. O Compendium só trata dos caps. 1–3 e 42 por título; os demais capítulos de Jó ele resume sem título. ' + C.NUMERACAO)
for c in C.CAPS:
    if c not in corte and 4 <= c <= 41:
        C.ausente(c, GRUPO, 'Pedro de Blois, Compendium in Iob: não comenta este capítulo (só os caps. 1–3 e 42 têm título)')
C.gravar_extras(GRUPO)
C.finalizar()
H.registrar(C, 'jo-lat-pedro-blois.py', 'Pedro de Blois, Compendium in Iob (PL 207, archive.org patrologiaecursu0207mign, l. %d–%d)' % (a0, fim), ['pedro-de-blois-compendium-in-iob'], 'resumo, não comentário corrido: só os caps. 1–3 e 42; corte 1/2 aproximado')
