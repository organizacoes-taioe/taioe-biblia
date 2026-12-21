"""Pistas modernas de Judite: paralelos com base pronta, Catecismo, João Paulo II. Grupo `mod`.

    python3 -I -X utf8 pesquisa/ferramentas/base/jdt-mod-pistas.py

Só pistas. `_pistas-mod-paralelos.md` (capítulos paralelos em livros que já têm `base/` em `pesquisa/<livro>/<ccc>/base/`: não se copia, só se conta quantos arquivos há e quantos são modernos)
e `_pistas-mod.md` (Catecismo, JP II). Catecismo (varredura das páginas em cache de pt-PT: n.º 64, 120, 489, 2585 nota 36) e a catequese de João Paulo II de 29/08/2001 (cântico de Jdt 16, lida e conferida).
As catequeses de JP II sobre as mulheres do AT, Bento XVI, Francisco e Leão XIV: NÃO varridos.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _judite_comum as C
import _judite_mod_passagens as P

G = 'mod'
GP = 'mod-paralelos'
CIC = 'https://www.vatican.va/archive/cathechism_po/index_new/'
JP = 'https://www.vatican.va/content/john-paul-ii/pt/audiences/2001/documents/hf_jp-ii_aud_20010829.html'

PAR = {
    4: [('1samuel', [17], '1 Sm 17: Davi contra Golias (o pequeno que vence o gigante pelo nome do Senhor; cf. o apelo à oração em Jdt 4)')],
    5: [('genesis', [12, 15], 'Gn 12 e 15: a história de Israel resumida por Aquior (Jdt 5,6-21)'), ('exodo', [14], 'Ex 14: a passagem do mar (Jdt 5,13)')],
    7: [('exodo', [17], 'Ex 17 e Nm 20: a sede no deserto (a falta d\'água em Betúlia, Jdt 7)')],
    8: [('numeros', [14, 21], 'Nm 14; 21: o povo que tenta Deus (Jdt 8,12-27: «quem sois vós que tentais o Senhor»)'), ('genesis', [22], 'Gn 22: a provação de Abraão (Jdt 8,26)')],
    9: [('genesis', [34], 'Gn 34: Simeão e Dina; a oração de Judite recorda o castigo de Siquém (Jdt 9,2-4)'), ('exodo', [15], 'Ex 15: o Senhor guerreiro (Jdt 9,7-8)')],
    10: [('genesis', [24], 'Gn 24: o encontro à fonte de Rebeca (a beleza e a viagem, cf. Jdt 10)')],
    11: [('1samuel', [25], '1 Sm 25: Abigail, a mulher sábia que conversa com o poderoso')],
    13: [('juizes', [4, 5], 'Jz 4–5: Jael e Débora (a mulher que mata o general com a cabeça golpeada; cf. Jdt 13)'), ('1samuel', [17], '1 Sm 17,51: Davi corta a cabeça de Golias com a espada do inimigo'), ('juizes', [9], 'Jz 9,53: a mulher e a pedra de moinho (Abimelec)')],
    14: [('1samuel', [17], '1 Sm 17,52: a fuga dos filisteus depois da morte de Golias (cf. Jdt 14,1-5)')],
    15: [('exodo', [15], 'Ex 15,20-21: Míriam e as mulheres com tamborins'), ('juizes', [5], 'Jz 5: o cântico de Débora e a bênção a Jael (cf. Jz 5,24; Jdt 13,18)')],
    16: [('exodo', [15], 'Ex 15,1-21: o cântico de Moisés (Jdt 16,2 «com tamborins e címbalos», o Senhor que «põe fim às guerras», cf. Ex 15,3)'), ('juizes', [5], 'Jz 5: o cântico de Débora e Barac'), ('salmos', [150, 33], 'Sl 150; 33 (cantar um cântico novo; Jdt 16,1-2)'), ('1samuel', [18], '1 Sm 18,6-7: as mulheres que cantam com tamborins depois de Davi')],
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
    CIC4 = CIC + 'p4s1cap1_2566-2649_po.html'
    C.pista(1, G, 'Catecismo da Igreja Católica n.º 120: o cânon do Antigo Testamento nomeia Judite (lista dos livros) — ' + CIC1)
    C.pista(1, G, 'Catecismo n.º 64: «As mulheres santas como Sara, Rebeca, Raquel, Míriam, Débora, Ana, Judite e Ester conservaram viva a esperança da salvação de Israel»; Maria é a imagem puríssima dessa espera — ' + CIC1)
    C.pista(1, G, 'Catecismo n.º 489: Deus escolheu o que era tido por fraco (Ana, Débora, Rute, Judite e Ester) para preparar a «plenitude dos tempos» em Maria — ' + CIC2)
    C.pista(9, G, 'Catecismo n.º 2585, nota 36: Jdt 9,2-14 entre as orações dos livros sagrados de David à vinda do Messias (com Esd 9; Ne 1; Jn 2; Tb 3) — ' + CIC4 + ' (só remissão)')
    C.pista(16, G, 'São João Paulo II, Audiência geral de 29/08/2001 («O Senhor é criador do mundo e protege o seu povo»; leitura Jdt 16,1-2a.13-15, o cântico das Laudes): lida e conferida; diz que a tradição cristã vê em Judite uma prefiguração de Maria (eco no Magnificat, Lc 1,52). Texto da LEV: só link — ' + JP)
    C.pista(13, G, 'São João Paulo II, 29/08/2001 (mesma audiência): Judite como prefiguração de Maria; a liturgia aplica a bênção de Jdt 13,18-19 a Maria (ver liturgia.md). — ' + JP)
    C.pista(15, G, 'São João Paulo II, 29/08/2001 (mesma audiência): a liturgia aplica o louvor do povo a Judite («tu gloria Ierusalem»: Jdt 15,9-10) a Maria, também por Oriente e Ocidente. — ' + JP)
    for cap in C.CAPS:
        C.ausente(cap, G, 'Papas (Bento XVI, Francisco, Leão XIV; as catequeses de JP II sobre as mulheres do AT), Catecismo (além das remissões acima) e santos modernos: sem varredura sistemática dos textos; só as pistas dos caps. 1, 9, 13, 15 e 16.')
    C.gravar_extras(G)
    C.gravar_extras(GP)
    C.finalizar()
    P.registrar('mod-pistas', 'Pistas: paralelos (Gn, Ex, Jz, 1 Sm…), Catecismo (n.º 64, 120, 489, 2585), JP II (29/08/2001)', C.CAPS, 'só pistas; Papas além de JP II 29/08/2001 e santos modernos NÃO varridos')


if __name__ == '__main__':
    main()
