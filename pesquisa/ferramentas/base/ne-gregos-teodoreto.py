"""Teodoreto de Ciro: NÃO há comentário nem «Quaestiones» a Esdras-Neemias (as Quaestiones são sobre o Octateuco e sobre Reinos e Paralipômenos, PG 80; o comentário aos Profetas, a Daniel e a Jeremias são outros livros).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 ne-gregos-teodoreto.py

Confere no PDF «Quaestiones in libros Regnorum et Paralipomenon» (cache/2samuel/teodoreto-reg.pdf.txt, Wayback de 2024-06-19) que não há título «Εἰς τὸν Ἔσδραν/Νεεμίαν» e que o nome de Neemias aparece só de passagem; varre o texto
(palavra-chave + LXX de Neemias) e grava o que achar como «passagens». O resto vai para ausentes e pistas
(Interpretatio in Danielem, In XII prophetas minores, In Jeremiam, In Isaiam, Historia ecclesiastica: obras não varridas aqui).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _neemias_gregos as G, _neemias_comum as C

p = os.path.join(C.RAIZ, 'cache', '2samuel', 'teodoreto-reg.pdf.txt')
t = C.ler(p)
n_tit = len(re.findall(r'ΕΙΣ ΤΟΝ ΝΕΕΜ|ΕΙΣ ΤΗΝ ΝΕΕΜ|ΕΙΣ ΤΟΝ ΕΣΔΡ', t.replace('∆', 'Δ')))
n_nome = len(re.findall(r'Νεεμ|Ἔσδρ|Ἐσδρ', t))
print('títulos «Εἰς τὸν Νεεμίαν/Ἔσδραν»:', n_tit, '; menções a Neemias/Esdras:', n_nome)
GR = 'gregos-teodoreto'
AUT = {'Teodoreto': 'Teodoreto de Ciro (c. 393–c. 460)'}
VOL = {'Teodoreto': '80'}
url = C.khazarzar_url('Theodoret of Cyrrhus_PG 80-84', 'Quaestiones in libros Regnorum et Paralipomenon.pdf') + ' (fora do ar; Wayback: http://web.archive.org/web/20240619112846id_/http://khazarzar.skeptik.net/pgm/PG_Migne/Theodoret%20of%20Cyrrhus_PG%2080-84/Quaestiones%20in%20libros%20Regnorum%20et%20Paralipomenon.pdf)'
nota = ('Teodoreto não comenta Neemias. Se houver trechos, são do comentário corrido às Quaestiones in Regna et Paralipomena, em pontos que tocam o muro, o sábado ou as mulheres estrangeiras (palavra-chave de máquina). '
        'Hifens e espaços no meio de palavras são da digitação; as marcas «80.xxx» são colunas da PG. Ler o contexto no PDF.')
arquivos, tem, A_HITS = G.varrer([(t, 'Teodoreto', 'Quaestiones in libros Regnorum et Paralipomenon', url)], GR, 'teodoreto', AUT, VOL, nota=nota)
for cap in C.CAPS:
    C.ausente(cap, GR, f'Teodoreto de Ciro: não há comentário nem «Quaestiones» a Neemias (a coleção PG 80 cobre Octateuco, Reinos e Paralipômenos; {n_tit} títulos «Εἰς τὸν Νεεμίαν/Ἔσδραν» no PDF de Reinos e Paralipômenos).')
C.pista(2, GR, 'Teodoreto, Interpretatio in Isaiam (PG 81; Is 58,12 «edificador de muros»; Is 60,10) e Interpretatio in Danielem (PG 81; Dn 9, as setenta semanas desde a ordem de reconstruir Jerusalém: Ne 2,1-8 ou Esd 7): obras não varridas aqui.')
C.pista(13, GR, 'Teodoreto, Interpretatio in XII prophetas minores (PG 81), sobre Malaquias (2,10-16: casamentos mistos e divórcio, paralelo de Ne 13,23-27) e Interpretatio in Jeremiam (Jr 17,19-27, o sábado): obras não varridas aqui (indicação de memória, a conferir).')
C.pista(8, GR, 'Teodoreto, Graecarum affectionum curatio e Historia ecclesiastica I: Esdras como reunidor dos livros (lenda de 4 Esd 14), ligada à leitura da Lei de Ne 8: indicação de memória, a conferir.')
C.gravar_extras(GR)
C.finalizar()
G.registrar('ne-gregos-teodoreto', 'Teodoreto de Ciro: sem comentário a Neemias; varredura das Quaestiones in Regna et Paralipomena', sorted(tem), arquivos,
            'não há comentário a Neemias; obras sobre Profetas, Daniel e Jeremias não varridas')
