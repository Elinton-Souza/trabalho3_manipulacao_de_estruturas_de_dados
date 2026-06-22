from psycopg2.extras import RealDictCursor
from rich.console import Console
from rich.prompt import Prompt

from db import get_connection


console = Console()


def alterar_aposta():
  id_aposta = Prompt.ask("ID da aposta que deseja alterar")

  with get_connection() as conexao:
    with conexao.cursor(cursor_factory=RealDictCursor) as cursor:
      cursor.execute("SELECT id, nome, selecao, valor FROM apostas WHERE id = %s", (id_aposta,))
      aposta = cursor.fetchone()

    if aposta is None:
      console.print("[red]Aposta não encontrada.[/red]")
      return

    nome = Prompt.ask("Nome", default=aposta["nome"]).strip()
    selecao = Prompt.ask("Seleção", default=aposta["selecao"]).strip()
    valor_texto = Prompt.ask("Valor", default=f"{aposta['valor']:.2f}")

    try:
      valor = float(valor_texto)
    except ValueError:
      console.print("[red]Valor inválido.[/red]")
      return

    if valor < 10:
      console.print("[red]O valor mínimo da aposta é R$ 10,00.[/red]")
      return

    with conexao.cursor() as cursor:
      cursor.execute(
        """
        UPDATE apostas
        SET nome = %s, selecao = %s, valor = %s
        WHERE id = %s
        """,
        (nome, selecao, valor, id_aposta),
      )

  console.print("[green]Aposta alterada com sucesso.[/green]")