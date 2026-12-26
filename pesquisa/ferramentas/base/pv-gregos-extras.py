"""Provérbios, grupo gregos: ausentes e pistas sem texto cortado (Hipólito, catenas, Crisóstomo autêntico, Basílio, Hesíquio etc.).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pv-gregos-extras.py"""
import os, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _proverbios_comum as C
_s = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pv-gregos-comum.py'))
G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)
A = lambda l: C.ausente(1, 'gregos-extras', l)
P = lambda l: C.pista(1, 'gregos-extras', l)
A('Hipólito de Roma, *In Proverbia* (fragmentos de catena, PG 10, 616–629; fragmentos em siríaco/armênio): o khazarzar só tem o ANF em inglês (pasta «Hippolytus_PG 10» sem PDF do grego); nada de grego baixável. Ver pista.')
P('Hipólito, fragmentos *In Proverbia* (PG 10, 616 ss.; Achelis, GCS 1/2): procurar no archive.org (PG 10) e na catena de Procópio; não obtido.')
A('São Crisóstomo: não há comentário autêntico a Provérbios; só os *Fragmenta in Proverbia* da catena (PG 64, 659–740), cortados em `crisostomo-fragm-prov`; as citações autênticas estão em `crisostomo-passagens`.')
A('São Basílio: não comentou Provérbios além da Homilia 12 (cap. 1); a «Hom. 13» do PG 31 é sobre o Batismo. Pr 8,22 em Adv. Eunomium II (cap. 8).')
A('Gregório Nazianzeno e Gregório de Nissa: sem comentário corrido a Provérbios; só Pr 8,22 (Or. 30,2; C. Eunomium I e III) e as passagens (`*-passagens`).')
A('Santo Atanásio: sem comentário a Provérbios; Pr 8,22 em Contra Arianos I–III (cortado II, 44–82; ver pista para II, 18–43).')
P('Catena grega de Provérbios (Procópio de Gaza, *Commentarii*, é o texto cortado em `procopio-comm-prov`, do OCR; a catena de Nicetas/Ecumênio sobre Provérbios, PG 87 e 106, e a ed. Mai, *Nova Patrum Bibliotheca*): sem texto digital limpo; OCR do archive.org ilegível em grego.')
P('Hesíquio de Jerusalém, Teodoreto de Ciro e Cirilo de Alexandria: Cirilo tem só *Fragmentum in Proverbia* (cap. 8, PG 77) e o Thesaurus XV; Teodoreto não comentou Provérbios (só *Quaestiones*, que não os tratam).')
P('Eusébio de Cesareia (Contra Marcelo II, 3; De ecclesiastica theologia III, 2, sobre Pr 8,22 e o debate arianos × Marcelo): texto grego em GCS 14; não baixado, mas as menções a Pr estão em `eusebio-passagens`.')
P('Clemente de Alexandria (*Stromata* II e VI citam Provérbios por versículo) e Orígenes (*De principiis* I, 2; *Contra Celso*): ver `clemente-passagens` e `origenes-passagens`.')
P('Efrém grego e siríacos católicos: sem comentário a Provérbios (ver `_ausentes-ori-siriaco`); Isho`dad, Teodoro bar Koni, Dionísio bar Salibi, Narsai, Filoxeno: SÓ PISTA (fora da comunhão com Roma).')
P('Evágrio Pôntico (condenado em 553): `evagrio-scholia-prov` e `evagrio-expositio-prov`, só pista; muitos dos «Orígenes» de PG 17 são dele.')
C.gravar_extras('gregos-extras'); C.finalizar()
G.registrar('pv-gregos-extras', 'Ausentes e pistas sem texto (Hipólito, catenas, Crisóstomo, Basílio…)', [1], 0, '')
