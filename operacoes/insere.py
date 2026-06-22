from rich.console import Console
from rich.prompt import Prompt

from db import get_connection


console = Console()


def inserir_aposta():
  nome = Prompt.ask("Nome do apostador").strip()
  selecao = Prompt.ask("Seleção apostada").strip()
  valor_texto = Prompt.ask("Valor da aposta", default="10")

  try:
    valor = float(valor_texto)
  except ValueError:
    console.print("[red]Valor inválido.[/red]")
    return

  if valor < 10:
    console.print("[red]O valor mínimo da aposta é R$ 10,00.[/red]")
    return

  with get_connection() as conexao:
    with conexao.cursor() as cursor:
      cursor.execute(
        "INSERT INTO apostas (nome, selecao, valor) VALUES (%s, %s, %s)",
        (nome, selecao, valor),
      )

  console.print("[green]Aposta cadastrada com sucesso.[/green]")

