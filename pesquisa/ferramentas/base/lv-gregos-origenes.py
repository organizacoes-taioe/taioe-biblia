"""Orígenes, textos GREGOS sobre o Levítico (khazarzar, «Ψηφιακή Πατρολογία»), por capítulo do Levítico (NV): três obras pequenas.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/lv-gregos-origenes.py

Baixa UMA vez de https://khazarzar.skeptik.net/pgm/PG_Migne/Origenes_PG%2011-17/ (cache: origenes-{adn,hom,sel}-lv.pdf; ficam):
- «Adnotationes in Leviticum» (PG 17, 17–22): escólios com o marcador «ΚΕΦ. Xʹ. Στίχ. yʹ.» (Lv 4,27; 12,2; 13,45; 23,2 e 23,40; 27,15 e 27,10) e, no fim, um trecho «Ὠριγένους εἰς Λευιτικόν» sobre a lepra (Lv 13).
- «Selecta in Leviticum» (PG 12, 397–405): glosas de cadeia lema a lema, cortadas à mão pelos lemas (Lv 1; 4; 5; 6; 10; 11; 13; 14).
- «Homiliae in Leviticum» (fragmentos gregos, paginação da GCS 29, pp. 332–334 e 395–416): prólogo (Lv 1); pp. 395 (Lv 12), 402–409 (Lv 13: as três leis da lepra), 409–416 (Lv 14: a purificação do leproso); homilia de cada fragmento não conferida.
O texto completo das homilias é o latim de Rufino (outro script, grupo dos latinos). Escólios de cadeia: atribuição incerta. Orígenes não é santo: escrever «Orígenes».
"""
import os, re, sys, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _levitico_comum as C

PASTA = 'Origenes_PG 11-17'
U = {n: C.khazarzar_url(PASTA, f) for n, f in [('adn', 'Adnotationes in Leviticum.pdf'), ('hom', 'Homiliae in Leviticum.pdf'), ('sel', 'Selecta in Leviticum.pdf')]}
INICIO = ('Ερευνητικό έργο', 'Εργαστήριο', 'Χρηµατοδότηση', 'Πανεπιστήµιο', 'Επιτρέπεται')


def texto(n):
    C.baixar(U[n], f'origenes-{n}-lv.pdf', minimo=500)
    L = [unicodedata.normalize('NFC', l) for l in C.pdf_texto(f'origenes-{n}-lv.pdf').split('\n') if not l.startswith(INICIO)]
    return re.sub(r'\s+', ' ', ' '.join(L)).strip()


por = {c: [] for c in C.CAPS}  # cap -> [(obra, ref, texto)]
VAL = {'Α': 1, 'Β': 2, 'Γ': 3, 'Δ': 4, '∆': 4, 'Ε': 5, 'Ϛ': 6, 'Ζ': 7, 'Η': 8, 'Θ': 9, 'Ι': 10, 'Κ': 20, 'Λ': 30, 'Μ': 40}


def num(s):
    return sum(VAL[c] for c in s if c in VAL)


# ---------------------------------------------------------------- Adnotationes (PG 17, 17–22)
A = texto('adn')
A = A[A.find('ΩΡΙΓΕΝΟΥΣ'):]
fim_adn = A.find('Ὠριγένους εἰς Λευιτικόν')
assert fim_adn > 0
partes = [(m.start(), num(m.group(1))) for m in re.finditer(r'ΚΕΦ\.\s*([Α-Ωʹ∆Ϛ]+?)ʹ\.', A[:fim_adn])]
assert [c for _, c in partes] == [4, 12, 13, 23, 27], partes
lim = [p for p, _ in partes] + [fim_adn]
REF = {4: 'ΚΕΦ. Δʹ, στίχ. κζʹ (Lv 4,27 e 4,2: a alma que peca por ignorância; «os pecados do meu povo comerão»: Cristo como «pecado»)',
       12: 'ΚΕΦ. ΙΒʹ, στίχ. βʹ (Lv 12,2: «a mulher que conceber e der à luz um menino»: Maria não é impura por ter gerado o Salvador)',
       13: 'ΚΕΦ. ΙΓʹ, στίχ. μεʹ (Lv 13,45: o leproso de cabeça descoberta e roupas rasgadas: por que isso)',
       23: 'ΚΕΦ. ΚΓʹ, στίχ. βʹ e μʹ (Lv 23,2 as festas do Senhor, «festa» × «assembleia»; Lv 23,40 os ramos de palmeira)',
       27: 'ΚΕΦ. ΚΖʹ, στίχ. ιεʹ e ιʹ (Lv 27,15 e 27,10: resgate de casa e campo consagrados, o quinto)'}
for k, (p, cap) in enumerate(partes):
    por[cap].append(('Adnotationes in Leviticum (PG 17, 17–21)', REF[cap], A[p:lim[k + 1]].strip()))
por[13].append(('Adnotationes in Leviticum (PG 17, 21–22): «Ὠριγένους εἰς Λευιτικόν»', 'a lepra como símbolo das paixões irracionais da alma e o «chrôs zôn» (a carne viva), Lv 13,9-17', A[fim_adn:].strip()))

# ---------------------------------------------------------------- Selecta (PG 12, 397–405)
S = texto('sel')
S = S[S.find('ΩΡΙΓΕΝΟΥΣ'):]
S = S[S.find('Καὶ ἀνεκάλεσε'):]


def ach(t):
    k = S.find(t)
    assert k >= 0, t
    return k


cortes = [(0, 1, 'Lv 1 (o nome «Levítico»; o sentido dos sacrifícios; «dons» e «sacrifícios»; o sangue no altar; a razão de os judeus oferecerem sacrifícios)'),
          (ach('Ἐὰν δὲ ψυχὴ μία ἁμάρτῃ ἀκουσίως'), 4, 'Lv 4,2.27 (a alma que peca por ignorância; «os pecados do meu povo»)'),
          (ach('Ἡ ψυχὴ ἐκείνη ἥτις ἐὰν ἅψηται'), 5, 'Lv 5,2 (quem toca coisa impura ou «thnêsimaion»; os animais impuros)'),
          (ach('Πᾶς ὃς ἐὰν ἅψηται αὐτῶν ἁγιασθήσεται'), 6, 'Lv 6,20 NV (6,27 LXX: «quem tocar a sua carne será santificado»; os sacrifícios como sustento dos sacerdotes)'),
          (ach('Καὶ οὐ μὴ ἀποθάνητε'), 10, 'Lv 10,9.17-19 (os sacerdotes e o vinho; o sacrifício pelo pecado comido no lugar santo; Nadab e Abiú)'),
          (ach('Ταῦτα τὰ κτήνη ἃ φάγεσθε'), 11, 'Lv 11 (os animais puros e impuros: o fendido e o ruminante)'),
          (ach('Ἀνθρώπῳ ἐάν τινι γένηται ἐν δέρματι'), 13, 'Lv 13 (a cicatriz, a lepra e as roupas rasgadas do leproso, Lv 13,45)'),
          (ach('Καὶ σφάξουσι τὸ ὀρνίθιον'), 14, 'Lv 14 (a purificação do leproso: as aves, o cedro, o escarlate, o hissopo, os cordeiros; a lepra da casa, 14,35)')]
for k, (a, cap, ref) in enumerate(cortes):
    b = cortes[k + 1][0] if k + 1 < len(cortes) else len(S)
    por[cap].append(('Selecta in Leviticum (PG 12, 397–405)', ref, S[a:b].strip()))

# ---------------------------------------------------------------- Homiliae (fragmentos gregos; paginação da GCS 29)
H = texto('hom')
H = H[H.find('332'):]
i395, i402, i409 = H.find(' 395 '), H.find(' 402 '), H.find(' 409 ')
assert 0 < i395 < i402 < i409
por[1].append(('Homiliae in Leviticum (fragmento grego, GCS 29, pp. 332–334)', 'prólogo: o judaísmo visível e o invisível; a Escritura com corpo, alma e espírito; o sentido das «sacrifícios lidos» (Lv 1)', H[:i395].strip()))
por[12].append(('Homiliae in Leviticum (fragmento grego, GCS 29, p. 395)', 'Lv 12,2 (a mulher; «gerado de mulher», Gl 4,4; Rebeca)', H[i395:i402].strip()))
por[13].append(('Homiliae in Leviticum (fragmentos gregos, GCS 29, pp. 402–409)', 'Lv 13 (as cicatrizes da alma; as três leis da lepra; «a chaga que cobre todo o corpo»; a calvície e a barba, Lv 13,29-44)', H[i402:i409].strip()))
por[14].append(('Homiliae in Leviticum (fragmentos gregos, GCS 29, pp. 409–416)', 'Lv 14 (a purificação do leproso: as duas aves, o cedro, a lã escarlate, o hissopo, a raspagem, os cordeiros e a oferta de farinha; Nazireus)', H[i409:].strip()))

n_arq = 0
for cap in C.CAPS:
    partes = por[cap]
    if not partes:
        C.ausente(cap, 'gregos-origenes', 'Orígenes, textos gregos sobre o Levítico (Adnotationes, Selecta, Homiliae): nenhum trecho deste capítulo.')
        continue
    corpo = '\n\n'.join(f'**[{obra}; {ref}]**\n\n{t}' for obra, ref, t in partes)
    campos = {
        'Autor': 'Orígenes (c. 185–c. 253)',
        'Obra': 'Adnotationes e Selecta in Leviticum; fragmentos gregos das Homiliae in Leviticum',
        'Passagem': f'Lv {cap}; ' + '; '.join(o for o, r, t in partes),
        'Edição': 'PG 12, 397–405 (Selecta); PG 17, 17–22 (Adnotationes); Homiliae: GCS 29 (Baehrens 1920), pp. 332–334 e 395–416',
        'Fonte': 'https://khazarzar.skeptik.net/pgm/PG_Migne/Origenes_PG%2011-17/ (Adnotationes, Homiliae, Selecta in Leviticum.pdf)',
        'Cobre': 'os escólios e fragmentos gregos que tratam deste capítulo; corte da Selecta por lemas lidos à mão (±1 lema nas pontas)',
        'Oriental': 'sim',
        'Língua': 'grc',
    }
    nota = ('Escólios de cadeia (Selecta, Adnotationes): atribuição a Orígenes incerta; no site, «Orígenes (escólio grego)». O texto completo das 16 homilias sobre o Levítico é o latim de Rufino '
            '(script latino do grupo de Orígenes). Os números soltos nas Homiliae (332…416) são páginas da GCS 29; «12.401», «17.21» são colunas da PG. A pesquisa do capítulo deve cortar o trecho do capítulo.')
    C.gravar(cap, 'origenes-escolios-gregos-levitico', 'Orígenes, escólios e fragmentos gregos sobre o Levítico', campos, corpo, nota)
    n_arq += 1
    print(f'Lv {cap:2d}: ' + '; '.join(o.split(' (')[0] for o, r, t in partes))
print(n_arq, 'arquivos')
C.gravar_extras('gregos-origenes')
C.finalizar()
