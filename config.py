from rich.console import Console
from rich.prompt import Prompt

from db import ensure_schema
from operacoes.altera import alterar_aposta
from operacoes.excluir import excluir_aposta
from operacoes.insere import inserir_aposta
from operacoes.lista import listar_apostas
from operacoes.simula import simular_resultado


console = Console()


def exibir_menu():
  console.print("[bold cyan]Sistema de apostas - Copa do Mundo 2026[/bold cyan]")
  console.print("1. Incluir aposta")
  console.print("2. Listar apostas")
  console.print("3. Alterar aposta")
  console.print("4. Excluir aposta")
  console.print("5. Simular resultado")
  console.print("0. Sair")


def main():
  ensure_schema()

  while True:
    exibir_menu()
    opcao = Prompt.ask("Escolha uma opção", choices=["0", "1", "2", "3", "4", "5"], default="0")

    if opcao == "1":
      inserir_aposta()
    elif opcao == "2":
      listar_apostas()
    elif opcao == "3":
      alterar_aposta()
    elif opcao == "4":
      excluir_aposta()
    elif opcao == "5":
      simular_resultado()
    else:
      break


if __name__ == "__main__":
  main()