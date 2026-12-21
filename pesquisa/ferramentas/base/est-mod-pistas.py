"""Pistas modernas de Ester: paralelos com base pronta, Catecismo, João Paulo II. Grupo `mod`.

    python3 -I -X utf8 pesquisa/ferramentas/base/est-mod-pistas.py

Só pistas. `_pistas-mod-paralelos.md` (capítulos paralelos em livros que já têm `base/` em `pesquisa/<livro>/<ccc>/base/`: não se copia, só se conta quantos arquivos há e quantos são modernos)
e `_pistas-mod.md` (Catecismo, JP II). Catecismo (varredura das páginas em cache de pt-PT: n.º 64, 120, 489, 2585 nota 36) e a catequese de João Paulo II de 29/08/2001 (cântico de Jdt 16, lida e conferida).
As catequeses de JP II sobre as mulheres do AT, Bento XVI, Francisco e Leão XIV: NÃO varridos.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _ester_comum as C
import _ester_mod_passagens as P

G = 'mod'
GP = 'mod-paralelos'
CIC = 'https://www.vatican.va/archive/cathechism_po/index_new/'
JP = 'https://www.vatican.va/content/john-paul-ii/pt/audiences/2001/documents/hf_jp-ii_aud_20010829.html'

PAR = {
    1: [('daniel', [2, 5], 'Dn 2; 5: o rei e o banquete (Assuero e a festa; Baltasar)')],
    2: [('genesis', [41], 'Gn 41: José, o estrangeiro elevado à corte; Ester faz o mesmo caminho'), ('1samuel', [9], '1 Sm 9–10: a eleição do inesperado')],
    3: [('exodo', [17], 'Ex 17,8-16: Amalec; Amã, o agagita (Est 3,1)'), ('1samuel', [15], '1 Sm 15: Saul poupa Agag; Mardoqueu, filho de Cis, e Amã, descendente de Agag'), ('daniel', [3], 'Dn 3: o decreto de adoração e a recusa dos judeus')],
    4: [('daniel', [6, 9], 'Dn 6; 9: Daniel orante; oração de penitência (Est 4,17)'), ('neemias', [1], 'Ne 1: a oração do copeiro do rei pelo povo, diante do rei'), ('esdras', [9], 'Esd 9: a oração de Esdras pelo povo'), ('juizes', [4, 5], 'Jz 4–5: a mulher que salva o povo (Débora, Jael)')],
    5: [('proverbios', [21], 'Pr 21,1: o coração do rei está na mão do Senhor (Est 5,2d; 15,11 Vg)'), ('genesis', [41], 'Gn 41: José diante do rei')],
    6: [('genesis', [41], 'Gn 41,42-43: José honrado pelo rei, de carro pela cidade (Mardoqueu a cavalo)')],
    7: [('salmos', [7, 9], 'Sl 7,16-17; 9,16: quem abre a cova cai nela (Amã no patíbulo)'), ('daniel', [6], 'Dn 6: os acusadores lançados à cova (a inversão)')],
    8: [('daniel', [6], 'Dn 6: o decreto do rei que não se revoga, e o contradecreto')],
    9: [('numeros', [31], 'Nm 31: a vingança sobre os inimigos (o extermínio dos agressores em Est 9)'), ('exodo', [12], 'Ex 12: a festa memorial (a Páscoa e o Purim)')],
    10: [('genesis', [41], 'Gn 41,40-43: José segundo depois do rei (Mardoqueu, segundo depois de Assuero)')],
}
MOD = ('agostinho-', 'ambrosio-', 'jeronimo-', 'gregorio-', 'bernardo-', 'medievais-', 'padres-', 'tomas-', 'liturgia', 'escriva', 'beda-', 'rabano-')


def main():
    base = C.RAIZ
    for cap, itens in PAR.items():
        for pasta, caps, desc in itens:
            prontos = []
            for c in caps:
                d = os.path.join(base, pasta, f'{c:03d}', 'base')
                fs = [f for f in os.listdir(d) if f.endswith('.md') and not f.startswith('_')] if os.path.isdir(d) else []
                nm = len([f for f in fs if f.startswith(MOD)])
                prontos.append(f'{c}: {len(fs)} arquivos, {nm} de modernos/Padres latinos' if fs else f'{c}: sem base ainda')
            C.pista(cap, GP, f'Paralelo em {pasta} {"/".join(str(c) for c in caps)} ({desc}); base em `pesquisa/{pasta}/<ccc>/base/` ({"; ".join(prontos)}). NÃO copiada para cá.')
    CIC1 = CIC + 'p1s1c2_50-141_po.html'
    CIC2 = CIC + 'p1s2cap2_422-682_po.html'
    C.pista(2, G, 'Catecismo da Igreja Católica n.º 64: «As mulheres santas como Sara, Rebeca, Raquel, Míriam, Débora, Ana, Ester e Ester conservaram viva a esperança da salvação de Israel»; Maria é a imagem puríssima dessa espera — ' + CIC1)
    C.pista(2, G, 'Catecismo n.º 489: Deus escolheu o que era tido por fraco (Ana, Débora, Rute, Ester e Ester) para preparar a «plenitude dos tempos» em Maria — ' + CIC2)
    C.pista(5, G, 'Santo Afonso de Ligório, As Glórias de Maria: Ester diante de Assuero («pede-me o que quiseres, ainda que seja metade do reino», Est 5,3) como figura de Maria, advogada dos pecadores. NÃO baixado; localizar o capítulo e o texto livre (domínio público) e conferir')
    C.pista(4, G, 'São Luís Maria de Montfort, Tratado da Verdadeira Devoção a Maria (Ester e Assuero; Maria como Ester que apresenta o povo ao Rei): NÃO baixado; localizar o número e conferir')
    C.pista(4, G, 'Santa Teresa do Menino Jesus: a oração de Ester («Meu Senhor, sede o nosso rei, ajudai-me, que estou só e não tenho outro socorro senão a vós») pode figurar nos escritos de Teresa (Manuscritos, Cartas, Poesias); NÃO verificado nesta rodada: localizar e conferir nas Obras completas antes de citar')
    C.pista(5, G, 'São João Paulo II, Bento XVI e Papa Francisco (catequeses sobre as mulheres do AT; Francisco, homilias sobre Ester, a oração de Ester e a intercessão): NÃO varridos nesta rodada; a pesquisa do capítulo vai ao vatican.va')
    for cap in C.CAPS:
        C.ausente(cap, G, 'Papas (JP II, Bento XVI, Francisco, Leão XIV), Catecismo (além das remissões acima) e santos modernos: sem varredura sistemática dos textos; só as pistas dos caps. 2, 4 e 5.')
    C.gravar_extras(G)
    C.gravar_extras(GP)
    C.finalizar()
    P.registrar('mod-pistas', 'Pistas: paralelos, Catecismo (n.º 64, 489), Ligório, Montfort, Teresa, Papas (não verificados)', C.CAPS, 'só pistas; Ligório, Montfort, Teresa e Papas NÃO baixados nem varridos')


if __name__ == '__main__':
    main()
