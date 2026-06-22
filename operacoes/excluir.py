from rich.console import Console
from rich.prompt import Prompt

from db import get_connection


console = Console()


def excluir_aposta():
	id_aposta = Prompt.ask("Digite o ID da aposta que deseja excluir")

	with get_connection() as conexao:
		with conexao.cursor() as cursor:
			cursor.execute("DELETE FROM apostas WHERE id = %s", (id_aposta,))
			removidas = cursor.rowcount

	if removidas:
		console.print(f"[green]{removidas} aposta(s) excluída(s).[/green]")
	else:
		console.print("[yellow]Nenhuma aposta encontrada para exclusão.[/yellow]")