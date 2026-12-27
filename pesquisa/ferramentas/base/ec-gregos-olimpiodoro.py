"""Eclesiastes, grupo gregos: Olimpiodoro de Alexandria, Comentário ao Eclesiastes (PG 93, 477–628; khazarzar), pelas marcas «ΚΕΦΑΛ.».

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ec-gregos-olimpiodoro.py

Grava eclesiastes/<ccc>/base/olimpiodoro-comm-eccl.md."""
import os, sys, re, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _eclesiastes_comum as C
_s = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ec-gregos-comum.py'))
G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)
txt = '\n'.join(C.pdf_linhas('olimpiodoro-eccl.pdf'))
URL = C.khazarzar_url('Olympiodus Deacon of Alexandria_PG 93', 'Commentarii in Ecclesiasten.pdf')
m = [x.start() for x in re.finditer(r'ΚΕΦΑΛ\.', txt)]
assert len(m) == 12, len(m)
ini = [0] + m[1:]
# a divisão da edição antiga difere em dois pontos da hebraica: ΚΕΦ. Ζʹ começa em 6,11 e ΚΕΦ. ΙΒʹ em 11,10
ini[6] = txt.rfind('"', 0, txt.find('Ἀγαθὸν ὄνομα', m[6]))
ini.append(len(txt))
por = {c: txt[ini[c - 1]:ini[c]].strip() for c in range(1, 13)}
G.conferir(por)
for c, t in por.items():
    C.gravar(c, 'olimpiodoro-comm-eccl', 'Olimpiodoro de Alexandria, Comentário ao Eclesiastes',
             G.campos('Olimpiodoro, diácono de Alexandria (séc. VI)', 'Commentarii in Ecclesiasten (Ὑπομνήματα εἰς τὸν Ἐκκλησιαστήν)', f'Ecl {c}', 'PG 93, 477–628', URL,
                      'o capítulo inteiro' + (' (a partir de 1,1, com a introdução)' if c == 1 else '')), t,
             nota='Texto da «Ψηφιακή Patrologia» (khazarzar). Os números «93.NNN» são as colunas da PG. Corte pelas marcas «ΚΕΦΑΛ.» da edição, ajustado à divisão hebraica em 6/7 (6,11–12 ficaram no cap. 6) a «ΚΕΦ. ΙΒʹ» da edição começa em 11,10 (o lema junta 11,10 e 12,1) e ficou como está.')
C.finalizar()
G.registrar('ec-gregos-olimpiodoro', 'Olimpiodoro, Comentário ao Eclesiastes (PG 93)', por, 12)
