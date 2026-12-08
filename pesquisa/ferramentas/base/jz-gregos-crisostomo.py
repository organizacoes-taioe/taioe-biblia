"""São João Crisóstomo, In epistulam ad Hebraeos (PG 63), as duas passagens que citam Juízes (khazarzar, «Ψηφιακή Πατρολογία»).

    python3 -I -X utf8 pesquisa/ferramentas/base/jz-gregos-crisostomo.py

Varri o grego da obra (o texto extraído, cache/juizes/cris-heb.pdf.txt, copiado do de Josué; o PDF de 2 MB não é mais necessário) por Γεδεών, Βαράκ, Σαμψών, Ἰεφθάε, Κριταί.
Só há dois cortes claros:
- Hom. 27 (sobre Hb 11,32: «o tempo me faltará para falar de Gedeão, Barac, Sansão, Jefté…»), PG 63, 186–187: por que Paulo põe Barac, Sansão e Jefté entre os fiéis (a fé, não a vida inteira) →
  entra em Jz 4 (Barac), 6 (Gedeão), 11 (Jefté) e 13 (Sansão; Jz 13–16).
- Hom. 3 (sobre Hb 2,2, «a palavra dita por anjos»), PG 63, ~35: «o Senhor mandou anjos antes da Lei: em Bocim, nos Juízes, em Sansão» → Jz 2 (Bocim, Jz 2,1-5) e Jz 13 (o anjo a Manoé).
Hb 11,32 aparece também em outras homilias de Crisóstomo (nada achado por palavra-chave); o resto é pista.
"""
import os, re, sys, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _juizes_comum as C

U_HEB = C.khazarzar_url('John Chrysostom_PG 47-64', 'In epistulam ad Hebraeos.pdf')
T = C.ler(C.caminho('cris-heb.pdf.txt'))
T = re.sub(r'\s+', ' ', unicodedata.normalize('NFC', re.sub(r'Ερευνητικό έργο.*?ελεύθερη χρήση[^\n]*\n\s*\d*\n?', '', T, flags=re.S)))
T = re.sub(r'\b(\d{3})\s+(?=Ερευνητικό)', '', T)


def corte(ini, fim, depois=0):
    ini, fim = unicodedata.normalize('NFC', ini), unicodedata.normalize('NFC', fim)
    a = T.index(ini, depois)
    b = T.index(fim, a) + len(fim)
    col = re.findall(r'\b63\.(\d{2,4})\b', T[:a])
    txt = T[a:b]
    txt = re.sub(r'\b63\.(\d{2,4})\b', r'[PG 63, \1]', txt)
    # o rodapé do PDF («Ερευνητικό έργο: … χρήση του υλικού … προέλευσής του.») que sobrou no meio
    txt = re.sub(r'\s*\d{0,4}\s*Ερευνητικό έργο.*?προέλευσής του\.', '', txt)
    return f'[PG 63, {col[-1] if col else "?"}] ' + txt


h27 = T.index('ΟΜΙΛΙΑ ΚΖʹ.')
P32 = corte('Καὶ τί ἔτι λέγω, φησίν;', 'τὴν φιλανθρωπίαν ἐνταῦθα δικαιοσύνην εἶπεν.', h27)
h3 = T.index('ΟΜΙΛΙΑ Γʹ.')
P2 = corte('Εἰ γὰρ ὁ δι᾽ ἀγγέλων λαληθεὶς', 'ἀντὶ τοῦ, κόλασιν.', h3) if 'Εἰ γὰρ ὁ δι᾽ ἀγγέλων λαληθεὶς' in T else corte("Εἰ γὰρ ὁ δι' ἀγγέλων λαληθεὶς", 'τὸ πῦρ, τὸν γνόφον.', h3)
print(len(P32), len(P2))

NOTA = ('Corte do PDF da «Ψηφιακή Πατρολογία» (PG 63; marcas «[PG 63, N]» = coluna). Crisóstomo comenta a Carta aos Hebreus, não Juízes: o trecho vale como '
        'testemunho patrístico sobre Gedeão, Barac, Sansão e Jefté (Hb 11,32) e sobre os anjos da época dos Juízes (Hb 2,2). Os limites do corte (frase inicial e final) são nossos.')
for cap, obra_ref, ref, txt in (
        (4, 'hom. 27', 'Hb 11,32: Barac entre os fiéis (Jz 4–5)', P32), (6, 'hom. 27', 'Hb 11,32: Gedeão entre os fiéis (Jz 6–8)', P32),
        (11, 'hom. 27', 'Hb 11,32: Jefté entre os fiéis (Jz 11)', P32), (13, 'hom. 27', 'Hb 11,32: Sansão entre os fiéis (Jz 13–16)', P32)):
    campos = {'Autor': 'São João Crisóstomo (c. 349–407)', 'Obra': 'In epistulam ad Hebraeos, homilia 27', 'Passagem': f'Jz {cap}; {ref}',
              'Edição': 'PG 63, 186–187 (Hom. 27 sobre Hebreus; o PDF traz as colunas «63.NNN»)', 'Fonte': U_HEB,
              'Cobre': 'só o trecho da homilia sobre Hb 11,32 («Gedeão, Barac, Sansão, Jefté»); o mesmo corte serve a Jz 4, 6, 11 e 13',
              'Oriental': 'sim', 'Língua': 'grc'}
    C.gravar(cap, 'crisostomo-hebreus-hom27-juizes', 'São João Crisóstomo, Homilia 27 sobre Hebreus (Hb 11,32: os Juízes)', campos,
             f'**[Crisóstomo, In Hebraeos hom. 27: {ref}]**\n\n' + txt, NOTA)
for cap in (2, 13):
    campos = {'Autor': 'São João Crisóstomo (c. 349–407)', 'Obra': 'In epistulam ad Hebraeos, homilia 3',
              'Passagem': f'Jz {cap}; Hb 2,2: «a palavra dita por anjos» (anjos no choro/Bocim, nos Juízes, em Sansão)', 'Edição': 'PG 63, ~35–36 (Hom. 3 sobre Hebreus; marcas «63.NNN»)',
              'Fonte': U_HEB, 'Cobre': 'só o trecho da homilia que lista as vezes em que Deus mandou anjos antes da Lei (Bocim, os Juízes, Sansão); serve a Jz 2 e a Jz 13',
              'Oriental': 'sim', 'Língua': 'grc'}
    C.gravar(cap, 'crisostomo-hebreus-hom3-juizes', 'São João Crisóstomo, Homilia 3 sobre Hebreus (os anjos de Bocim, dos Juízes, de Sansão)', campos,
             '**[Crisóstomo, In Hebraeos hom. 3: Hb 2,2]**\n\n' + P2, NOTA)
C.gravar_extras('gregos-crisostomo')
C.finalizar()
