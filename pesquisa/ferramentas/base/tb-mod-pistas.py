"""Pistas modernas de Tobias: paralelos com base pronta, Catecismo, Papas, santos modernos. Grupo `mod`.

    python3 -I -X utf8 pesquisa/ferramentas/base/tb-mod-pistas.py

Só pistas. `_pistas-mod-paralelos.md` (capítulos paralelos de Tobias em Esd, 1 Cr, Ex, Lv, Nm, Dt, Sl, Dn, que já têm `base/` em `pesquisa/<livro>/<ccc>/base/`: não se copia, só se conta quantos arquivos há e quantos são modernos)
e `_pistas-mod.md` (Catecismo, Papas, santos modernos). Catecismo, Papas e santos modernos: NÃO varridos.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _tobias_comum as C

G = 'mod'
GP = 'mod-paralelos'
CIC = 'https://www.vatican.va/archive/cathechism_po/index_new/'

# cap de Tobias -> [(pasta, [caps], descrição do paralelo)]
PAR = {
    1: [('genesis', [24], 'Gn 24: o servo enviado a buscar esposa para Isaac entre os parentes (cf. a ordem de Tobit a Tobias, 4,12-13)'), ('jo', [1, 2], 'Jó 1–2: o justo provado (Tb 2,12-14 compara a paciência de Tobit à de Jó)')],
    2: [('jo', [2], 'Jó 2,9: a mulher que zomba do justo (Tb 2,14: «onde estão as tuas esmolas?»)')],
    3: [('jo', [3, 7], 'Jó 3 e 7: o desejo de morrer (Tb 3,6 e 3,10)'), ('numeros', [11], 'Nm 11,15 e 1 Rs 19,4 (a súplica da morte)')],
    4: [('eclesiastico', [3, 29], 'Eclo 3,30-4,10 e 29,8-13 (a esmola; «o tesouro»); cf. Tb 4,7-11'), ('mateus', [6, 7, 25], 'Mt 6,2-4; 7,12 (a regra de ouro, Tb 4,15); 25,31-46'), ('proverbios', [19], 'Pr 19,17 (quem tem piedade do pobre empresta ao Senhor)')],
    5: [('genesis', [24], 'Gn 24,7 (o anjo que vai adiante do servo) cf. Tb 5,17-22')],
    6: [('genesis', [24, 32], 'Gn 24; 32 (o caminho, o anjo)')],
    7: [('genesis', [24, 29], 'Gn 24 e 29 (o encontro com a família da noiva; a hospitalidade)')],
    8: [('genesis', [2], 'Gn 2,18-24 (Tb 8,6: «não é bom que o homem esteja só»)')],
    9: [('genesis', [24], 'Gn 24,54-56 (a despedida da família da noiva)')],
    10: [('genesis', [24], 'Gn 24,55-59 (a mãe e o irmão querem retê-la)')],
    11: [('genesis', [46], 'Gn 46,30 (o reencontro de pai e filho)')],
    12: [('apocalipse', [8], 'Ap 8,3-4 (o anjo e as orações dos santos, cf. Tb 12,12.15)'), ('eclesiastico', [3, 29], 'Eclo 3,30; 29,12 (a esmola livra da morte)'), ('mateus', [6], 'Mt 6,1-4')],
    13: [('apocalipse', [21], 'Ap 21,10-21 (a nova Jerusalém de safiras e esmeraldas, cf. Tb 13,16-17)'), ('isaias', [54, 60], 'Is 54,11-12; 60 (as pedras preciosas da cidade)'), ('deuteronomio', [32], 'Dt 32,39 (Deus fere e cura; Tb 13,2)')],
    14: [('jonas', [3, 4], 'Jn 3–4; Na 3 (a ruína de Nínive; Tb 14,4.8)'), ('naum', [1, 2, 3], 'Na 1–3 (a queda de Nínive)')],
}

MOD = ('agostinho-', 'ambrosio-', 'jeronimo-', 'gregorio-', 'bernardo-', 'medievais-', 'padres-', 'tomas-', 'liturgia', 'escriva', 'beda-', 'rabano-')


def main():
    base = os.path.join(C.RAIZ)
    for cap, itens in PAR.items():
        for pasta, caps, desc in itens:
            prontos = []
            for c in caps:
                d = os.path.join(base, pasta, f'{c:03d}', 'base')
                fs = [f for f in os.listdir(d) if f.endswith('.md') and not f.startswith('_')] if os.path.isdir(d) else []
                nm = len([f for f in fs if f.startswith(MOD)])
                prontos.append(f'{c}: {len(fs)} arquivos, {nm} de modernos/Padres latinos' if fs else f'{c}: sem base ainda')
            C.pista(cap, GP, f'Paralelo em {pasta} {"/".join(str(c) for c in caps)} ({desc}); base em `pesquisa/{pasta}/<ccc>/base/` ({"; ".join(prontos)}). NÃO copiada para cá.')
    CIC = 'https://www.vatican.va/archive/cathechism_po/index_new/prima-pagina-cic_po.html'
    JP1 = 'https://www.vatican.va/content/john-paul-ii/pt/audiences/2001/documents/hf_jp-ii_aud_20010725.html'
    JP3 = 'https://www.vatican.va/content/john-paul-ii/pt/audiences/2003/documents/hf_jp-ii_aud_20030813.html'
    C.pista(2, G, 'Catecismo da Igreja Católica: Tb 2,12-18 (vulg.) citado em nota perto do n.º 201 (a Providência e Jó/Tobit; parágrafo APROXIMADO). Fonte: ' + CIC)
    C.pista(3, G, 'Catecismo da Igreja Católica, nota ao n.º 2573 (aprox.): Tb 3,11-16 entre as orações de súplica dos justos (com Esd 9; Ne 1; Jn 2; Jdt 9). Fonte: ' + CIC + ' (só remissão)')
    C.pista(4, G, 'Catecismo da Igreja Católica: Tb 4,3-4 (honra aos pais; nota ao n.º 2214, aprox.), Tb 4,5-11 (esmola; nota ao n.º 2447), Tb 4,15 (regra de ouro; nota em 1789, aprox.). Fonte: ' + CIC + ' (só remissão). Tomás, Suma II-II q. 32: ver tomas-suma. Papas: NÃO varridos.')
    C.pista(1, G, 'Catecismo da Igreja Católica: Tb 1,16-18 (obras de misericórdia: sepultar os mortos; nota ao n.º 2300, aprox.). Fonte: ' + CIC)
    C.pista(8, G, 'Catecismo da Igreja Católica: o n.º 2362 cita Tb 8,4-9 no texto («Tobias… Sara… a oração dos esposos»), e Tb 8,6 é nota ao n.º 369-372 (aprox.). Rito do Matrimônio: ver liturgia.md. Fonte: ' + CIC)
    C.pista(12, G, 'Catecismo da Igreja Católica: o n.º 336 cita Tb 12,12 (os anjos apresentam a oração); Tb 12,8 nota ao n.º 1434 (esmola como penitência, aprox.). Fonte: ' + CIC + ' (só remissão). Papas: NÃO varridos.')
    C.pista(13, G, 'São João Paulo II, Audiência geral de 25/07/2001 (cântico de Tb 13,1-8, Laudes de 3ª-feira da 1ª semana; «Deus castiga e salva»): ' + JP1 + ' e de 13/08/2003 (cântico de Tb 13, Laudes, «Ação de graças pela libertação do povo»): ' + JP3 + ' (texto da LEV: só link). Catecismo n.º 313 cita Tb 13,2 em nota (aprox.).')
    C.pista(14, G, 'Bento XVI, Francisco e Leão XIV sobre Tobias (a esmola, a família, os idosos, o anjo Rafael): NÃO varridos nesta rodada (a busca não achou um texto papal específico sobre Tobias); conferir no índice de vatican.va.')
    for cap in C.CAPS:
        C.ausente(cap, G, 'Papas, Catecismo e santos modernos: só as pistas dos caps. 1, 2, 3, 4, 8, 12, 13, 14, sem varredura sistemática dos textos.')
    C.gravar_extras(G)
    C.gravar_extras(GP)
    C.finalizar()
    import _tobias_mod_passagens as P
    P.registrar('mod-pistas', 'Pistas: paralelos Esd, 1 Cr, Ex, Lv, Nm, Dt, Sl, Dn; Catecismo; modernos', C.CAPS, 'só pistas; Catecismo, Papas e santos modernos NÃO varridos')


if __name__ == '__main__':
    main()
