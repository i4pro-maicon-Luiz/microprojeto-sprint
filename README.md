# Lista de Tarefas (CLI)

Projeto simples de lista de tarefas em Python, com interface de linha de comando e persistência em arquivo JSON.

## Estrutura

- `main.py` — Interface principal do usuário (CLI)
- `tarefas.py` — Funções para manipulação das tarefas
- `arquivo_utils.py` — Funções auxiliares para leitura e escrita do arquivo JSON
- `test_lista.py` — Testes automatizados com pytest

## Requisitos

- Python 3.7+
- pytest (`pip install pytest` para rodar os testes)

---

Projeto modularizado para facilitar manutenção e testes.

## Como usar

1. Execute o programa: python main.py
2. Siga o menu para listar, adicionar ou remover tarefas.

## Testes

Execute os testes com: pytest test_lista.py