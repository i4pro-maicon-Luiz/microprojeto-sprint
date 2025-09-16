# main.py
# Criar uma lista de tarefas a serem feitas (CLI) salva em JSON

import json
import os

ARQUIVO = "tarefas.json"

def carregar_tarefas():
    if os.path.exists(ARQUIVO):
        with open(ARQUIVO, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def salvar_tarefas(tarefas):
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(tarefas, f, ensure_ascii=False, indent=2)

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
    main()    # lista.py
    # Criar uma lista de tarefas a serem feitas (CLI) salva em JSON
    
    import json
    import os
    
    ARQUIVO = "tarefas.json"
    
    def carregar_tarefas():
        if os.path.exists(ARQUIVO):
            with open(ARQUIVO, "r", encoding="utf-8") as f:
                return json.load(f)
        return []
    
    def salvar_tarefas(tarefas):
        with open(ARQUIVO, "w", encoding="utf-8") as f:
            json.dump(tarefas, f, ensure_ascii=False, indent=2)
    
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
        main()        # main.py
        # Criar uma lista de tarefas a serem feitas (CLI) salva em JSON, com saída colorida e envio de tarefas por e-mail (SendGrid)
        
        import json
        import os
        import requests
        
        ARQUIVO = "tarefas.json"
        SENDGRID_API_KEY = "SUA_CHAVE_SENDGRID"  # Substitua pela sua chave real
        SENDGRID_FROM = "seu@email.com"
        SENDGRID_TO = "destino@email.com"
        
        def colorido(texto, cor):
            cores = {
                "vermelho": "\033[91m",
                "verde": "\033[92m",
                "amarelo": "\033[93m",
                "azul": "\033[94m",
                "cinza": "\033[90m",
                "reset": "\033[0m"
            }
            return f"{cores.get(cor, '')}{texto}{cores['reset']}"
        
        def carregar_tarefas():
            if os.path.exists(ARQUIVO):
                with open(ARQUIVO, "r", encoding="utf-8") as f:
                    return json.load(f)
            return []
        
        def salvar_tarefas(tarefas):
            with open(ARQUIVO, "w", encoding="utf-8") as f:
                json.dump(tarefas, f, ensure_ascii=False, indent=2)
        
        def listar(tarefas):
            if not tarefas:
                print(colorido("Nenhuma tarefa cadastrada.", "amarelo"))
            for i, t in enumerate(tarefas, 1):
                print(colorido(f"{i}. {t}", "azul"))
        
        def adicionar(tarefas):
            tarefa = input("Digite a nova tarefa: ").strip()
            if tarefa:
                tarefas.append(tarefa)
                salvar_tarefas(tarefas)
                print(colorido("Tarefa adicionada!", "verde"))
        
        def remover(tarefas):
            listar(tarefas)
            try:
                idx = int(input("Número da tarefa para remover: "))
                if 1 <= idx <= len(tarefas):
                    removida = tarefas.pop(idx-1)
                    salvar_tarefas(tarefas)
                    print(colorido(f"Tarefa '{removida}' removida!", "vermelho"))
                else:
                    print(colorido("Número inválido.", "vermelho"))
            except ValueError:
                print(colorido("Entrada inválida.", "vermelho"))
        
        def enviar_email(tarefas):
            if not SENDGRID_API_KEY or SENDGRID_FROM == "seu@email.com":
                print(colorido("Configure sua chave e e-mails do SendGrid no código.", "vermelho"))
                return
            if not tarefas:
                print(colorido("Nenhuma tarefa para enviar.", "amarelo"))
                return
            conteudo = "\n".join(f"{i+1}. {t}" for i, t in enumerate(tarefas))
            data = {
                "personalizations": [{"to": [{"email": SENDGRID_TO}]}],
                "from": {"email": SENDGRID_FROM},
                "subject": "Lista de Tarefas",
                "content": [{"type": "text/plain", "value": conteudo}]
            }
            resp = requests.post(
                "https://api.sendgrid.com/v3/mail/send",
                headers={"Authorization": f"Bearer {SENDGRID_API_KEY}", "Content-Type": "application/json"},
                json=data
            )
            if resp.status_code == 202:
                print(colorido("E-mail enviado com sucesso!", "verde"))
            else:
                print(colorido(f"Falha ao enviar e-mail: {resp.text}", "vermelho"))
        
        def main():
            tarefas = carregar_tarefas()
            while True:
                print(colorido("\n1. Listar tarefas\n2. Adicionar tarefa\n3. Remover tarefa\n4. Enviar por e-mail\n5. Sair", "cinza"))
                op = input("Escolha: ").strip()
                if op == "1":
                    listar(tarefas)
                elif op == "2":
                    adicionar(tarefas)
                elif op == "3":
                    remover(tarefas)
                elif op == "4":
                    enviar_email(tarefas)
                elif op == "5":
                    break
                else:
                    print(colorido("Opção inválida.", "vermelho"))
        
        if __name__ == "__main__":
            main()