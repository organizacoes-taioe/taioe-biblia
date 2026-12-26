"""Papas (vatican.va, português): documentos que citam Provérbios (Pr 8 e a Sabedoria; Pr 31 e a mulher; o temor do Senhor). Grupo `mod-papas`.

    python3 -I -X utf8 pesquisa/ferramentas/base/pv-mod-papas.py

Para cada documento da lista DOCS: baixa uma vez (cache `modernos/papas/`), tira o HTML e procura «Pr N, v» / «Prov N, v» (texto e notas). Direitos (LEV): só CITAÇÃO CURTA em volta
da referência, com o link; tudo vai num arquivo por capítulo (`papas-citacoes-de-proverbios.md`). Documento que não abriu fica no relatório. Não lê o resto do documento.
"""
import os, re, sys, html, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _proverbios_comum as C
_sp = importlib.util.spec_from_file_location("M", os.path.join(os.path.dirname(os.path.abspath(__file__)), "pv-mod-comum.py"))
M = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(M)

G = 'mod-papas'
V = 'https://www.vatican.va/content/'
DOCS = [
    ('João Paulo II', 'Fides et ratio (1998)', 'john-paul-ii/pt/encyclicals/documents/hf_jp-ii_enc_14091998_fides-et-ratio.html'),
    ('João Paulo II', 'Mulieris dignitatem (1988)', 'john-paul-ii/pt/apost_letters/1988/documents/hf_jp-ii_apl_19880815_mulieris-dignitatem.html'),
    ('João Paulo II', 'Redemptoris Mater (1987)', 'john-paul-ii/pt/encyclicals/documents/hf_jp-ii_enc_25031987_redemptoris-mater.html'),
    ('João Paulo II', 'Veritatis splendor (1993)', 'john-paul-ii/pt/encyclicals/documents/hf_jp-ii_enc_06081993_veritatis-splendor.html'),
    ('João Paulo II', 'Familiaris consortio (1981)', 'john-paul-ii/pt/apost_exhortations/documents/hf_jp-ii_exh_19811122_familiaris-consortio.html'),
    ('João Paulo II', 'Laborem exercens (1981)', 'john-paul-ii/pt/encyclicals/documents/hf_jp-ii_enc_14091981_laborem-exercens.html'),
    ('João Paulo II', 'Evangelium vitae (1995)', 'john-paul-ii/pt/encyclicals/documents/hf_jp-ii_enc_25031995_evangelium-vitae.html'),
    ('João Paulo II', 'Dives in misericordia (1980)', 'john-paul-ii/pt/encyclicals/documents/hf_jp-ii_enc_30111980_dives-in-misericordia.html'),
    ('João Paulo II', 'Dominum et vivificantem (1986)', 'john-paul-ii/pt/encyclicals/documents/hf_jp-ii_enc_18051986_dominum-et-vivificantem.html'),
    ('Bento XVI', 'Verbum Domini (2010)', 'benedict-xvi/pt/apost_exhortations/documents/hf_ben-xvi_exh_20100930_verbum-domini.html'),
    ('Bento XVI', 'Deus caritas est (2005)', 'benedict-xvi/pt/encyclicals/documents/hf_ben-xvi_enc_20051225_deus-caritas-est.html'),
    ('Bento XVI', 'Spe salvi (2007)', 'benedict-xvi/pt/encyclicals/documents/hf_ben-xvi_enc_20071130_spe-salvi.html'),
    ('Bento XVI', 'Caritas in veritate (2009)', 'benedict-xvi/pt/encyclicals/documents/hf_ben-xvi_enc_20090629_caritas-in-veritate.html'),
    ('Francisco', 'Evangelii gaudium (2013)', 'francesco/pt/apost_exhortations/documents/papa-francesco_esortazione-ap_20131124_evangelii-gaudium.html'),
    ('Francisco', 'Laudato si\' (2015)', 'francesco/pt/encyclicals/documents/papa-francesco_20150524_enciclica-laudato-si.html'),
    ('Francisco', 'Amoris laetitia (2016)', 'francesco/pt/apost_exhortations/documents/papa-francesco_esortazione-ap_20160319_amoris-laetitia.html'),
    ('Francisco', 'Gaudete et exsultate (2018)', 'francesco/pt/apost_exhortations/documents/papa-francesco_esortazione-ap_20180319_gaudete-et-exsultate.html'),
    ('Francisco', 'Fratelli tutti (2020)', 'francesco/pt/encyclicals/documents/papa-francesco_20201003_enciclica-fratelli-tutti.html'),
    ('Leão XIV', 'Dilexi te (2025)', 'leo-xiv/pt/apost_exhortations/documents/20251004-dilexi-te.html'),
]
RX = re.compile(r'(?<![\w])Pr(?:ov)?\.?\s+(\d{1,2})\s*[,:.]\s*(\d+(?:\s*[-–]\s*\d+)?(?:\s*[.;,]\s*\d+(?:\s*[-–]\s*\d+)?)*)')


def limpo(h):
    h = re.sub(r'(?is)<(script|style).*?</\1>', ' ', h)
    h = re.sub(r'(?i)</(p|div|li|h\d)>', '\n', h)
    h = re.sub(r'<[^>]+>', '', h)
    return html.unescape(h).replace('\xa0', ' ')


if __name__ == '__main__':
    por_cap, falhas, sem = {}, [], []
    for autor, nome, rel in DOCS:
        url = V + rel
        slug = re.sub(r'[^a-z0-9]+', '-', rel.lower())[-60:]
        try:
            t = limpo(C.ler(C.baixar(url, f'modernos/papas/{slug}', minimo=20000)))
        except Exception as e:  # noqa
            falhas.append(f'{autor}, {nome}: {str(e)[:80]}')
            print('  falhou', nome)
            continue
        achou = 0
        linhas = [l.strip() for l in t.split('\n') if l.strip()]
        for i, l in enumerate(linhas):
            for m in RX.finditer(l):
                cap = int(m.group(1))
                if cap not in C.CAPS:
                    continue
                nota = bool(re.match(r'^(\(\d+\)|\[\d+\]|\d+\.)\s*(Cf\.|Cfr|Ver|Pr|Prov|[A-Z])', l)) and len(l) < 400 or len(l) < 200
                ctx = l[max(0, m.start() - 220):m.end() + 60].strip()
                por_cap.setdefault(cap, []).append((autor, nome, url, m.group(2), ctx, 'nota' if nota else 'texto'))
                achou += 1
        if not achou:
            sem.append(f'{autor}, {nome}')
        print(nome, achou)
    n = 0
    for cap in C.CAPS:
        itens = list(dict.fromkeys(por_cap.get(cap, [])))
        if not itens:
            C.ausente(cap, G, 'Papas (documentos varridos por «Pr N, v» em vatican.va, pt): nenhuma citação deste capítulo.')
            continue
        partes = [f'**[{a}, {nm}; cita Pr {cap},{vs} ({tp}); {u}]**\n\n«…{ctx}…»' for a, nm, u, vs, ctx, tp in itens]
        C.gravar(cap, 'papas-citacoes-de-proverbios', f'Papas: documentos que citam Provérbios {cap}',
                 {'Autor': 'Papas (João Paulo II, Bento XVI, Francisco, Leão XIV)', 'Obra': '; '.join(sorted({nm for _, nm, *_ in itens})), 'Passagem': f'Pr {cap}: ' + '; '.join(sorted({vs for *_, vs, _, _ in itens})),
                  'Edição': 'Santa Sé (vatican.va), português', 'Fonte': ' ; '.join(sorted({u for _, _, u, *_ in itens})),
                  'Cobre': 'só a frase em volta da referência (citação curta; direitos da LEV; o resto fica no link)', 'Oriental': 'não', 'Língua': 'pt'},
                 '\n\n'.join(partes), nota='Achado por «Pr N, v» no texto ou nas notas; conferir o versículo e o contexto no link. Corte curto: não é o comentário inteiro.', uso='citação curta (direitos autorais); só o essencial e o link')
        n += 1
        print(f'Pr {cap}: {len(itens)}')
    for f in falhas:
        C.pista(1, G, f'Papas: documento NÃO baixado ({f})')
    C.gravar_extras(G)
    C.finalizar()
    M.registrar(G, 'Papas (vatican.va pt): citações curtas de Provérbios', [c for c in C.CAPS if c in por_cap], f'{n} arquivos; falharam {len(falhas)}: {"; ".join(falhas)[:300]}; sem citação: {"; ".join(sem)[:300]}')
