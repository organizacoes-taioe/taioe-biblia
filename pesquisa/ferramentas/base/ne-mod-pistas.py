"""Pistas modernas de Neemias: paralelos com base pronta, Catecismo, Papas, santos modernos. Grupo `mod`.

    python3 -I -X utf8 pesquisa/ferramentas/base/ne-mod-pistas.py

Só pistas. `_pistas-mod-paralelos.md` (capítulos paralelos de Neemias em Esd, 1 Cr, Ex, Lv, Nm, Dt, Sl, Dn, que já têm `base/` em `pesquisa/<livro>/<ccc>/base/`: não se copia, só se conta quantos arquivos há e quantos são modernos)
e `_pistas-mod.md` (Catecismo, Papas, santos modernos). Catecismo, Papas e santos modernos: NÃO varridos.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _neemias_comum as C

G = 'mod'
GP = 'mod-paralelos'
CIC = 'https://www.vatican.va/archive/cathechism_po/index_new/'

# cap de Neemias -> [(pasta, [caps], descrição do paralelo)]
PAR = {
    1: [('deuteronomio', [30], 'Ne 1,8-9 cita Dt 30,1-5 (a promessa de reunir os dispersos) e Dt 4,25-31'), ('daniel', [9], 'a oração penitencial de Ne 1,5-11 cf. Dn 9,4-19 e Esd 9,6-15'), ('esdras', [7, 8, 9], 'Esd 7–9: o mesmo tempo (Artaxerxes) e a mesma oração penitencial')],
    2: [('esdras', [4, 7], 'a carta de Artaxerxes a Neemias (Ne 2,7-9) cf. as cartas de Esd 4 e 7; a oposição de Sanaballat cf. Esd 4')],
    3: [('esdras', [2], 'os que reconstroem o muro, por famílias e lugares, cf. as listas de Esd 2')],
    4: [('esdras', [4], 'a oposição aos que reconstroem (Esd 4,1-5.7-24) cf. Ne 4; o muro, Esd 4,12-16')],
    5: [('exodo', [22], 'Ex 22,24-26 (o empréstimo ao pobre e o penhor do manto)'), ('levitico', [25], 'Lv 25,35-43 (o irmão empobrecido não é escravizado nem sofre usura)'), ('deuteronomio', [15, 23], 'Dt 15,1-11 (o ano da remissão); 23,20-21 (a usura)')],
    6: [('esdras', [4, 5], 'a conspiração dos adversários (Esd 4–5) cf. Ne 6')],
    7: [('esdras', [2], 'Ne 7,6-72 = Esd 2,1-70 (a lista dos que voltaram, com diferenças de números e nomes)'), ('1cronicas', [9], '1 Cr 9: a lista dos que habitaram Jerusalém (cf. Ne 11)')],
    8: [('esdras', [7, 10], 'Esdras, o escriba, lê a Lei (Esd 7,6.10); a assembleia de Esd 10'), ('levitico', [23], 'Lv 23,33-43 (a festa das Tendas, Ne 8,13-18)'), ('deuteronomio', [31], 'Dt 31,9-13 (a leitura da Lei na festa das Tendas)'), ('esdras', [3], 'Esd 3,4: a festa das Tendas celebrada pelos que voltaram')],
    9: [('salmos', [105, 106, 136], 'a oração histórica de Ne 9,6-37 cf. Sl 105; 106; 136'), ('esdras', [9], 'a oração penitencial de Esd 9,6-15'), ('daniel', [9], 'Dn 9,4-19')],
    10: [('esdras', [9, 10], 'os casamentos mistos e a aliança de Esd 9–10 cf. Ne 10,31; 13,23-27'), ('deuteronomio', [7], 'Dt 7,1-6'), ('numeros', [18], 'Nm 18 (dízimos e primícias, Ne 10,36-40)')],
    11: [('1cronicas', [9], '1 Cr 9,2-34 = Ne 11,3-24 (os habitantes de Jerusalém; listas paralelas)')],
    12: [('1cronicas', [6, 9, 15], 'listas de sacerdotes e levitas, e os cantores (1 Cr 6; 9; 15–16) cf. Ne 12'), ('esdras', [2, 3], 'Esd 2,36-42; 3,8-13')],
    13: [('deuteronomio', [23], 'Dt 23,4-9 (os amonitas e moabitas na assembleia, Ne 13,1-3)'), ('numeros', [22, 23, 24], 'Nm 22–24 (Balaão, Ne 13,2)'), ('esdras', [9, 10], 'Esd 9–10 (casamentos mistos, Ne 13,23-27)'), ('exodo', [20], 'Ex 20,8-11 (o sábado, Ne 13,15-22)')],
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
    C.pista(8, GP, 'O apócrifo grego Esdras A (LXX «Ἔσδρας Α»; Vulgata «III Esdrae», apêndice): 1 Esdr 9,37-55 ≈ Ne 7,72–8,13 (Esdras lê a Lei); paralelo, NÃO é Neemias canônico; Josefo (Ant. 11,5,5) o segue.')
    C.pista(1, G, 'A Vulgata chama o livro «II Esdrae» (Esdras = «I Esdrae»): os Padres latinos o citam assim (Migne: «II Esdr.»); a LXX o chama «Ἔσδρας Β» 11–23. Neemias, o copeiro do rei: ver `padres-sobre-neemias-o-livro-e-a-pessoa.md`. Catecismo, Papas e santos modernos: NÃO varridos.')
    C.pista(2, G, 'Neemias e os muros de Jerusalém (2,17-18; 3; 4; 6): tema dos medievais (a Igreja que se reconstrói; o bispo que reedifica os muros); lido na Missa de 4ª-feira da 26ª semana do Tempo Comum, ano ímpar (Ne 2,1-8): ver `liturgia.md`.')
    C.pista(4, G, 'Ne 4,11-17 (a obra com uma mão e a espada na outra): imagem usada pelos medievais para a vida cristã e a pregação; pistas só (não varrido). Em NV/hebraico Ne 4 = Vg 4,7-23; Ne 3,33-38 = Vg 4,1-6.')
    C.pista(5, G, 'Ne 5,1-13 e a usura: Ambrósio, De Tobia (a usura; «Esdras» citado no texto), a conferir nos arquivos de Ambrósio; Tomás, Suma II-II q. 78 não cita Neemias.')
    C.pista(8, G, 'Ne 8 é lido na Missa de 5ª-feira da 26ª semana do Tempo Comum, ano ímpar, e no 3º domingo do Tempo Comum, ano C (liturgia.md); a Lei lida diante de todos é tema de Ambrósio, De officiis (cf. o arquivo do livro, cap. 1); Papas e santos modernos: NÃO varridos.')
    C.pista(9, G, 'A oração penitencial histórica (9,6-37): cf. Sl 105; 106; Papas e santos modernos: NÃO varridos.')
    C.pista(13, G, 'Ne 13,15-22 (o sábado) e 13,23-27 (casamentos mistos): tema dos Padres sobre o sábado e o matrimônio; Catecismo NÃO varrido.')
    for cap in C.CAPS:
        C.ausente(cap, G, 'Papas (Angelus, audiências, encíclicas), Catecismo e santos modernos (Teresa de Ávila, João da Cruz, Francisco de Sales, Afonso, Newman): não varridos nesta rodada (só as pistas gerais nos caps. 1, 2, 4, 5, 8, 9, 13).')
    C.gravar_extras(G)
    C.gravar_extras(GP)
    C.finalizar()
    import _neemias_mod_passagens as P
    P.registrar('mod-pistas', 'Pistas: paralelos Esd, 1 Cr, Ex, Lv, Nm, Dt, Sl, Dn; Catecismo; modernos', C.CAPS, 'só pistas; Catecismo, Papas e santos modernos NÃO varridos')


if __name__ == '__main__':
    main()
