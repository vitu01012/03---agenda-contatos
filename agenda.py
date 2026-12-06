# agenda de contatos
# guarda contatos (nome e telefone) com menu para adicionar, listar, buscar por nome, remover e sair
# cada contato é um dicionário, e a lista guarda vários, como no gerenciador de tarefas (outro projeto)

# Listas

listaContatos = [
    # aqui entra os dicionários com os contatos (indice do contato + nome + numero de telefone)
]

# Funções do programa

def separador(caractere="-", tamanho=50):
    print(caractere * tamanho)

def titulo(texto):
    separador()
    print(texto)
    separador()

def textoExiste(lista, texto, nomeNumero):
    for contato in lista:
        if contato[nomeNumero] == texto:
            return True
    return False

def listaVazia(lista):
    return len(lista) == 0

def avisoListaVazia():
    print("A lista de contatos está vazia por enquanto.")

def imprimirContatos(lista):
    for i in range(len(lista)):
        print(f"[{i+1}] - {lista[i]['nome']} - {lista[i]['numero']}")
    print()

def pedirInteiro(pergunta):
    while (True):
        try:
            numeroInt = int(input(pergunta))
            return numeroInt
        except ValueError:
            print('Erro, digite um número válido.')

def pedirIndice(pergunta, tamanho):
    while True:
        posicao = pedirInteiro(pergunta)
        posicao = posicao - 1
        if posicao < 0 or posicao >= tamanho:
            print("Erro, tente novamente.")
        else:
            return posicao

def adicionarContato(lista, nome, numero):
    lista.append({"nome": nome, "numero": numero})

def removerContato(lista, posicao):
    nomeContato = lista[posicao]["nome"]
    numeroContato = lista[posicao]["numero"]
    del lista[posicao]
    return nomeContato, numeroContato

# MENU (Selecionar a opção desejada)

separador()
titulo("AGENDA DE CONTATOS")

while (True):

    parar = False

    separador()
    print()
    print("(1) - Adicionar um contato novo.")
    print("(2) - Listar os contatos.")
    print("(3) - Buscar um contato por nome.")
    print("(4) - Remover um contato.")
    print("(5) - Sair do programa.")
    print()
    separador()
    print()
    respOpcaoMenu = pedirInteiro("Selecione o número da opção desejada: ")
    print()

    if respOpcaoMenu < 1 or respOpcaoMenu > 5:
        print("Erro, digite uma opção válida.")
        continue

# OPÇÃO 1 (Adicionar um contato digitado pelo usuário na lista)

    elif respOpcaoMenu == 1:
        print("Você escolheu a opção 1.")
        while (True):
            print()
            respAddNumero = pedirInteiro("Digite o número de telefone para ser adicionado (Ex: 11999990000): ")
            respAddNumero = str(respAddNumero)
            print()
            if len(respAddNumero) < 11 or len(respAddNumero) > 11:
                print("Esse não é um número de telefone válido. Por favor, tente novamente.")
                continue
            elif textoExiste(listaContatos, respAddNumero, "numero"):
                print("Já existe um contato com esse número de telefone. Por favor, tente novamente.")
                continue
            print(f"O número de telefone escolhido foi: {respAddNumero}.")
            print()
            while (True):
                print()
                respAddNome = input("Digite o nome do contato: ")
                print()
                if respAddNome == "0":
                    print("Voltando ao menu inicial...")
                    parar = True
                    break
                elif respAddNome.strip() == "" or respAddNome.strip() == " ":
                    print("Não é possível adicionar um contato sem nome. Por favor, tente novamente.")
                    continue
                elif textoExiste(listaContatos, respAddNome, "nome"):
                    print("Já existe um contato com esse nome. Por favor, tente novamente.")
                    continue
                else:
                    print(f"O nome do contato {respAddNumero} adicionado é: {respAddNome}.")
                    adicionarContato(listaContatos, respAddNome, respAddNumero)
                    parar = True
                    break
            if parar:
                break

# OPÇÃO 2 (Mostrar como está a lista de contatos)

    elif respOpcaoMenu == 2:
        print("Você escolheu a opção 2.")
        print()
        if listaVazia(listaContatos):
            avisoListaVazia()
        else:
            print("A lista de contatos está atualmente assim: ")
            print()
            imprimirContatos(listaContatos)

# OPÇÃO 4 (Excluir um contato)

    elif respOpcaoMenu == 4:
        print("Você escolheu a opção 4.")
        if listaVazia(listaContatos):
            avisoListaVazia()
        else:
            imprimirContatos(listaContatos)
            print()
            indiceContatoRemovida = pedirIndice("Qual contato você gostaria de remover? ", len(listaContatos))
            nomeContatoRemovido, numeroContatoRemovido = removerContato(listaContatos, indiceContatoRemovida)
            print()
            print(f"O contato {numeroContatoRemovido} chamado {nomeContatoRemovido} foi removido da lista!")

# OPÇÃO 5 (Encerrar o programa)

    else:
        print()
        print("Você selecionou a opção 5.")
        print("Saindo do programa...")
        print()
        exit()
