titulos = ["O Universo da Programacao", "O Programador Apaixonado", "O Guia do Mestre Programador", "O Codificador Limpo", "O programdor pragmático", "Lógica de Programção com JavaScript", "Introdução à Programção com Python", "Algoritmos e Estrutra de dados", "Algoritmos: Lógica Para Desenvolvimento de Programação de Computadores", "Desmistificando Algoritmos"]
estado = [True, True, True, True, True, True, True, True, True, True]

def pausar():
    return input("\nPressione Enter para voltar ao menu principal...")

def mostrar_livro(i):
    if estado[i]:
        print(f"{i + 1}. {titulos[i]} - Disponível")
    else:
        print(f"{i + 1}. {titulos[i]} - Emprestado")

def listar_livros():
    print("Catálogo:")
    for i in range(len(titulos)):
        mostrar_livro(i)

def ler_numero_livro(mensagem):
    entrada = input(mensagem)
    if entrada == "0":
        return None
    for i in range (len(titulos)):
        if entrada == str(i + 1):
            return i
    print("Número inválido. Digite um número da lista.")
    pausar()
    return None

def pesquisar_livro(termo):
    print("Resultados da pesquisa:")
    encontrou = False
    for i in range(len(titulos)):
        if termo.lower() in titulos[i].lower():
            mostrar_livro(i)
            encontrou = True
    if not encontrou:
        print("Nenhum livro encontrado.")

while True:
    print("Bem-vindo à Biblioteca!")
    print("1. Listar livros")
    print("2. Pegar livro emprestado")
    print("3. Devolver livro")
    print("4. Pesquisar livro")
    print("5. Sair")

    escolha = input("Escolha uma opção: ")

    if escolha == "1":
        listar_livros()
        pausar()

    elif escolha == "2":
        print("Livros disponíveis para empréstimo:")
        tem_disponivel = False
        for i in range(len(titulos)):
            if estado[i]:
                print(f"{i + 1}. {titulos[i]}")
                tem_disponivel = True
        if not tem_disponivel:
            print("Nenhum livro disponível no momento.")
            pausar()
            continue
        livro_id = ler_numero_livro("Digite o número do livro que deseja emprestar (ou 0 para voltar ao menu principal): ")
        if livro_id is None:
            continue
        if estado[livro_id]:
            estado[livro_id] = False
            print(f"Você emprestou '{titulos[livro_id]}'.")
        else:
            print("Esse livro já está emprestado.")
        pausar()

    elif escolha == "3":
        print("Livros emprestados:")
        tem_disponivel = False
        for i in range(len(titulos)):
            if not estado[i]:
                print(f"{i + 1}. {titulos[i]}")
                tem_disponivel = True
        if not tem_disponivel:
            print("Nenhum livro emprestado.")
            pausar()
            continue
        livro_id = ler_numero_livro("Digite o número do livro que deseja devolver (ou 0 para voltar ao menu principal): ")
        if livro_id is None:
            continue
        if not estado[livro_id]:
            estado[livro_id] = True
            print(f"Você devolveu '{titulos[livro_id]}'.")
        else:
            print("Esse livro não está emprestado.")
        pausar()

    elif escolha == "4":
        termo = input("Digite o termo de pesquisa (ou 0 para voltar ao menu principal): ")
        if termo == "0":
            continue
        pesquisar_livro(termo)
        pausar()

    elif escolha == "5":
        confirmacao = input("Deseja realmente sair? (s para sair / qualquer outra tecla para voltar ao menu principal): ")
        if confirmacao.lower() != "s":
            continue
        print("Saindo da biblioteca. Até logo!")
        break

    else:
        print("Opção inválida. Tente novamente.")
        pausar()