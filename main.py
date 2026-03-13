import os

# Nome do arquivo onde as tarefas serão salvas
ARQUIVO_TAREFAS = 'tarefas.txt'

def carregar_tarefas():
    """Carrega as tarefas de um arquivo de texto."""
    tarefas = []
    if os.path.exists(ARQUIVO_TAREFAS):
        with open(ARQUIVO_TAREFAS, 'r') as arquivo:
            for linha in arquivo:
                tarefas.append(linha.strip())
    return tarefas

def salvar_tarefas(tarefas):
    """Salva as tarefas em um arquivo de texto."""
    with open(ARQUIVO_TAREFAS, 'w') as arquivo:
        for tarefa in tarefas:
            arquivo.write(tarefa + '\n')

def mostrar_menu():
    """Exibe o menu principal."""
    print("\n--- LISTA DE TAREFAS ---")
    print("1. Adicionar Tarefa")
    print("2. Ver Tarefas")
    print("3. Remover Tarefa")
    print("4. Sair")
    print("------------------------")

def adicionar_tarefa(tarefas):
    """Adiciona uma nova tarefa à lista."""
    tarefa = input("Digite a nova tarefa: ")
    if tarefa:
        tarefas.append(tarefa)
        print(f"✅ Tarefa '{tarefa}' adicionada!")
    else:
        print("❌ Tarefa vazia!")

def ver_tarefas(tarefas):
    """Exibe todas as tarefas na tela."""
    if not tarefas:
        print("📭 Sua lista está vazia.")
    else:
        print("\nSuas Tarefas:")
        for i, tarefa in enumerate(tarefas, 1):
            print(f"{i}. {tarefa}")
        print()

def remover_tarefa(tarefas):
    """Remove uma tarefa da lista pelo número."""
    if not tarefas:
        print("📭 Nada para remover.")
        return

    ver_tarefas(tarefas)
    try:
        numero = int(input("Digite o número da tarefa para remover: "))
        if 1 <= numero <= len(tarefas):
            removido = tarefas.pop(numero - 1)
            print(f"✅ Tarefa '{removido}' removida!")
        else:
            print("❌ Número inválido.")
    except ValueError:
        print("❌ Por favor, digite um número.")

def limpar_tela():
    """Limpa o terminal para melhor visualização."""
    os.system('cls' if os.name == 'nt' else 'clear')

def main():
    tarefas = carregar_tarefas()
    
    while True:
        limpar_tela()
        mostrar_menu()
        opcao = input("Escolha uma opção (1-4): ")

        if opcao == '1':
            adicionar_tarefa(tarefas)
        elif opcao == '2':
            ver_tarefas(tarefas)
        elif opcao == '3':
            remover_tarefa(tarefas)
        elif opcao == '4':
            print("Saindo... Até mais!")
            salvar_tarefas(tarefas)
            break
        else:
            print("❌ Opção inválida!")
        
        input("\nPressione Enter para continuar...")

if __name__ == "__main__":
    main()