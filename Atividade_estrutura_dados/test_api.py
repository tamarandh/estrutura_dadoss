#!/usr/bin/env python3
"""
Script de teste para validar o sistema de Árvore Genérica
"""

import requests
import json
import time

API_BASE = "http://localhost:8000"

def print_resultado(titulo, dados):
    print(f"\n{'='*60}")
    print(f"✅ {titulo}")
    print(f"{'='*60}")
    print(json.dumps(dados, indent=2, ensure_ascii=False))

def test_cadastro():
    """Testa cadastro de um computador simples"""
    print("\n🧪 TESTE 1: Cadastrando Computador com componentes...")
    
    produtos = [
        {"name": "Computador", "parent_name": None, "qty": 1, "unit_cost": 2500.00, "children": []},
        {"name": "Gabinete", "parent_name": "Computador", "qty": 1, "unit_cost": 800.00, "children": []},
        {"name": "Placa-Mãe", "parent_name": "Gabinete", "qty": 1, "unit_cost": 500.00, "children": []},
        {"name": "CPU", "parent_name": "Placa-Mãe", "qty": 1, "unit_cost": 1000.00, "children": []},
        {"name": "Memória RAM", "parent_name": "Placa-Mãe", "qty": 2, "unit_cost": 200.00, "children": []},
    ]
    
    try:
        response = requests.post(f"{API_BASE}/produtos/", json=produtos)
        response.raise_for_status()
        print_resultado("Cadastro Realizado", response.json())
    except Exception as e:
        print(f"❌ Erro no cadastro: {e}")

def test_listar():
    """Testa listagem de produtos"""
    print("\n🧪 TESTE 2: Listando todos os produtos...")
    
    try:
        response = requests.get(f"{API_BASE}/produtos/")
        response.raise_for_status()
        dados = response.json()
        print_resultado(f"Produtos Cadastrados ({len(dados)} itens)", dados)
    except Exception as e:
        print(f"❌ Erro ao listar: {e}")

def test_explosao():
    """Testa explosão da árvore"""
    print("\n🧪 TESTE 3: Explosão do Computador...")
    
    try:
        response = requests.get(f"{API_BASE}/produtos/Computador/explosao")
        response.raise_for_status()
        print_resultado("Explosão - Estrutura da Árvore", response.json())
    except Exception as e:
        print(f"❌ Erro na explosão: {e}")

def test_implosao():
    """Testa implosão (cálculo de custo)"""
    print("\n🧪 TESTE 4: Implosão do Computador (Custo para 10 unidades)...")
    
    try:
        response = requests.get(f"{API_BASE}/produtos/Computador/implosao?quantidade=10")
        response.raise_for_status()
        print_resultado("Implosão - Custo Total e Componentes", response.json())
    except Exception as e:
        print(f"❌ Erro na implosão: {e}")

def test_atualizar_preco():
    """Testa atualização de preço"""
    print("\n🧪 TESTE 5: Atualizando preço da CPU...")
    
    try:
        response = requests.put(f"{API_BASE}/componentes/CPU/preco?novo_preco=1200.00")
        response.raise_for_status()
        print_resultado("Preço Atualizado", response.json())
    except Exception as e:
        print(f"❌ Erro ao atualizar preço: {e}")

def test_implosao_apos_atualizacao():
    """Testa implosão após atualização de preço"""
    print("\n🧪 TESTE 6: Implosão após atualização de preço...")
    
    try:
        response = requests.get(f"{API_BASE}/produtos/Computador/implosao?quantidade=5")
        response.raise_for_status()
        print_resultado("Implosão com Novo Preço", response.json())
    except Exception as e:
        print(f"❌ Erro na implosão: {e}")

def test_arvore_texto():
    """Testa visualização em texto"""
    print("\n🧪 TESTE 7: Árvore em Texto...")
    
    try:
        response = requests.get(f"{API_BASE}/arvore/texto/Computador")
        response.raise_for_status()
        dados = response.json()
        print(f"\n{'='*60}")
        print(f"✅ Árvore do {dados['produto']}")
        print(f"{'='*60}")
        print(dados['arvore_texto'])
        print(f"\nValor Total: R$ {dados['valor_total']:.2f}")
    except Exception as e:
        print(f"❌ Erro ao obter árvore em texto: {e}")

if __name__ == "__main__":
    print("\n" + "="*60)
    print("🎯 TESTES DO SISTEMA DE ÁRVORE GENÉRICA")
    print("="*60)
    
    try:
        # Aguarda o servidor estar pronto
        print("\n⏳ Aguardando servidor estar pronto...")
        for i in range(5):
            try:
                requests.get(f"{API_BASE}/")
                print("✅ Servidor respondendo!")
                break
            except:
                print(f"  Tentativa {i+1}/5... aguardando...")
                time.sleep(1)
        
        # Executa os testes
        test_cadastro()
        time.sleep(1)
        test_listar()
        time.sleep(1)
        test_explosao()
        time.sleep(1)
        test_implosao()
        time.sleep(1)
        test_atualizar_preco()
        time.sleep(1)
        test_implosao_apos_atualizacao()
        time.sleep(1)
        test_arvore_texto()
        
        print("\n" + "="*60)
        print("✅ TODOS OS TESTES COMPLETADOS!")
        print("="*60)
        
    except Exception as e:
        print(f"\n❌ Erro geral: {e}")
