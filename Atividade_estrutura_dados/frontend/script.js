const API_BASE = "http://localhost:8000";

async function api(path, options = {}) {
  const res = await fetch(API_BASE + path, {
    headers: { "Content-Type": "application/json" },
    ...options
  });
  if (!res.ok) throw new Error(await res.text());
  return res.json();
}

async function cadastrarProduto() {
  const nome = document.getElementById("nome").value;
  const pai = document.getElementById("pai").value || null;
  const qtd = parseFloat(document.getElementById("qtd").value);
  const preco = parseFloat(document.getElementById("preco").value);

  if (!nome || isNaN(qtd) || isNaN(preco)) return alert("Preencha todos os campos corretamente.");

  try {
    await api("/produtos/", { method: "POST", body: JSON.stringify([{ name: nome, parent_name: pai, qty: qtd, unit_cost: preco }]) });
    alert("Produto cadastrado com sucesso!");
    document.querySelector("form").reset();
  } catch (e) { alert("Erro: " + e.message); }
}

async function carregarLista() {
  const container = document.getElementById("lista");
  if (!container) return;
  container.innerHTML = "Carregando...";
  try {
    const produtos = await api("/produtos/");
    if (produtos.length === 0) return container.innerHTML = "<p>Nenhum item cadastrado.</p>";
    container.innerHTML = produtos.map(p => `
      <div class="list-item">
        <div><strong>${p.name}</strong><br><small>pai: ${p.parent_name || '-'} | qtd: ${p.qty} | preço: ${p.unit_cost}</small></div>
        <div>
          <button onclick="explodir('${p.name}')">Explosão</button>
          <button onclick="implodir('${p.name}')">Implosão</button>
          <button onclick="excluirProduto('${p.name}')">Excluir</button>
        </div>
      </div>
    `).join("");
  } catch (e) { container.innerHTML = "Erro: " + e.message; }
}

async function atualizarPreco() {
  const nome = document.getElementById("nome").value;
  const preco = parseFloat(document.getElementById("preco").value);
  if (!nome || isNaN(preco)) return alert("Preencha corretamente.");
  try {
    const r = await api(`/componentes/${encodeURIComponent(nome)}/preco?novo_preco=${preco}`, { method: "PUT" });
    alert(r.msg || "Preço atualizado!");
  } catch (e) { alert("Erro: " + e.message); }
}

async function excluirProduto(nome) {
  if (!confirm(`Deseja realmente excluir ${nome}?`)) return;
  try {
    await api(`/produtos/${encodeURIComponent(nome)}`, { method: "DELETE" });
    alert("Excluído!");
    carregarLista();
  } catch (e) { alert("Erro: " + e.message); }
}

async function explodir(nome) {
  const result = document.getElementById("resultado");
  if (result) result.textContent = "Carregando...";
  try {
    const data = await api(`/produtos/${encodeURIComponent(nome)}/explosao`);
    result.textContent = JSON.stringify(data, null, 2);
  } catch (e) { result.textContent = "Erro: " + e.message; }
}

async function implodir(nome) {
  const qtd = document.getElementById("quantidade") ? document.getElementById("quantidade").value : 1;
  const result = document.getElementById("resultado");
  if (result) result.textContent = "Carregando...";
  try {
    const data = await api(`/produtos/${encodeURIComponent(nome)}/implosao?quantidade=${qtd}`);
    result.textContent = JSON.stringify(data, null, 2);
  } catch (e) { result.textContent = "Erro: " + e.message; }
}

