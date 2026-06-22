from psycopg2.extras import RealDictCursor
from rich.console import Console
from rich.table import Table

from db import get_connection


console = Console()


def listar_apostas():
    with get_connection() as conexao:
        with conexao.cursor(cursor_factory=RealDictCursor) as cursor:
            cursor.execute("SELECT id, nome, selecao, valor FROM apostas ORDER BY nome")
            apostas = cursor.fetchall()

    tabela = Table(title="Apostas cadastradas")
    tabela.add_column("ID", justify="right")
    tabela.add_column("Nome")
    tabela.add_column("Seleção")
    tabela.add_column("Valor", justify="right")

    for aposta in apostas:
        tabela.add_row(
            str(aposta["id"]),
            aposta["nome"],
            aposta["selecao"],
            f"R$ {aposta['valor']:.2f}",
        )

    if apostas:
        console.print(tabela)
    else:
        console.print("[yellow]Nenhuma aposta cadastrada.[/yellow]")