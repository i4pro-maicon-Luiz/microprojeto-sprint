from arquivo_utils import carregar_tarefas, salvar_tarefas

def listar(tarefas):
    if not tarefas:
        print("Nenhuma tarefa cadastrada.")
    for i, t in enumerate(tarefas, 1):
        print(f"{i}. {t}")

def adicionar(tarefas):
    tarefa = input("Digite a nova tarefa: ").strip()
    if tarefa:
        tarefas.append(tarefa)
        salvar_tarefas(tarefas)
        print("Tarefa adicionada!")

def remover(tarefas):
    listar(tarefas)
    try:
        idx = int(input("Número da tarefa para remover: "))
        if 1 <= idx <= len(tarefas):
            removida = tarefas.pop(idx-1)
            salvar_tarefas(tarefas)
            print(f"Tarefa '{removida}' removida!")
        else:
            print("Número inválido.")
    except ValueError:
        print("Entrada inválida.")