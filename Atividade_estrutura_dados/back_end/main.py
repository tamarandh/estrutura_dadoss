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
    nodes = {it["name"]: ItemFormula(**it) for it in itens}
    for it in itens:
        parent = it["parent_name"]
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
