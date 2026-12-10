"""Santo Tomás de Aquino, *Catena aurea in Matthaeum* sobre Mt 1,5 (Rute na genealogia de Cristo). Grupo `modernos-catena`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/rt-mod-catena.py

Fonte: Corpus Thomisticum, https://www.corpusthomisticum.org/cmt01.html (Catena aurea in Matthaeum, cap. 1–2; latim; cache em
cache/rute/modernos/santos/cmt01.html). Corte por palavra-chave (APROXIMADO): (a) a lectio de «Salmon autem genuit Booz de Rahab. Booz autem genuit Obed ex Ruth»
até «Iesse autem genuit David regem» (Mt 1,5-6); (b) a frase de Ambrósio sobre Lucas e as mulheres da genealogia («Ruth Moabitis ponitur», Mt 1,3-6, mais acima).
Grava só no Rt 4 (a genealogia fecha o livro). A Catena é uma compilação: cada trecho é de um Padre (Crisóstomo, Jerônimo, Ambrósio, Remígio, Rábano, Glosa).
A *Lectura super Matthaeum* de Tomás (cap. 1) não está no Corpus Thomisticum com endereço estável localizado: ver o relatório.
"""
import html, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _rute_comum as C

URL = 'https://www.corpusthomisticum.org/cmt01.html'


def texto():
    p = C.baixar(URL, 'modernos/santos/cmt01.html', minimo=20000)
    h = open(p, encoding='latin-1').read()
    h = re.sub(r'(?is)<script.*?</script>', '', h)
    h = re.sub(r'</?(I|B)>', '', h, flags=re.I)
    h = re.sub(r'(?i)<br\s*/?>|</p>|</P>', '\n', h)
    t = html.unescape(re.sub(r'<[^>]+>', '', h))
    return re.sub(r'[ \t]+', ' ', t)


def main():
    t = texto()
    a = t.index('Accepit autem uxorem nomine Rahab')
    b0 = t.index('Booz autem genuit Obed ex Ruth', a)
    fim = [m.start() for m in re.finditer(r'Iesse autem genuit David', t[b0:])]
    b = b0 + (fim[0] if fim else 6000)
    trecho1 = t[a:b].strip()
    m = re.search(r'unde et in sequentibus Ruth Moabitis ponitur', t)
    i = t.rfind('\n', 0, m.start() - 1500)
    trecho2 = t[i:m.end() + 400].strip()
    corpo = ('**[Catena aurea in Matthaeum, cap. 1, lectio sobre Mt 1,5 (Booz e Rute); achado por palavra-chave]**\n\n' + trecho1 +
             '\n\n**[Catena aurea in Matthaeum, cap. 1, sobre as mulheres da genealogia (Ambrósio, «Ruth Moabitis ponitur»); achado por palavra-chave]**\n\n' + trecho2)
    C.gravar(4, 'tomas-catena-aurea-mt1-rute', 'Santo Tomás de Aquino, Catena aurea in Matthaeum, cap. 1: Rute (Mt 1,5)',
             {'Autor': 'Santo Tomás de Aquino (1225–1274), compilação de Padres (Crisóstomo, Jerônimo, Ambrósio, Remígio, Rábano, Glosa)',
              'Obra': 'Catena aurea in Matthaeum, cap. 1',
              'Passagem': 'Mt 1,5 («Booz autem genuit Obed ex Ruth»), comentário que fala de Rute; Rt 4,13-22 (a genealogia)',
              'Edição': 'Corpus Thomisticum (edição eletrônica, latim); conferir direitos antes do site',
              'Fonte': URL,
              'Cobre': 'Rt 4: só a lectio sobre Mt 1,5 (de «Accepit autem uxorem nomine Rahab» a Mt 1,6) e a frase de Ambrósio que cita «Ruth Moabitis»; corte aproximado',
              'Oriental': 'não', 'Língua': 'la'}, corpo,
             nota='Cada fala é de um Padre citado no início («Chrysostomus super Matth.», «Hieronymus», «Ambrosius super Luc.»): são citações dos Padres gregos em tradução latina; a atribuição é a da Catena.')
    C.finalizar()
    print(len(trecho1), len(trecho2))


if __name__ == '__main__':
    main()
