import pytest
import os
from arquivo_utils import salvar_tarefas
from tarefas import adicionar, remover

ARQUIVO = "tarefas.json"

def setup_function():
    if os.path.exists(ARQUIVO):
        os.remove(ARQUIVO)

def teardown_function():
    if os.path.exists(ARQUIVO):
        os.remove(ARQUIVO)

def test_adicionar_tarefa_vazia(monkeypatch):
    tarefas = []
    monkeypatch.setattr('builtins.input', lambda _: "   ")
    adicionar(tarefas)
    assert tarefas == []

def test_remover_tarefa_lista_vazia(monkeypatch, capsys):
    tarefas = []
    monkeypatch.setattr('builtins.input', lambda _: "1")
    remover(tarefas)
    captured = capsys.readouterr()
    assert "Nenhuma tarefa cadastrada." in captured.out

def test_adicionar_tarefa_muito_longa(monkeypatch):
    tarefas = []
    tarefa_longa = "x" * 10000
    monkeypatch.setattr('builtins.input', lambda _: tarefa_longa)
    adicionar(tarefas)
    assert tarefas == [tarefa_longa]