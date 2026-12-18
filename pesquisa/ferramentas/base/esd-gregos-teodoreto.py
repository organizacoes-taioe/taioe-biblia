"""Teodoreto de Ciro: NÃO há comentário nem «Quaestiones» a Esdras (as Quaestiones são sobre o Octateuco e sobre Reinos e Paralipômenos, PG 80; o comentário aos Profetas, a Daniel e a Jeremias são outros livros).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 esd-gregos-teodoreto.py

Confere no PDF «Quaestiones in libros Regnorum et Paralipomenon» (cache/2samuel/teodoreto-reg.pdf.txt, Wayback de 2024-06-19) que não há título «Εἰς τὸν Ἔσδραν» e que o nome de Esdras aparece só de passagem; varre o texto
(palavra-chave + LXX de Esdras B) e grava, no cap. 1, os trechos do comentário a 2 Paralipômenos 36 (o edito de Ciro, os setenta anos), que são o paralelo de Esd 1,1-3, como «passagens». O resto vai para ausentes e pistas
(Interpretatio in Danielem, In XII prophetas minores — Ageu e Zacarias —, In Jeremiam, In Isaiam, Historia ecclesiastica: obras não varridas aqui).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _esdras_gregos as G, _esdras_comum as C

p = os.path.join(C.RAIZ, 'cache', '2samuel', 'teodoreto-reg.pdf.txt')
t = C.ler(p)
n_tit = len(re.findall(r'ΕΙΣ ΤΟΝ ΕΣΔΡ|ΕΙΣ ΤΗΝ ΕΣΔΡ|ΕΙΣ ΤΟΝ ΕΣΔΡΑΝ', t.replace('∆', 'Δ')))
n_nome = len(re.findall(r'Ἔσδρ|Ἐσδρ|Ἔσρ', t))
print('títulos «Εἰς τὸν Ἔσδραν»:', n_tit, '; menções a Esdras:', n_nome)
GR = 'gregos-teodoreto'
AUT = {'Teodoreto': 'Teodoreto de Ciro (c. 393–c. 460)'}
VOL = {'Teodoreto': '80'}
url = C.khazarzar_url('Theodoret of Cyrrhus_PG 80-84', 'Quaestiones in libros Regnorum et Paralipomenon.pdf') + ' (fora do ar; Wayback: http://web.archive.org/web/20240619112846id_/http://khazarzar.skeptik.net/pgm/PG_Migne/Theodoret%20of%20Cyrrhus_PG%2080-84/Quaestiones%20in%20libros%20Regnorum%20et%20Paralipomenon.pdf)'
nota = ('Teodoreto não comenta Esdras. Estes trechos são do comentário corrido a II Paralipômenos (Quaestiones in Regna et Paralipomena), nos pontos em que ele fala de Ciro, dos setenta anos de Jeremias e da volta, '
        'isto é, o paralelo de 2 Cr 36,22-23 = Esd 1,1-3. Trechos de máquina; hifens e espaços no meio de palavras são da digitação; as marcas «80.xxx» são colunas da PG. Ler o contexto no PDF.')
arquivos, tem, A_HITS = G.varrer([(t, 'Teodoreto', 'Quaestiones in libros Regnorum et Paralipomenon (comentário a II Paralipômenos)', url)], GR, 'teodoreto', AUT, VOL, nota=nota)
for cap in C.CAPS:
    C.ausente(cap, GR, f'Teodoreto de Ciro: não há comentário nem «Quaestiones» a Esdras (a coleção PG 80 cobre Octateuco, Reinos e Paralipômenos; {n_tit} títulos «Εἰς τὸν Ἔσδραν» no PDF de Reinos e Paralipômenos).')
C.pista(1, GR, 'Teodoreto, Interpretatio in Isaiam (PG 81; Is 44,28–45,13, Ciro «meu pastor» e «ungido»), In Jeremiam (Jr 25,11-12 e 29,10, os setenta anos) e Interpretatio in Danielem (PG 81; Dn 9, setenta semanas: início no edito de Ciro ou de Artaxerxes): obras não varridas aqui.')
C.pista(5, GR, 'Teodoreto, Interpretatio in XII prophetas minores (PG 81), sobre Ageu e Zacarias 1–8: Zorobabel, Josué filho de Josedec e a reconstrução do templo (Esd 5,1-2; 6,14); obra não varrida aqui (seus capítulos têm base própria em Ageu e Zacarias).')
C.pista(7, GR, 'Teodoreto, Historia ecclesiastica I (PG 82) e Haereticarum fabularum compendium V: Esdras e o cânon; Graecarum affectionum curatio II,?: Esdras como reunidor dos livros (lenda de 4 Esd 14): indicação de memória, a conferir.')
C.gravar_extras(GR)
C.finalizar()
G.registrar('esd-gregos-teodoreto', 'Teodoreto de Ciro: sem comentário a Esdras; só passagens do comentário a 2 Par 36 (Ciro)', sorted(tem), arquivos,
            'não há comentário a Esdras; os trechos do cap. 1 são o paralelo de 2 Cr 36; obras sobre Profetas, Daniel e Jeremias não varridas')
