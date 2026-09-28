########### Variaveis ###########

tem_fusivel = False
painel_ligado = False
gaveta_vazia = False
tem_cartao = False
terminal_desbloqueado = False
mensagem_oculta_mostrada = False
todos_lidos = True

############## Listas ##########################

registros = [
    {
        "titulo": "Falha de energia",
        "conteudo": "O setor norte perdeu alimentação.",
        "lido": False
    },
    {
        "titulo" : "Acesso restrito ao setor médico",
        "conteudo" : "O acesso ao setor médico exige autorização de nível 3.",
        "lido": False
    },
    {
        "titulo" : "Transferência de pessoal autorizada",
        "conteudo" : "A transferência de dois funcionários para o setor sul foi aprovada.",
        "lido": False
    }
]


mapa = {
    "Sala": ["Corredor"],
    "Corredor": ["Sala", "Manutenção", "Laboratório"],
    "Manutenção": ["Corredor"],
    "Laboratório": ["Corredor"]
}


################### Funções ##########################

def mostrar_menu():
    print("-----------Menu-----------------")
    print("1 - Vasculhar gaveta. ")
    print("2 - Examinar painel. ")
    print("3 - Tentar abrir a porta")
    print("4 - Sair")

def mostrar_menu_corredor():
    print("1 - Tentar acessar o laboratório")
    print("2 - Entrar na sala de manutenção")
    print("3 - Voltar para a sala")
    print("4 - Sair")

def mostrar_menu_manutencao():
    print("1 - Examinar armário")
    print("2 - Examinar bancada")
    print("3 - Voltar ao corredor")
    print("4 - Sair")

def mostrar_menu_laboratorio():
    print("1 - Examinar terminal")
    print("2 - Examinar bancada")
    print("3 - Voltar ao corredor")
    print("4 - Sair")

def mostrar_menu_terminal():
    print("1 - Ler registros da base")
    print("2 - Consultar mapa da base")
    print("3 - Voltar ao laboratório")

def pedir_numero():
    while True:
        try:
            numero = int(input("Escolha uma opção: "))
            return numero
        except ValueError:
            print("Digite apenas números.")


####################### inicio ###########################

local_atual = "Sala"
menu = 0

# bloco principal - repete até apertar 4
while menu != 4:
    print("Local atual: ", local_atual)

    # bloco da sala
    if local_atual == "Sala":
        mostrar_menu()

        menu = pedir_numero()

        # bloco da gaveta
        if menu == 1:
            if gaveta_vazia == False:
                print("Você encontra um fusível")
                escolha = input("Você encontrou um fusível. Deseja pegar? (s/n): ").lower()

                while escolha != "s" and escolha != "n":
                    escolha = input("Opção inválida. Digite s ou n: ").lower()

                if escolha == "s":
                    tem_fusivel = True
                    gaveta_vazia = True
                    print("Você pegou o fusível")
                else:
                    pass
            else:
                print("Gaveta vazia.")

        # bloco do painel
        elif menu == 2:
            if painel_ligado == True:
                print("O painel ja esta ligado")
            else:
                if tem_fusivel == False:
                    print("Falta um fusível")
                else:
                    print("Você tem o fusível necessário")
                    print("Você coloca o fusível")
                    painel_ligado = True
                    tem_fusivel = False

        # bloco da porta
        elif menu == 3:
            if painel_ligado == False:
                print("A porta está travada. A fechadura está sem energia.")
            else:
                print("A porta se abre. Você vê um corredor iluminado.")
                local_atual = "Corredor"

        # bloco da saída da base
        elif menu == 4:
            print("Saindo da Base Aurora.")

        # opção inválida
        else:
            print("Opção inválida.")

    # bloco corredor
    elif local_atual == "Corredor":
        mostrar_menu_corredor()

        menu = pedir_numero()

        if menu == 1:
            if tem_cartao == False:
                print("Laboratório — acesso restrito.")
            else:
                print("O leitor reconheceu seu cartão.")
                local_atual = "Laboratório"

        elif menu == 2:
            local_atual = "Manutenção"

        elif menu == 3:
            local_atual = "Sala"

        elif menu == 4:
            print("Saindo da Base Aurora")

        else:
            print("Opção inválida")

    # bloco do laboratório
    elif local_atual == "Laboratório":
        mostrar_menu_laboratorio()
        menu = pedir_numero()

        if menu == 1:
            if terminal_desbloqueado:
                local_atual = "Terminal"
            else:
                senha = input("Digite a senha:")

                if senha == "731":
                    print("Acesso liberado.")
                    terminal_desbloqueado = True
                else:
                    print("Senha inválida.")

        elif menu == 2:
            print("Há equipamentos e anotações espalhados pela bancada.")

        elif menu == 3:
            local_atual = "Corredor"

        elif menu == 4:
            print("Saindo da Base Aurora")

        else:
            print("Opção inválida")

    # bloco da manutenção
    elif local_atual == "Manutenção":
        mostrar_menu_manutencao()
        menu = pedir_numero()

        if menu == 1:
            if tem_cartao == False:
                print("Você encontra um cartão")
                tem_cartao = True
            else:
                print("O armário esta vazio.")

        elif menu == 2:
            print("Você encontra uma anotação com o código 731.")

        elif menu == 3:
            local_atual = "Corredor"

        elif menu == 4:
            print("Saindo da Base Aurora")

        else:
            print("Opção inválida")

    # bloco do terminal
    elif local_atual == "Terminal":
        mostrar_menu_terminal()
        menu = pedir_numero()
        
            

        if menu == 1:
            for i in range(len(registros)):
                if registros[i]["lido"] == False:
                    print(i + 1, "-", registros[i]["titulo"])
                else:
                    print(i + 1, "-", registros[i]["titulo"], "[LIDO]")

            escolha = pedir_numero()

            if 1 <= escolha <= len(registros):
                print(registros[escolha - 1]["conteudo"])
                registros[escolha - 1]["lido"] = True

                if mensagem_oculta_mostrada == False:
                    todos_lidos = True

                    for registro in registros:
                        if registro["lido"] == False:
                            todos_lidos = False

                    if todos_lidos == True:
                        print("Uma mensagem oculta aparece no terminal.")
                        mensagem_oculta_mostrada = True
                    

            else:
                print("Registro inválido.")

        elif menu == 2:
            
            for local in mapa:
                print(local, "->", mapa[local])
                              

        elif menu == 3:
            local_atual = "Laboratório"

        else:
            print("Opção inválida")