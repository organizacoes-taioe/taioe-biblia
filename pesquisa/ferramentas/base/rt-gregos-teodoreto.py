"""Teodoreto de Ciro, Quaestiones in Octateuchum: Quaestiones in Ruth (duas perguntas, PG 80, ~col. 517 ss.), por capítulo de Rute (NV).

    python3 -I -X utf8 pesquisa/ferramentas/base/rt-gregos-teodoreto.py

Usa o PDF da «Ψηφιακή Πατρολογία» (khazarzar) já usado em Juízes (cache: teodoreto-qoct.pdf, copiado de cache/juizes) e escreve
rute/<ccc>/base/teodoreto-quaestiones-in-ruth.md. O PDF segue a ed. Fernández Marcos–Sáenz-Badillos (Madri 1979), sem colunas da PG:
números soltos («313», «314»…) são páginas dessa edição (312–318).
Trecho: da linha «QUAESTIONES IN RUTH I» até o fim do PDF. Duas perguntas: I (por que se escreveu Rute; Rt 1,16-17 e 1,11-13; a bondade de Booz, Rt 2)
e II (as «censuras» a Noemi e Rute; Rt 3; Rt 4: o parente mais próximo, a sandália, a bênção dos anciãos, Obed).
Cortes por capítulo (aproximados): Rt 1 = pergunta I até «ἐδίδαξε δὲ ἡμᾶς καὶ τοῦ Βοὸζ τὴν ἀρετήν» (exclusive); Rt 2 = dali ao fim da pergunta I;
Rt 3 = pergunta II até «ἀξιάγαστα δὲ αὐτοῦ» (exclusive); Rt 4 = dali ao fim.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _rute_comum as C

URL = C.khazarzar_url('Theodoretus of Cyrrhus_PG 80-84', 'Quaestiones in Octateuchum.pdf')
C.baixar(URL, 'teodoreto-qoct.pdf', minimo=1000)
L = C.pdf_linhas('teodoreto-qoct.pdf')
a = next(i for i, l in enumerate(L) if re.match(r'^\d+\s+QUAESTIONES IN RUTH', l))
txt = '\n'.join(L[a + 1:])
m = re.search(r'(?:\d+\s+)?II\s+Ἐπιμέμφονταί', txt)
Q1, Q2 = txt[:m.start()].strip(), txt[m.start():].strip()
C1 = Q1.index('ἐδίδαξε δὲ ἡμᾶς καὶ τοῦ Βοὸζ')
C2 = Q2.index('ἀξιάγαστα δὲ αὐτοῦ')
PART = {1: ('I', 'I ' + Q1[:C1].strip(), 'o proêmio (por que se escreveu Rute: Cristo, a genealogia de Mateus, as quatro mulheres), Rt 1,16-17 e 1,11-13 (a fidelidade de Rute a Noemi)'),
        2: ('I', Q1[C1:].strip(), 'a virtude de Booz (Rt 2,8-9.11-12.14.19-20: os grãos, a refeição, a bênção de Noemi)'),
        3: ('II', Q2[:C2].strip(), 'as «censuras» a Noemi e Rute; Rt 3 (a eira, «aos pés de Booz», a castidade de Booz, o parente mais próximo)'),
        4: ('II', Q2[C2:].strip(), 'Rt 4 (a proposta ao parente mais próximo, a sandália, a declaração de Booz, a bênção dos anciãos; Raquel e Lia, Farés e Tamar; Obed, Jessé, Davi)')}
n_arq = 0
for cap in C.CAPS:
    q, corpo, ass = PART[cap]
    campos = {
        'Autor': 'Teodoreto de Ciro (c. 393–c. 460)',
        'Obra': 'Quaestiones in Octateuchum: Quaestiones in Ruth',
        'Passagem': f'Rt {cap}; pergunta {q}: {ass}',
        'Edição': 'PG 80 (as colunas não vêm no PDF); texto da ed. Fernández Marcos–Sáenz-Badillos, Madri 1979, pp. 312–318',
        'Fonte': URL,
        'Cobre': f'a parte da pergunta {q} que trata deste capítulo (corte aproximado: a pergunta {q} também fala dos capítulos vizinhos)',
        'Oriental': 'sim',
        'Língua': 'grc',
    }
    nota = ('O PDF da «Ψηφιακή Πατρολογία» (Univ. do Egeu) segue a edição moderna (1979), que pode ter direito autoral: citação curta na publicação; o texto da '
            'PG 80 (domínio público) é equivalente. Números soltos no texto (313, 314…) são páginas dessa edição, não colunas da PG. Teodoreto tem só duas perguntas '
            'sobre Rute (I e II); a divisão em capítulos é do script (a pergunta I cobre Rt 1–2; a II, Rt 3–4).')
    C.gravar(cap, 'teodoreto-quaestiones-in-ruth', 'Teodoreto de Ciro, Quaestiones in Ruth', campos, f'**[Teodoreto, Quaestiones in Ruth, pergunta {q}]**\n\n{corpo}', nota)
    n_arq += 1
    print(f'Rt {cap}: pergunta {q}, {len(corpo)} caracteres; LXX', sorted(C.pontuar(corpo).items(), key=lambda x: -x[1])[:3])
print(n_arq, 'arquivos')
C.gravar_extras('gregos-teodoreto')
C.finalizar()
