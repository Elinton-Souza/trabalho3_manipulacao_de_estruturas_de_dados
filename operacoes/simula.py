from decimal import Decimal

from psycopg2.extras import RealDictCursor
from rich.console import Console
from rich.prompt import Prompt
from rich.table import Table

from db import get_connection


console = Console()


def simular_resultado():
    selecao_campea = Prompt.ask("Nome da seleção campeã").strip()

    with get_connection() as conexao:
        with conexao.cursor(cursor_factory=RealDictCursor) as cursor:
            cursor.execute("SELECT id, nome, selecao, valor FROM apostas")
            apostas = cursor.fetchall()

    vencedores = [
        aposta for aposta in apostas
        if aposta["selecao"].strip().lower() == selecao_campea.lower()
    ]

    if not vencedores:
        console.print("[yellow]Nenhuma aposta vencedora para essa seleção.[/yellow]")
        return

    total_apostado = sum(Decimal(str(aposta["valor"])) for aposta in apostas)
    total_vencedores = sum(Decimal(str(aposta["valor"])) for aposta in vencedores)

    tabela = Table(title=f"Vencedores - {selecao_campea}")
    tabela.add_column("Nome")
    tabela.add_column("Seleção")
    tabela.add_column("Aposta", justify="right")
    tabela.add_column("Prêmio", justify="right")

    for aposta in vencedores:
        valor_aposta = Decimal(str(aposta["valor"]))
        premio = (total_apostado * valor_aposta / total_vencedores) if total_vencedores else Decimal("0")
        tabela.add_row(
            aposta["nome"],
            aposta["selecao"],
            f"R$ {valor_aposta:.2f}",
            f"R$ {premio:.2f}",
        )

    console.print(tabela)
    console.print(f"[cyan]Total apostado:[/cyan] R$ {total_apostado:.2f}")