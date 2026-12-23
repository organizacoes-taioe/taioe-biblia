"""Papas: João Paulo II, carta apostólica *Salvifici doloris* (11/2/1984), nn. 10–12 (o Livro de Jó e o «porquê» do sofrimento). Grupo `mod-papas`.

    python3 -I -X utf8 pesquisa/ferramentas/base/jo-mod-papas.py

Fonte: vatican.va, português (https://www.vatican.va/content/john-paul-ii/pt/apost_letters/1984/documents/hf_jp-ii_apl_11021984_salvifici-doloris.html). O texto tem direitos autorais (LEV):
só CITAÇÃO CURTA (as primeiras frases de cada número), com o link. Nn. 10 e 11 vão no cap. 1 (história de Jó e a tese dos amigos) e no cap. 42 (Deus dá razão a Jó);
n. 12 e as notas «Iob 19, 25-26» (Redentor) vão como pista. Outros papas (Gregório Magno, Moralia: grupo lat-a; Leão XIV, João XXIII, Bento XVI, Francisco): não varridos.
"""
import os, re, sys, html, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jo_comum as C
_sp = importlib.util.spec_from_file_location("M", os.path.join(os.path.dirname(os.path.abspath(__file__)), "jo-mod-comum.py"))
M = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(M)

G = 'mod-papas'
URL = 'https://www.vatican.va/content/john-paul-ii/pt/apost_letters/1984/documents/hf_jp-ii_apl_11021984_salvifici-doloris.html'


def frases(t, n):
    s = re.split(r'(?<=[.!?»)])\s+(?=[A-ZÀ-Ú«])', t)
    return ' '.join(s[:n])


if __name__ == '__main__':
    t = C.ler(C.baixar(URL, 'modernos/papas/salvifici-doloris-pt.html', minimo=50000))
    t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '\n', t)))
    def num(n, prox):
        i = t.find(f'{n}. ', 20000)
        j = t.find(f'{prox}. ', i + 10)
        return t[i:j].strip()
    n10, n11, n12 = num(10, 11), num(11, 12), num(12, 13)
    corpo1 = f'**[João Paulo II, Salvifici doloris, n. 10 (as primeiras frases)]**\n\n{frases(n10, 4)}'
    C.gravar(1, 'joao-paulo-ii-salvifici-doloris-10', 'João Paulo II, Salvifici doloris (1984), n. 10: o Livro de Jó e a pergunta sobre o sofrimento',
             {'Autor': 'São João Paulo II (papa)', 'Obra': 'Carta apostólica Salvifici doloris, n. 10', 'Passagem': 'n. 10: a pergunta do «porquê» do sofrimento no Livro de Jó (Jó 1–2; 3–31: os amigos)',
              'Edição': 'Santa Sé (vatican.va), português', 'Fonte': URL, 'Cobre': 'só as primeiras frases do n. 10 (citação curta; o resto fica no link)', 'Oriental': 'não', 'Língua': 'pt'}, corpo1,
             nota='Direitos: citação curta (LEV). O n. 10 resume a história de Jó (1–2) e a tese dos amigos (3–31).', uso='citação curta (direitos autorais); só o essencial e o link')
    corpo42 = f'**[João Paulo II, Salvifici doloris, n. 11 (as primeiras frases)]**\n\n{frases(n11, 4)}'
    C.gravar(42, 'joao-paulo-ii-salvifici-doloris-11', 'João Paulo II, Salvifici doloris (1984), n. 11: Jó contesta a tese dos amigos e Deus lhe dá razão (Jó 42,7)',
             {'Autor': 'São João Paulo II (papa)', 'Obra': 'Carta apostólica Salvifici doloris, n. 11', 'Passagem': 'n. 11: Jó contesta a ideia do sofrimento como castigo; Deus desaprova os amigos (Jó 42,7); o sofrimento do inocente como mistério',
              'Edição': 'Santa Sé (vatican.va), português', 'Fonte': URL, 'Cobre': 'só as primeiras frases do n. 11 (citação curta; o resto fica no link)', 'Oriental': 'não', 'Língua': 'pt'}, corpo42,
             nota='Direitos: citação curta (LEV). O n. 11 vale para o diálogo com os amigos (cap. 4–31) e a sentença final (42,7); o n. 11 inteiro está no link.', uso='citação curta (direitos autorais); só o essencial e o link')
    C.pista(1, G, f'João Paulo II, Salvifici doloris nn. 10–12 (Livro de Jó): n. 10 e 11 em joao-paulo-ii-salvifici-doloris-10 (cap. 1) e -11 (cap. 42); n. 12 («o Livro de Job põe… a pergunta sobre o porquê do sofrimento, mas ainda não dá a solução»): {URL}')
    C.pista(19, G, f'João Paulo II, Salvifici doloris, nota 28 (a n. do «Redentor»: Jó 19,25-26) e nota 54 (Jó 19,25) em {URL}: o texto remete ao «Eu sei que o meu Redentor vive» no contexto da vitória sobre o sofrimento pela cruz; conferir os números 18–19 do documento.')
    C.pista(30, G, f'João Paulo II, Salvifici doloris, nota 20 (Jó 30,27: «as minhas entranhas fervem»; a dor compartilhada) e nota 18 (Jó 16,13): {URL}')
    for c in C.CAPS:
        if c not in (1, 42):
            C.ausente(c, G, 'Papas (João Paulo II, Salvifici doloris 10–11): sem citação própria deste capítulo (só o livro todo, no cap. 1, e a sentença final, no cap. 42); outros papas não varridos.')
    C.gravar_extras(G)
    C.finalizar()
    M.registrar(G, 'João Paulo II, Salvifici doloris 10–12 (citação curta)', [1, 42], '2 arquivos (n. 10 no cap. 1, n. 11 no cap. 42); n. 12 e notas como pista; outros papas não varridos')
    print('ok')
