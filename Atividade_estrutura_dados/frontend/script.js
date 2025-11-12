const API_BASE = "http://localhost:8000";

async function api(path, options = {}) {
  const res = await fetch(API_BASE + path, {
    headers: { "Content-Type": "application/json" },
    ...options,
  });
  if (!res.ok) throw new Error(await res.text());
  return res.json();
}

async function cadastrarProduto() {
  const nome = document.getElementById("nome").value;
  const pai = document.getElementById("pai").value || null;
  const qtd = parseFloat(document.getElementById("qtd").value);
  const preco = parseFloat(document.getElementById("preco").value);

  if (!nome || isNaN(qtd) || isNaN(preco))
    return alert("Preencha todos os campos corretamente.");

  try {
    await api("/produtos/", {
      method: "POST",
      body: JSON.stringify([
        { name: nome, parent_name: pai, qty: qtd, unit_cost: preco },
      ]),
    });
    alert("Produto cadastrado com sucesso!");
    document.querySelector("form").reset();
  } catch (e) {
    alert("Erro: " + e.message);
  }
}

async function carregarLista() {
  const container = document.getElementById("lista");
  if (!container) return;
  container.innerHTML = "Carregando...";
  try {
    const produtos = await api("/produtos/");
    if (produtos.length === 0)
      return (container.innerHTML = "<p>Nenhum item cadastrado.</p>");
    container.innerHTML = produtos
      .map(
        (p) => `
      <div class="list-item">
        <div><strong>${p.name}</strong><br><small>pai: ${
          p.parent_name || "-"
        } | qtd: ${p.qty} | preço: ${p.unit_cost}</small></div>
        <div>
          <button onclick="explodir('${p.name}')">Explosão</button>
          <button onclick="implodir('${p.name}')">Implosão</button>
          <button onclick="excluirProduto('${p.name}')">Excluir</button>
        </div>
      </div>
    `
      )
      .join("");
  } catch (e) {
    container.innerHTML = "Erro: " + e.message;
  }
}

async function atualizarPreco() {
  const nome = document.getElementById("nome").value;
  const preco = parseFloat(document.getElementById("preco").value);
  if (!nome || isNaN(preco)) return alert("Preencha corretamente.");
  try {
    const response = await fetch(
      `${API_BASE}/componentes/${encodeURIComponent(
        nome
      )}/preco?novo_preco=${preco}`,
      {
        method: "PUT",
        headers: { "Content-Type": "application/json" },
      }
    );
    if (!response.ok) throw new Error(await response.text());
    const r = await response.json();
    alert(r.msg || "Preço atualizado com sucesso!");
    document.querySelector("form").reset();
  } catch (e) {
    alert("Erro ao atualizar: " + e.message);
  }
}

async function excluirProduto(nome) {
  if (!confirm(`Deseja realmente excluir ${nome}?`)) return;
  try {
    await api(`/produtos/${encodeURIComponent(nome)}`, { method: "DELETE" });
    alert("Excluído!");
    carregarLista();
  } catch (e) {
    alert("Erro: " + e.message);
  }
}

async function explodir(nome) {
  const result = document.getElementById("resultado");
  if (result) result.textContent = "Carregando estrutura do produto...";
  try {
    const data = await api(`/produtos/${encodeURIComponent(nome)}/explosao`);
    let texto = `📦 EXPLOSÃO DO PRODUTO: ${nome}\n`;
    texto += `Valor Total: R$ ${data.total.toFixed(2)}\n\n`;
    texto += "Estrutura da Árvore:\n";
    texto += JSON.stringify(data, null, 2);
    result.textContent = texto;
  } catch (e) {
    result.textContent = "❌ Erro ao carregar explosão: " + e.message;
  }
}

async function implodir(nome) {
  const qtd = document.getElementById("quantidade")
    ? parseInt(document.getElementById("quantidade").value) || 1
    : 1;
  const result = document.getElementById("resultado");
  if (result) result.textContent = "Calculando custo total...";
  try {
    const data = await api(
      `/produtos/${encodeURIComponent(nome)}/implosao?quantidade=${qtd}`
    );
    let texto = `🔧 IMPLOSÃO DO PRODUTO: ${data.produto}\n`;
    texto += `Quantidade a Produzir: ${data.quantidade}\n`;
    texto += `Custo Unitário: R$ ${data.total_unitario.toFixed(2)}\n`;
    texto += `Custo Total: R$ ${data.total.toFixed(2)}\n\n`;
    texto += "Componentes Necessários:\n";
    for (const [comp, qtd_comp] of Object.entries(data.componentes)) {
      texto += `  • ${comp}: ${qtd_comp}\n`;
    }
    result.textContent = texto;
  } catch (e) {
    result.textContent = "❌ Erro ao calcular implosão: " + e.message;
  }
}

async function testeCaneta() {
  const result = document.getElementById("resultado");
  if (result) result.textContent = "Carregando teste da caneta...";
  try {
    const data = await api("/teste/caneta", { method: "POST" });
    result.textContent =
      "🎯 TESTE 1 - CANETA\n\n" + JSON.stringify(data, null, 2);
  } catch (e) {
    result.textContent = "Erro: " + e.message;
  }
}

async function testeComputador() {
  const result = document.getElementById("resultado");
  if (result) result.textContent = "Carregando teste do computador...";
  try {
    const data = await api("/teste/computador", { method: "POST" });
    result.textContent =
      "🖥️  TESTE 2 - COMPUTADOR\n\n" + JSON.stringify(data, null, 2);
  } catch (e) {
    result.textContent = "Erro: " + e.message;
  }
}

async function exibirArvoreTexto(nome) {
  const result = document.getElementById("resultado");
  if (result) result.textContent = "Carregando estrutura da árvore...";
  try {
    const data = await api(`/arvore/texto/${encodeURIComponent(nome)}`);
    result.textContent =
      data.arvore_texto + "\n\n" + `Valor Total: R$ ${data.valor_total}`;
  } catch (e) {
    result.textContent = "Erro: " + e.message;
  }
}
