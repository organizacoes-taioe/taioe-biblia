"""Os Padres latinos sobre o livro dos Paralipômenos como um todo (1 e 2 Cr juntos), por obra. Grupo `mod-livro`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2cr-mod-livro.py

Varre as mesmas obras dos scripts 2cr-mod-{agostinho,gregorio,ambrosio,jeronimo,padres,medievais} atrás de parágrafos que nomeiam o livro («Paralipomenon», «Paralipomena», «Paralip.») sem citação de capítulo
(as citações «II Par. N» já estão nos arquivos de cada capítulo): título do livro, «livro dos dias», o que ele guarda («epitome do Antigo Testamento», Jerônimo, Ep. 53), o cânon, as listas de nomes.
Em II Crônicas só grava uma PISTA no cap. 1 apontando o arquivo de 1 Cr (mesmo livro, mesmas obras), para não duplicar.
"""
import importlib.util, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import _2cronicas_comum as C
import _2cronicas_mod_passagens as P

G = 'mod-livro'
RX = re.compile(r'Paralipomen\w*|Paralipom\w+|libri? dierum|Verba dierum|Dabre Aiamim|Dibre Haiamim', re.I)


def obras():
    out = {}
    for k in ('agostinho', 'gregorio', 'ambrosio', 'jeronimo', 'padres', 'medievais'):
        sp = importlib.util.spec_from_file_location('m' + k, os.path.join(AQUI, f'2cr-mod-{k}.py'))
        m = importlib.util.module_from_spec(sp)
        sp.loader.exec_module(m)
        for i, v in m.OBRAS.items():
            out.setdefault(i, v)
    return out


if __name__ == '__main__':
    # O livro dos Paralipômenos é um só (1 e 2 Cr): os Padres nomeiam «Paralipomenon» sem separar. O arquivo com as passagens
    # (varridas as mesmas obras, sem citação de capítulo) já está em 1cronicas/001/base; aqui só a pista, para não duplicar ~100 KB.
    ref = os.path.join(C.RAIZ, '1cronicas', '001', 'base', 'padres-sobre-o-livro-dos-paralipomenos.md')
    ok = os.path.exists(ref)
    C.pista(1, G, 'Os Padres e medievais sobre o livro dos Paralipômenos como um todo (título, «livro dos dias», «epitome do Antigo Testamento» em Jerônimo Ep. 53, cânon, listas de nomes): '
            'os mesmos de I Crônicas, em `pesquisa/1cronicas/001/base/padres-sobre-o-livro-dos-paralipomenos.md`' + ('' if ok else ' (arquivo não encontrado nesta cópia: conferir)') + '. NÃO duplicado aqui.')
    for cap in C.CAPS:
        C.ausente(cap, G, 'Menções ao livro como um todo (1 e 2 Cr são um livro só nos Padres): ver a pista do cap. 1 e o arquivo de 1 Cr.')
    C.gravar_extras(G)
    C.finalizar()
    print('pista gravada; arquivo de 1 Cr', 'existe' if ok else 'ausente')
