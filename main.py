
contatos = []

def deletar_contato(index):
    if 0 <= index < len(contatos):
        contato = contatos[index]
        contatos.remove(contato)
        print(f"Contato {contato['nome']} deletado com sucesso!")
        return
    print("Contato não encontrado.")

def lista_favoritos():
    favoritos = [contato for contato in contatos if contato["favorito"] == "⭐"]
    if not favoritos:
        print("Nenhum contato favorito cadastrado.")
    else:
        for index, contato in enumerate(favoritos, start=1):
            print(f"[{index}] - Nome: {contato['nome']} - Telefone: {contato['telefone']} - Email: {contato['email']} - Favorito: {contato['favorito']}")

def favoritar_contato(index):
    while index < 0 or index >= len(contatos):
        print("Contato não encontrado.")
    contatos[index]["favorito"] = "⭐"
    print(f"Contato {contatos[index]['nome']} marcado como favorito!")
    return

def valida_telefone(telefone):
    while len(telefone) != 11 or not telefone.isdigit():
        print("Telefone inválido. Digite um telefone válido (11 dígitos).")
        telefone = input("Digite o telefone do contato: ")
    return telefone

def lista_contatos():
    if not contatos:
        print("Nenhum contato cadastrado.")
    else:
        for index, contato in enumerate(contatos, start=1):
            print(f"[{index}] - Nome: {contato['nome']} - Telefone: {contato['telefone']} - Email: {contato['email']} - Favorito: {contato['favorito']}")
            
    return

def editar_contato(index,nome, novo_telefone, novo_email, novo_favorito):
    while index < 0 or index >= len(contatos):
            print("Contato não encontrado.")
            index = int(input("Digite o codigo do contato que deseja editar: ")) - 1
    novo_telefone = valida_telefone(novo_telefone)   
    contatos[index]["telefone"] = novo_telefone
    contatos[index]["nome"] = nome
    contatos[index]["email"] = novo_email
    contatos[index]["favorito"] = "⭐" if novo_favorito == "s" else ""
    print(f"Contato {nome} editado com sucesso!")
    return

def inclui_contato(nome, telefone, email, marcar_favorito):
    telefone = valida_telefone(telefone)
    contatos.append({"nome": nome, "telefone": telefone, "email": email, "favorito": "⭐" if marcar_favorito == "s" else ""})
    print(f"Contato {nome} adicionado com sucesso!")    
    return

def chama_menu():
    try:
        opcao = 0
        while opcao != 7:
            print("Agenda de contatos")
            print("1 - Adicionar contato ✓")
            print("2 - Editar contato 📓")
            print("3 - Deletar contato ❌")
            print("4 - Marcar como favorito ★")
            print("5 - Listar contatos 📋")
            print("6 - Listar favoritos ⭐")
            print("7 - Sair 🚪")
        
            opcao = int(input("Escolha uma opção:"))

            if opcao == 1:
                nome = input("Digite o nome do contato ou 0 para voltar: ")
                if nome == "0":
                    continue
                telefone = input("Digite o telefone do contato: ")
                if telefone == "0":
                    continue
                email = input("Digite o email do contato ou 0 para voltar: ")
                if email == "0":
                    continue
                marcar_favorito = input("Deseja marcar este contato como favorito? (s/n): ")
                if marcar_favorito == "0":
                    continue
                inclui_contato(nome, telefone, email, marcar_favorito)

            elif opcao == 2:
                lista_contatos()
                indice = int(input("Digite o codigo do contato que deseja editar ou 0 para voltar: ")) - 1
                if indice == -1:
                    continue
                nome = input("Digite o novo nome do contato ou 0 para voltar: ")
                if nome == "0":
                    continue
                novo_telefone = input("Digite o novo telefone do contato ou 0 para voltar: ")
                if novo_telefone == "0":
                    continue
                novo_email = input("Digite o novo email do contato ou 0 para voltar: ")
                if novo_email == "0":   
                    continue
                novo_favorito = input("Deseja marcar este contato como favorito? (s/n): ")
                if novo_favorito == "0":
                    continue
                editar_contato(indice, nome, novo_telefone, novo_email, novo_favorito)

            elif opcao == 3:
                lista_contatos()
                index = int(input("Digite o codigo do contato que deseja deletar ou 0 para voltar: ")) - 1
                if index == -1:
                    continue
                deletar_contato(index)           

            elif opcao == 4:
                nome = input("Digite o nome do contato que deseja marcar como favorito: ")
                print(f"Contato {nome} marcado como favorito!")

            elif opcao == 5:
                lista_contatos()
                favoritar = input("Pressione o codigo do contato para tornar favorito ou 0 par voltar: ")
                if favoritar == "0":
                    continue
                favoritar_contato(int(favoritar) - 1)

            elif opcao == 6:
                lista_favoritos()
                novo_favorito = input("Pressione 0 para voltar ao menu principal: ")
                if novo_favorito == "0":
                    continue
    except ValueError:
        print("Opção inválida. Digite um número de 1 a 7.")
        chama_menu()

chama_menu()