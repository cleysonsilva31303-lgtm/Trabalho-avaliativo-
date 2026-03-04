
import os
from typing import List
import datetime  # Import direto aqui

class Produto:
    def __init__(self, nome: str, preco: float):
        self.nome = nome
        self.preco = preco

    def __str__(self) -> str:
        return f"{self.nome}: R$ {self.preco:.2f}"

class Carrinho:
    def __init__(self):
        self.produtos: List[Produto] = []
        self.desconto_aplicado = 0.0

    def adicionar_produto(self, produto: Produto) -> None:
        self.produtos.append(produto)
        print(f"Produto '{produto.nome}' adicionado ao carrinho.")

    def remover_produto(self, nome: str) -> bool:
        for i, produto in enumerate(self.produtos):
            if produto.nome.lower() == nome.lower():
                removido = self.produtos.pop(i)
                print(f"Produto '{removido.nome}' removido do carrinho.")
                return True
        print(f"Produto '{nome}' não encontrado no carrinho.")
        return False

    def calcular_total(self) -> float:
        total_sem_desconto = sum(produto.preco for produto in self.produtos)
        total_com_desconto = total_sem_desconto * (1 - self.desconto_aplicado / 100)
        return round(total_com_desconto, 2)

    def aplicar_desconto(self, percentual: float) -> None:
        if 0 <= percentual <= 100:
            self.desconto_aplicado = percentual
            print(f"Desconto de {percentual}% aplicado ao carrinho.")
        else:
            print("Percentual de desconto inválido (deve ser entre 0 e 100).")

    def limpar_desconto(self) -> None:
        self.desconto_aplicado = 0.0
        print("Desconto removido do carrinho.")

    def listar_produtos(self) -> None:
        if not self.produtos:
            print("Carrinho vazio.")
            return
        print("\nProdutos no carrinho:")
        for i, produto in enumerate(self.produtos, 1):
            print(f"{i}. {produto}")
        print(f"Total: R$ {self.calcular_total():.2f} (desconto: {self.desconto_aplicado}%)")

    def gerar_nota_fiscal(self) -> str:
        total = self.c*