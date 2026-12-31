// Traz um capítulo do projeto antigo (Software MEU/biblia, a tradução de partida) para
// conteudo/<livro>/<cap>.json, no formato da Bíblia Taioé. Só cria: não sobrescreve um capítulo
// que já exista, porque a partir daqui o texto vivo é o da Taioé (decisão do Gere, 17/10/2026).
//
//   node ferramentas/importar.mjs salmos 33
//
// Na primeira vez, cria conteudo/livros.json (o registro dos livros, na ordem do cânon); depois
// ele é da Taioé (os Evangelhos, que no projeto antigo são só a harmonia, entram aqui como livros).
//
// Mateus, Marcos, Lucas e João se remontam da harmonia (evangelhos.js, 202 tópicos): os versículos
// do capítulo, em ordem, com o título do tópico como subtítulo provisório (pesquisa/fontes/evangelhos.md).
// O projeto antigo se procura ao lado do taioe e, num worktree, em ~/Geremias; ou na variável ANTIGO.
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import vm from 'node:vm';
import { fileURLToPath } from 'node:url';

const RAIZ = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const ANTIGO = [
  process.env.ANTIGO,
  path.resolve(RAIZ, '..', '..', 'leitura', 'biblia'),   // taioe/biblia → Software MEU/leitura/biblia
  path.join(os.homedir(), 'Geremias', 'Software MEU', 'leitura', 'biblia'),
].find((p) => p && fs.existsSync(path.join(p, 'dados-livros.js')));
if (!ANTIGO) { console.error('projeto antigo não encontrado: indicar a pasta na variável ANTIGO'); process.exit(1); }
const EVANGELHOS = { mateus: 'Mateus', marcos: 'Marcos', lucas: 'Lucas', joao: 'João' };
const [livro, capTxt] = process.argv.slice(2);
const cap = Number(capTxt);
if (!livro || !Number.isInteger(cap) || cap < 1) {
  console.error('uso: node ferramentas/importar.mjs <livro> <capítulo>');
  process.exit(1);
}

const ctx = { window: {} };
vm.createContext(ctx);
vm.runInContext(fs.readFileSync(path.join(ANTIGO, 'dados-livros.js'), 'utf8'), ctx);
const LIVROS = ctx.window.LIVROS_SEED;
const fonte = EVANGELHOS[livro] ? 'evangelhos' : livro;
if (!LIVROS[fonte]) { console.error(`livro desconhecido: ${livro}`); process.exit(1); }
ctx.window.TEXTOS_SEED = ctx.window.TEXTOS_SEED || {};
ctx.window.TEXTOS_SEED[fonte] = ctx.window.TEXTOS_SEED[fonte] || {};
vm.runInContext(fs.readFileSync(path.join(ANTIGO, 'livros', `${fonte}.js`), 'utf8'), ctx);
const versos = EVANGELHOS[livro] ? daHarmonia() : ctx.window.TEXTOS_SEED[livro][cap];
if (!versos) { console.error(`${livro} ${cap} não existe no projeto antigo`); process.exit(1); }

// O capítulo de um Evangelho, a partir dos tópicos da harmonia. Versículo que está em dois tópicos:
// partido entre eles (Mc 14,18), junta-se; repetido, vale o do tópico indicado em REPETIDOS.
function daHarmonia() {
  const REPETIDOS = {
    'mateus 14,3': 88, 'mateus 14,4': 88, 'mateus 14,5': 88,   // 29, «Prisão de João Batista», é o paralelo
    'lucas 9,43': 99,                                          // o 102 só traz a primeira metade
    'joao 13,38': 177,
  };
  const PARTIDOS = new Set(['marcos 14,18']);
  const titulos = {};
  for (const grupo of ctx.window.HARMONIA) for (const t of grupo.t) titulos[t.n] = t.t;
  const porVerso = new Map();
  for (const [n, itens] of Object.entries(ctx.window.TEXTOS_SEED.evangelhos)) {
    let dentro = false;
    for (const item of itens) {
      if (item.p) {
        const m = /^(\S+) (\d+):/.exec(item.p);
        if (!m) throw new Error(`tópico ${n}: passagem que não entendo: ${item.p}`);
        dentro = m[1] === EVANGELHOS[livro] && Number(m[2]) === cap;
      } else if (dentro) {
        if (!porVerso.has(item.v)) porVerso.set(item.v, []);
        porVerso.get(item.v).push({ topico: Number(n), ...item });
      }
    }
  }
  const saida = [];
  let anterior = null;
  for (const v of [...porVerso.keys()].sort((a, b) => a - b)) {
    let itens = porVerso.get(v);
    const ref = `${livro} ${cap},${v}`;
    if (itens.length > 1 && !PARTIDOS.has(ref)) {
      itens = itens.filter((i) => i.topico === REPETIDOS[ref]);
      if (itens.length !== 1) throw new Error(`${ref}: em mais de um tópico, sem regra em REPETIDOS`);
    }
    const { topico } = itens[0];
    if (topico !== anterior) {
      if (!titulos[topico]) throw new Error(`tópico ${topico} sem título`);
      saida.push({ s: titulos[topico] });
      anterior = topico;
    }
    const nota = itens.map((i) => i.n).filter(Boolean).join(' ');
    saida.push({ v, t: itens.map((i) => i.t).join(' '), ...(nota ? { n: nota } : {}) });
  }
  return saida.length ? saida : null;
}

// Registro dos livros: id, nome, grupo, capítulos. Só na primeira vez: depois ele é da Taioé
// (73 livros, com o testamento e os quatro Evangelhos) e não se sobrescreve.
const arqLivros = path.join(RAIZ, 'conteudo', 'livros.json');
if (!fs.existsSync(arqLivros)) {
  const registro = Object.entries(LIVROS).map(([id, l]) => ({ id, nome: l.nome, grupo: l.grupo, capitulos: l.capitulos }));
  fs.writeFileSync(arqLivros, JSON.stringify(registro, null, 1) + '\n');
}

const destino = path.join(RAIZ, 'conteudo', livro, String(cap).padStart(3, '0') + '.json');
if (fs.existsSync(destino)) { console.error(`${destino} já existe: o texto vivo é o da Taioé`); process.exit(1); }

// As notas saem do versículo e vão para a lista de notas (uma por item, com id estável).
const notas = [];
const texto = versos.map((v) => {
  const o = { ...v };
  if (o.n) { notas.push({ id: `n${String(notas.length + 1).padStart(2, '0')}`, v: o.v, texto: o.n, origem: 'projeto antigo' }); delete o.n; }
  return o;
});
// Trechos: cada subtítulo abre um; sem subtítulo, o capítulo é um trecho só.
const trechos = [];
texto.forEach((v, i) => {
  if (v.s) trechos.push({ id: String(trechos.length + 1), titulo: v.s, de: texto[i + 1] ? texto[i + 1].v : null });
});
if (!trechos.length) trechos.push({ id: '1', titulo: null, de: texto[0].v });

const capitulo = {
  livro, cap,
  estado: 'em preparo',
  atualizado: new Date().toISOString().slice(0, 10),
  trechos, texto, notas,
  comentarios: {},
};
fs.mkdirSync(path.dirname(destino), { recursive: true });
fs.writeFileSync(destino, JSON.stringify(capitulo, null, 1) + '\n');
console.log(`${destino}: ${texto.length} itens, ${notas.length} notas`);
