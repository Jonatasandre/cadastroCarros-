# main.py

from models.carro import Carro

def menu():
    print("\n=== SISTEMA DE CADASTRO DE CARROS ===")
    print("1 - Cadastrar carro")
    print("2 - Listar carros")
    print("0 - Sair")
    return input("Escolha uma opção: ")

while True:
    opcao = menu()

    if opcao == "1":
        print("\n--- CADASTRAR CARRO ---")
        print("1 - Fiat")
        print("2 - Chevrolet")
        print("3 - Volkswagen")
        marca = input("\nEscolha a marca:")
        if opcao == "1":
            marca = "Fiat"
        elif opcao == "2":
            marca = "Chevrolet"
        elif opcao == "3":
            marca = "Volkswagen"
        if marca == "Fiat":
            print("1 - Uno")
            print("2 - Argo")
            print("3 - Mobi")
            modelo = input("\nEscolha o modelo: ")
        elif marca == "Chevrolet":
            print("1 - Onix")
            print("2 - Cruze")
            print("3 - Tracker")
            modelo = input("\nEscolha o modelo: ")
        elif marca == "Volkswagen":
            print("1 - Polo")
            print("2 - Virtus")
            print("3 - Gol")
            modelo = input("\nEscolha o modelo: ")
        
        
        ano = input("Ano: ")
        while not ano.isdigit():
            print("Ano inválido! Digite apenas números.")
            ano = input("Ano: ")





        carro = Carro(marca, modelo, ano)
        carro.salvar_carro()

        print("Carro salvo com sucesso!")

    elif opcao == "2":
        print("\n--- LISTA DE CARROS ---")

        lista = Carro("", "", "").carregar_todos()

        if not lista:
            print("Nenhum carro cadastrado ainda.")
        else:
            for c in lista:
                print(f"{c['marca']} - {c['modelo']} - {c['ano']}")

    elif opcao == "0":
        print("Saindo...")
        break

    else:
        print("Opção inválida!")

