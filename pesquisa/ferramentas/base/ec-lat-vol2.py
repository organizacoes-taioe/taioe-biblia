"""Salônio (PL 53) e Bossuet (1732) sobre o Eclesiastes, em OCR do archive.org, por capítulo (linhas achadas por lema).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ec-lat-vol2.py
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _eclesiastes_comum as C
_sp = importlib.util.spec_from_file_location('H', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ec-lat-comum.py'))
H = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(H)


def obra(nome, ident, arq, trechos, autor, titulo, edicao, nota, probl, cobre='o capítulo inteiro'):
    p = C.baixar(f'https://archive.org/download/{ident}/{ident}_djvu.txt', arq, minimo=100000)
    L = C.ler(p).split('\n')
    for cap, (a, b) in sorted(trechos.items()):
        corpo = '\n'.join(l.rstrip() for l in L[a:b] if l.strip() and 'Digitized' not in l)
        campos = {'Autor': autor, 'Obra': titulo, 'Passagem': f'Ecl {cap}', 'Edição': edicao,
                  'Fonte': f'https://archive.org/details/{ident}', 'Cobre': cobre, 'Oriental': 'não', 'Língua': 'la'}
        C.gravar(cap, nome, f'{autor.split(" (")[0]}, {titulo}', campos, corpo, nota + ' ' + C.NUMERACAO)
        ls = [l for l in corpo.split('\n') if len(l) > 15]
        print(f'  {cap} {len(corpo)} | {" ".join(ls[:2])[:100]} ... {" ".join(ls[-2:])[-90:]}')
    H.registrar(C, 'ec-lat-vol2.py ' + nome, f'{titulo} (archive.org {ident})', [nome], probl)
    print(nome, sorted(trechos))


def seguidos(ini, fim):
    cs = sorted(ini)
    return {c: (ini[c], ini[cs[k + 1]] if k + 1 < len(cs) else fim) for k, c in enumerate(cs)}


# --- Salônio (linhas contadas a partir de 1 no grep; -1 aqui)
s = seguidos({c: i - 1 for c, i in {1: 78097, 2: 78377, 3: 78462, 4: 78749, 5: 78929, 6: 78944, 7: 78990, 8: 79133, 9: 79196,
                                   10: 79261, 11: 79347, 12: 79418}.items()}, 79600)
fim = next(i for i, l in enumerate(C.ler(C.baixar('', 'pl53_1847_djvu.txt')).split('\n')) if l.startswith('CERETII'))
s[11], s[12] = (79346, 79540), (79417, fim)
obra('salonio-in-ecclesiasten-expositio-mystica', 'bim_early-english-books-1641-1700_1847_53', 'pl53_1847_djvu.txt', s, 'Salônio de Genebra (atribuída; séc. V)',
     'In Ecclesiasten expositio mystica', 'PL 53, 993 ss. (Paris, 1847)',
     'OCR da PL 53, com colunas que às vezes se intercalam (os trechos dos caps. 10–12 se sobrepõem um pouco): conferir na imagem. '
     'O texto é quase o mesmo das Quaestiones de Honório (a atribuição a Salônio é discutida).',
     'OCR; colunas intercaladas nos caps. 10–12; texto quase igual ao de Honório',
     cobre='perguntas e respostas sobre alguns versículos do capítulo')

# --- Bossuet
ini = {1: 10613, 2: 11669, 3: 12315, 4: 12925, 5: 13249, 6: 13667, 7: 14030, 8: 14694, 9: 15126, 10: 15654, 11: 16026, 12: 16249}
obra('bossuet-libri-salomonis-ecclesiastes', 'bub_gb_nboTmYFdmqkC', 'bossuet_1732_djvu.txt', seguidos(ini, 16800),
     'Jacques-Bénigne Bossuet (1627–1704)', 'Libri Salomonis: Ecclesiastes, cum notis', 'Paris, 1693 (reimpressão de 1732; digitalização Google Books)',
     'OCR com o texto em duas versões (Vulgata e a de Jerônimo do hebraico) e as notas no pé, misturados: conferir na imagem. '
     'O cap. 1 traz o prefácio; o cap. 7 começa em «Quid necesse est» (nosso 6,12). Limites por página: aproximados (até uma página).', 'OCR; limites aproximados',
     cobre='o texto latino em duas versões e as notas do capítulo')
C.finalizar()
