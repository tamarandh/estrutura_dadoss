from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Optional, Dict
from pydantic import BaseModel
import json, os

DB_FILE = os.path.join(os.path.dirname(__file__), "dados.json")


class ItemFormula(BaseModel):
    name: str
    parent_name: Optional[str]
    qty: int
    unit_cost: float
    children: Optional[List["ItemFormula"]] = []  

ItemFormula.model_rebuild() 

def salvar_dados(itens):
    with open(DB_FILE, "w", encoding="utf-8") as f:
        json.dump(itens, f, indent=2, ensure_ascii=False)

def carregar_dados():
    if os.path.exists(DB_FILE):
        with open(DB_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def build_tree(itens: List[Dict]) -> Dict[str, ItemFormula]:
    nodes = {}
    for it in itens:
        # Criar ItemFormula sem parent_name e children
        nome = it["name"]
        pai = it.get("parent_name")
        qtd = it["qty"]
        custo = it["unit_cost"]
        nodes[nome] = ItemFormula(name=nome, parent_name=pai, qty=qtd, unit_cost=custo, children=[])
    
    # Montar a árvore ligando pais e filhos
    for it in itens:
        parent = it.get("parent_name")
        if parent and parent in nodes:
            nodes[parent].children.append(nodes[it["name"]])
    
    return nodes

def find_root(nome: str, nodes: Dict[str, ItemFormula]) -> Optional[ItemFormula]:
    return nodes.get(nome)

def calcular_total(node: ItemFormula) -> float:
    total = node.qty * node.unit_cost
    for c in node.children:
        total += calcular_total(c)
    return total

def listar_componentes(node: ItemFormula, multiplicador=1):
    lista = {}
    def percorrer(n: ItemFormula, mult):
        qtd_final = n.qty * mult
        lista[n.name] = lista.get(n.name, 0) + qtd_final
        for c in n.children:
            percorrer(c, qtd_final)
    percorrer(node, multiplicador)
    return lista

def serialize_tree(node: ItemFormula):
    return {
        "name": node.name,
        "qty": node.qty,
        "unit_cost": node.unit_cost,
        "total": round(calcular_total(node), 2),
        "children": [serialize_tree(c) for c in node.children],
    }

app = FastAPI(title="Atividade")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {"msg": "API de Fórmulas rodando com JSON"}

@app.post("/produtos/")
def cadastrar_produtos(itens: List[ItemFormula]):
    salvar_dados([i.dict(exclude_none=True) for i in itens])
    return {"msg": f"{len(itens)} itens cadastrados com sucesso"}

@app.get("/produtos/")
def listar_itens():
    return carregar_dados()


@app.get("/produtos/{nome}/explosao")
def explosao(nome: str):
    itens = carregar_dados()
    if not itens:
        raise HTTPException(404, "Nenhum produto cadastrado")

    nodes = build_tree(itens)
    raiz = find_root(nome, nodes)
    if not raiz:
        raise HTTPException(404, "Produto não encontrado")

    return serialize_tree(raiz)

@app.get("/produtos/{nome}/implosao")
def implosao(nome: str, quantidade: int = 1):
    itens = carregar_dados()
    if not itens:
        raise HTTPException(404, "Nenhum produto cadastrado")

    nodes = build_tree(itens)
    raiz = find_root(nome, nodes)
    if not raiz:
        raise HTTPException(404, "Produto não encontrado")

    total_unitario = round(calcular_total(raiz), 2)
    total = round(total_unitario * quantidade, 2)
    componentes = listar_componentes(raiz, quantidade)

    return {
        "produto": nome,
        "quantidade": quantidade,
        "total_unitario": total_unitario,
        "total": total,
        "componentes": componentes,
    }

@app.put("/componentes/{nome}/preco")
def atualizar_preco(nome: str, novo_preco: float):
    itens = carregar_dados()
    found = False

    for item in itens:
        if item["name"].lower() == nome.lower():
            item["unit_cost"] = novo_preco
            found = True

    if not found:
        raise HTTPException(404, "Componente não encontrado")

    salvar_dados(itens)
    return {"msg": f"Preço de {nome} atualizado para {novo_preco:.2f}"}

@app.delete("/componentes/{nome}")
def deletar_componente(nome: str):
    itens = carregar_dados()
    itens_filtrados = [i for i in itens if i["name"].lower() != nome.lower()]
    
    if len(itens_filtrados) == len(itens):
        raise HTTPException(404, "Componente não encontrado")
    
    salvar_dados(itens_filtrados)
    return {"msg": f"Componente {nome} deletado com sucesso"}

@app.post("/teste/caneta")
def teste_caneta():
    """Teste 1: Caneta"""
    itens_caneta = [
        {"name": "Caneta", "parent_name": None, "qty": 1, "unit_cost": 2.50, "children": []},
        {"name": "Tinta", "parent_name": "Caneta", "qty": 1, "unit_cost": 0.80, "children": []},
        {"name": "Pigmento", "parent_name": "Tinta", "qty": 1, "unit_cost": 0.30, "children": []},
        {"name": "Solvente", "parent_name": "Tinta", "qty": 1, "unit_cost": 0.50, "children": []},
        {"name": "Corpo", "parent_name": "Caneta", "qty": 1, "unit_cost": 1.00, "children": []},
        {"name": "Plástico", "parent_name": "Corpo", "qty": 1, "unit_cost": 0.70, "children": []},
        {"name": "Clip", "parent_name": "Corpo", "qty": 1, "unit_cost": 0.30, "children": []},
        {"name": "Tampa", "parent_name": "Caneta", "qty": 1, "unit_cost": 0.70, "children": []},
        {"name": "Plástico", "parent_name": "Tampa", "qty": 1, "unit_cost": 0.50, "children": []},
        {"name": "Vedação", "parent_name": "Tampa", "qty": 1, "unit_cost": 0.20, "children": []},
    ]
    
    salvar_dados(itens_caneta)
    nodes = build_tree(itens_caneta)
    raiz = find_root("Caneta", nodes)
    
    return {
        "teste": "Caneta",
        "arvore": serialize_tree(raiz),
        "valor_total": round(calcular_total(raiz), 2)
    }

@app.post("/teste/computador")
def teste_computador():
    """Teste 2: Computador"""
    itens_pc = [
        {"name": "Computador", "parent_name": None, "qty": 1, "unit_cost": 2500.00, "children": []},
        {"name": "Gabinete", "parent_name": "Computador", "qty": 1, "unit_cost": 800.00, "children": []},
        {"name": "Placa-Mãe", "parent_name": "Gabinete", "qty": 1, "unit_cost": 500.00, "children": []},
        {"name": "CPU", "parent_name": "Placa-Mãe", "qty": 1, "unit_cost": 1000.00, "children": []},
        {"name": "Memória RAM", "parent_name": "Placa-Mãe", "qty": 2, "unit_cost": 200.00, "children": []},
        {"name": "Chipset", "parent_name": "Placa-Mãe", "qty": 1, "unit_cost": 150.00, "children": []},
        {"name": "Fonte de Alimentação", "parent_name": "Gabinete", "qty": 1, "unit_cost": 300.00, "children": []},
        {"name": "Armazenamento", "parent_name": "Gabinete", "qty": 1, "unit_cost": 0.00, "children": []},
        {"name": "HDD", "parent_name": "Armazenamento", "qty": 1, "unit_cost": 250.00, "children": []},
        {"name": "SSD", "parent_name": "Armazenamento", "qty": 1, "unit_cost": 400.00, "children": []},
        {"name": "Monitor", "parent_name": "Computador", "qty": 1, "unit_cost": 900.00, "children": []},
        {"name": "Tela LCD", "parent_name": "Monitor", "qty": 1, "unit_cost": 600.00, "children": []},
        {"name": "Carcaça", "parent_name": "Monitor", "qty": 1, "unit_cost": 100.00, "children": []},
        {"name": "Periféricos", "parent_name": "Computador", "qty": 1, "unit_cost": 0.00, "children": []},
        {"name": "Teclado", "parent_name": "Periféricos", "qty": 1, "unit_cost": 100.00, "children": []},
        {"name": "Mouse", "parent_name": "Periféricos", "qty": 1, "unit_cost": 80.00, "children": []},
    ]
    
    salvar_dados(itens_pc)
    nodes = build_tree(itens_pc)
    raiz = find_root("Computador", nodes)
    
    return {
        "teste": "Computador",
        "arvore": serialize_tree(raiz),
        "valor_total": round(calcular_total(raiz), 2)
    }

@app.get("/arvore/texto/{nome}")
def arvore_em_texto(nome: str):
    """Exibe a árvore em formato de texto (explosão)"""
    itens = carregar_dados()
    if not itens:
        raise HTTPException(404, "Nenhum produto cadastrado")
    
    nodes = build_tree(itens)
    raiz = find_root(nome, nodes)
    if not raiz:
        raise HTTPException(404, "Produto não encontrado")
    
    linhas = []
    
    def print_tree(node: ItemFormula, nivel: int = 0):
        indent = "  " * nivel
        linhas.append(f"{indent}{node.name} (Qtd: {node.qty}, Valor: R$ {node.unit_cost:.2f})")
        for child in node.children:
            print_tree(child, nivel + 1)
    
    print_tree(raiz)
    
    return {
        "produto": nome,
        "arvore_texto": "\n".join(linhas),
        "valor_total": round(calcular_total(raiz), 2)
    }
