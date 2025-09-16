from arquivo_utils import carregar_tarefas
from tarefas import listar, adicionar, remover

def main():
    tarefas = carregar_tarefas()
    while True:
        print("\n1. Listar tarefas\n2. Adicionar tarefa\n3. Remover tarefa\n4. Sair")
        op = input("Escolha: ").strip()
        if op == "1":
            listar(tarefas)
        elif op == "2":
            adicionar(tarefas)
        elif op == "3":
            remover(tarefas)
        elif op == "4":
            break
        else:
            print("Opção inválida.")

if __name__ == "__main__":
    main()