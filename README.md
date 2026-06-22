# Sistema de Apostas — Copa do Mundo 2026

Aplicação de terminal para cadastro e gerenciamento de apostas em seleções da Copa do Mundo 2026. Desenvolvida em Python com banco de dados PostgreSQL (Neon.tech) e interface rica no terminal via biblioteca `rich`.

## Funcionalidades

- Incluir aposta (nome do apostador, seleção e valor mínimo de R$ 10,00)
- Listar apostas cadastradas em ordem alfabética de nome
- Alterar uma aposta existente pelo ID
- Excluir uma aposta pelo ID
- Simular resultado: informa a seleção campeã e exibe os vencedores com o prêmio de cada um, calculado proporcionalmente ao valor apostado

## Estrutura do projeto

```
apostas/
├── config.py              # Ponto de entrada — menu principal
├── db.py                  # Conexão com o banco e criação da tabela
├── requirements.txt       # Dependências do projeto
└── operacoes/
    ├── insere.py          # Cadastrar nova aposta
    ├── lista.py           # Listar apostas
    ├── altera.py          # Alterar aposta pelo ID
    ├── excluir.py         # Excluir aposta pelo ID
    └── simula.py          # Simular campeã e calcular prêmios
```

## Pré-requisitos

- Python 3.8 ou superior
- Conexão com a internet (o banco de dados fica na nuvem)

## Como rodar

**1. Clone o repositório:**
```bash
git clone https://github.com/Elinton-Souza/trabalho3_manipulacao_de_estruturas_de_dados.git
cd trabalho3_manipulacao_de_estruturas_de_dados
```

**2. Instale as dependências:**
```bash
pip install -r requirements.txt
```

> Se `pip` não funcionar, tente `pip3` ou `python -m pip install -r requirements.txt`

**3. Execute o programa:**
```bash
python config.py
```

> Se `python` não funcionar, tente `python3 config.py`

## Banco de dados

O banco PostgreSQL está hospedado no [Neon.tech](https://neon.tech) (nuvem). As credenciais já estão configuradas em `db.py` — não é necessário instalar ou configurar nenhum banco localmente. A tabela `apostas` é criada automaticamente na primeira execução.

## Exemplo de uso — Simulação de resultado

Se o total apostado for R$ 300,00 e a seleção campeã for **Brasil**, os vencedores que apostaram no Brasil dividem proporcionalmente todo o valor arrecadado. Quem apostou mais recebe uma fatia maior do prêmio.
