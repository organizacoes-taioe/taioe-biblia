"""Santo Ambrósio, obras de I Reis: De Nabuthe Jezraelita (inteiro, 1 Rs 21) e De Elia et jejunio (trechos sobre Elias, 1 Rs 17–19). Grupo `mod-ambrosio-inteiras`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1rs-mod-ambrosio-inteiras.py

- De Nabuthe Jezraelita (PL 14, 731–756; Corpus Corporum idno 21360): o tratado inteiro (17 capítulos), a vinha de Nabot e a avareza dos ricos: arquivo ambrosio-de-nabuthe.md no cap. 21 (corte exato: obra inteira).
- De Elia et jejunio (PL 14, 697–728; idno 21358): tratado sobre o jejum; Elias aparece nos §§ 2–5 (cap. II–III: fecha o céu, Sarepta, ressuscita o menino, fogo do céu, 40 dias; Jordão e carro de fogo são 2 Rs),
  no § 40 (Elias no deserto, os corvos: 1 Rs 17,6) e no § 83 (o altar, as talhas de água, o fogo: 1 Rs 18,33-38). Cortes por número de parágrafo (exatos).
  17: §§ 2–5 e § 40; 18: §§ 2–3 e § 83; 19: §§ 2–5 (40 dias de jejum, 19,8). Arquivo ambrosio-de-elia-et-ieiunio.md.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1reis_comum as C

G = 'mod-ambrosio-inteiras'


def paragrafo(L, n):
    """Índice da linha que abre o § n (linha só com «n.»)."""
    for i, l in enumerate(L):
        if l.strip() == f'{n}.':
            return i
    raise KeyError(n)


def fim_paragrafo(L, n, ate_caput=False):
    i = paragrafo(L, n + 1)
    return i


def nabuthe():
    L = C.cc_linhas(21360)
    corpo = C.cortar(L, 0, len(L))
    corpo = corpo[corpo.find('De Nabuthe Jezraelita'):] if 'De Nabuthe Jezraelita' in corpo[:300] else corpo
    campos = {
        'Autor': 'Santo Ambrósio de Milão (c. 340–397)', 'Obra': 'De Nabuthe Jezraelita',
        'Passagem': '1 Rs 21 (Nabot e a sua vinha), tratado inteiro, 17 capítulos',
        'Edição': C.edicao_pl(14, corpo) + ' (Migne, Patrologia Latina; texto do Corpus Corporum)',
        'Fonte': 'https://mlat.uzh.ch/browser/cps_2.AmbMed.DeNaJe (Corpus Corporum, idno 21360)',
        'Cobre': 'o tratado inteiro: comenta 1 Rs 21 (III Reg. XXI) versículo a versículo e o aplica à avareza dos ricos e à opressão dos pobres',
        'Oriental': 'não', 'Língua': 'la'}
    C.gravar(21, 'ambrosio-de-nabuthe', 'Santo Ambrósio, De Nabuthe Jezraelita', campos, corpo,
             'Corte EXATO: obra inteira. Ambrósio cita a Vulgata (III Reg. 21); a numeração é a mesma da NV.')
    print('21: De Nabuthe', len(corpo) // 1024, 'KB')


def elia():
    L = C.cc_linhas(21358)
    def trecho(n1, n2):
        a, b = paragrafo(L, n1), paragrafo(L, n2 + 1)
        return C.cortar(L, a, b)
    # o § 40 vai até o fim do capítulo XI (linha «CAPUT XII.»)
    a40 = paragrafo(L, 40)
    b40 = next(i for i in range(a40, len(L)) if L[i].strip().startswith('CAPUT XII'))
    t40 = C.cortar(L, a40, b40)
    a83 = paragrafo(L, 83)
    b83 = paragrafo(L, 84)
    t83 = C.cortar(L, a83, b83)
    t2_5 = trecho(2, 5)
    t2_3 = trecho(2, 3)
    plano = {
        17: [('§§ 2–5 (Elias fecha o céu, Sarepta, a viúva, o jejum de Elias)', t2_5), ('§ 40 (Elias no deserto, só os corvos o viam)', t40)],
        18: [('§§ 2–3 (a chuva e o fogo do céu pela oração de Elias em jejum)', t2_3), ('§ 83 (o altar, as talhas de água, o fogo: 1 Rs 18,33-38, figura do batismo)', t83)],
        19: [('§§ 2–5 (Elias e os 40 dias de jejum, o carro de fogo)', t2_5)],
    }
    for cap, lst in plano.items():
        corpo = '\n\n'.join(f'**[Ambrósio, De Elia et ieiunio, {rot}]**\n\n{t}' for rot, t in lst)
        campos = {
            'Autor': 'Santo Ambrósio de Milão (c. 340–397)', 'Obra': 'De Elia et ieiunio',
            'Passagem': f'1 Rs {cap}; ' + '; '.join(r for r, _ in lst),
            'Edição': 'PL 14, 697–728 (Migne, Patrologia Latina; texto do Corpus Corporum; colunas no texto)',
            'Fonte': 'https://mlat.uzh.ch/browser/cps_2.AmbMed.DeElEtJ (Corpus Corporum, idno 21358)',
            'Cobre': 'só os parágrafos do tratado sobre o jejum que tratam de Elias (§§ indicados); o resto da obra trata do jejum e da embriaguez',
            'Oriental': 'não', 'Língua': 'la'}
        C.gravar(cap, 'ambrosio-de-elia-et-ieiunio', 'Santo Ambrósio, De Elia et ieiunio (trechos sobre Elias)', campos, corpo,
                 'Corte EXATO por parágrafo. O tratado é sobre o jejum; Elias entra como exemplo (Ambrósio remete a «outros livros» seus sobre Elias, § 5). '
                 'Fora de 1 Rs: § 3 cita 2 Rs 2 (Jordão, carro de fogo) e Ml 3,1 / Mt 11,9-10 (João Batista).')
        print(cap, ': De Elia', len(corpo) // 1024, 'KB')


if __name__ == '__main__':
    nabuthe()
    elia()
    C.gravar_extras(G)
    C.finalizar()
