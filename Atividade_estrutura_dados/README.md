# 🎯 Sistema de Gestão de Fórmulas - Árvore Genérica

Um sistema completo em Python com FastAPI para gerenciar produtos e seus componentes utilizando **estrutura de árvore genérica**.

## 📋 Requisitos Atendidos

✅ **Cadastro de Produtos** - Crie produtos raiz e seus componentes  
✅ **CRUD Completo** - Adicionar, visualizar, atualizar e deletar produtos  
✅ **Explosão da Árvore** - Visualize todos os componentes de um produto  
✅ **Implosão** - Calcule o custo total para produzir uma quantidade específica  
✅ **Atualização de Preços** - Altere preços dos componentes  
✅ **Interface Gráfica** - Frontend em HTML/CSS/JavaScript  
✅ **Persistência em Banco de Dados** - Salvamento em JSON  
✅ **Testes Predefinidos** - Exemplos de Caneta e Computador

## 🚀 Como Executar

### 1. Instalar Dependências

```bash
pip install fastapi uvicorn
```

### 2. Iniciar o Backend (API FastAPI)

Na pasta `back_end`:

```bash
python -m uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

O backend estará disponível em: **http://localhost:8000**  
API Docs (Swagger): **http://localhost:8000/docs**

### 3. Iniciar o Frontend

Em outro terminal, na pasta `frontend`:

```bash
python servidor.py
```

O frontend estará disponível em: **http://localhost:3000**

## 📱 Funcionalidades

### 🎯 Página Principal

- Acesso rápido a todas as operações
- Botões para testes com Caneta e Computador
- Visualização de resultados em tempo real

### ➕ Cadastrar Produto

- Crie produtos raiz (sem pai)
- Crie componentes filhos indicando o produto pai
- Suporte a quantidades e custos unitários
- Autocomplete com lista de produtos pai

### 📋 Listar Produtos

- Veja todos os produtos e componentes cadastrados
- Informações de quantidade e preço
- Botões rápidos para explosão, implosão e exclusão

### 💥 Explosão

- Visualize a estrutura completa da árvore em JSON
- Veja também a árvore em formato de texto indentado
- Cálculo automático do valor total do produto

### 🔧 Implosão

- Informe a quantidade a produzir
- Sistema calcula:
  - Custo unitário do produto
  - Custo total para a quantidade desejada
  - Quantidade exata de cada componente necessário

### ✏️ Atualizar Preço

- Altere o preço de qualquer componente
- Veja lista de todos os componentes cadastrados
- Clique em "Editar Preço" para rapidamente atualizar

### 🗑️ Excluir Produto

- Remova produtos e componentes do banco de dados
- Confirmação de segurança antes de deletar

## 🧪 Testes

Execute os testes predefinidos clicando nos botões na página inicial:

- **Teste 1: Caneta** - Demonstra uma árvore com estrutura de produto simples
- **Teste 2: Computador** - Demonstra uma árvore com estrutura mais complexa

## 📊 Estrutura da Árvore Genérica

O sistema utiliza uma árvore genérica com a seguinte estrutura:

```
Computador (R$ 2500.00)
├── Gabinete (R$ 800.00)
│   ├── Placa-Mãe (R$ 500.00)
│   │   ├── CPU (R$ 1000.00)
│   │   ├── Memória RAM (R$ 200.00) x2
│   │   └── Chipset (R$ 150.00)
│   ├── Fonte de Alimentação (R$ 300.00)
│   └── Armazenamento (R$ 0.00)
│       ├── HDD (R$ 250.00)
│       └── SSD (R$ 400.00)
├── Monitor (R$ 900.00)
│   ├── Tela LCD (R$ 600.00)
│   └── Carcaça (R$ 100.00)
└── Periféricos (R$ 0.00)
    ├── Teclado (R$ 100.00)
    └── Mouse (R$ 80.00)
```

## 🔧 API Endpoints

### GET `/`

Teste simples da API

### POST `/produtos/`

Cadastra um ou mais produtos

**Payload:**

```json
[
  {
    "name": "Computador",
    "parent_name": null,
    "qty": 1,
    "unit_cost": 2500.0
  }
]
```

### GET `/produtos/`

Lista todos os produtos cadastrados

### GET `/produtos/{nome}/explosao`

Retorna a árvore completa do produto em JSON com estrutura aninhada

### GET `/produtos/{nome}/implosao?quantidade={qtd}`

Calcula custo total e quantidade de componentes para produzir

### PUT `/componentes/{nome}/preco?novo_preco={valor}`

Atualiza o preço unitário de um componente

### DELETE `/componentes/{nome}`

Deleta um componente do banco de dados

### POST `/teste/caneta`

Carrega exemplo de teste com Caneta

### POST `/teste/computador`

Carrega exemplo de teste com Computador

### GET `/arvore/texto/{nome}`

Exibe a árvore em formato de texto indentado

## 📁 Estrutura de Pastas

```
Atividade_estrutura_dados/
├── back_end/
│   ├── main.py          # API FastAPI
│   ├── dados.json       # Banco de dados JSON
│   └── __pycache__/
├── frontend/
│   ├── index.html       # Página principal
│   ├── cadastrar.html   # Cadastro de produtos
│   ├── listar.html      # Listagem
│   ├── explosao.html    # Explosão da árvore
│   ├── implosao.html    # Implosão (custo total)
│   ├── atualizar.html   # Atualizar preços
│   ├── excluir.html     # Deletar produtos
│   ├── script.js        # Lógica JavaScript
│   ├── style.css        # Estilos
│   └── servidor.py      # Servidor HTTP do frontend
```

## 💡 Como Usar

1. **Crie um produto raiz** (ex: Computador)

   - Na página "Cadastrar", deixe "Produto Pai" vazio
   - Insira nome, quantidade (1) e custo

2. **Adicione componentes** (ex: Placa-Mãe)

   - Na página "Cadastrar", indique o pai (ex: Computador)
   - Insira nome, quantidade e custo

3. **Visualize a explosão**

   - Na página "Explosão", selecione o produto
   - Clique em "Gerar Explosão" para ver a árvore em JSON
   - Clique em "Ver Árvore em Texto" para ver indentado

4. **Calcule a implosão**

   - Na página "Implosão", selecione o produto e quantidade
   - Sistema mostra custo total e quantidade de cada componente

5. **Atualize preços**
   - Na página "Atualizar", selecione um componente
   - Digite o novo preço e clique em "Atualizar"

## 🎓 Conceitos Implementados

- **Árvore Genérica**: Estrutura de dados com número variável de filhos
- **Busca em Árvore**: Localização de produtos pela raiz
- **Cálculo Recursivo**: Soma de custos percorrendo toda a árvore
- **Multiplicação em Cascata**: Quantidade de componentes em lotes
- **Persistência**: Gravação em JSON

## 📝 Autor

Sistema de Estrutura de Dados - Árvore Genérica  
Data: Novembro de 2025

---

**Pronto para usar! 🚀**
