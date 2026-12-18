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
        if limparTexto(contato[nomeNumero]) == limparTexto(texto):
            return True
    return False

def buscarContato(lista, nome):
    for contato in lista:
        if limparTexto(contato["nome"]) == limparTexto(nome):
            return contato["numero"]
    return None

def listaVazia(lista):
    return len(lista) == 0

def avisoListaVazia():
    print("A lista de contatos está vazia por enquanto.")

def imprimirContatos(lista):
    for i in range(len(lista)):
        print(f"[{i+1}] - {nomeBonito(lista[i]['nome'])} - {lista[i]['numero']}")
    print()

def nomeBonito(nome):
    conectivos = ('de', 'da', 'do', 'das', 'dos')
    nome = limparTexto(nome)
    listaPalavras = nome.split()
    for i in range(len(listaPalavras)):
        if listaPalavras[i] in conectivos:
            if i == 0:
                listaPalavras[i] = listaPalavras[i].title()
        else:
            listaPalavras[i] = listaPalavras[i].title()
    return " ".join(listaPalavras)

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

def mensagemVoltarMenu():
    print()
    print("Retornando ao menu...")
    print()

def limparTexto(texto):
    return texto.strip().lower()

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
            respAddNumero = input(str("Digite o número de telefone para ser adicionado, (Ex: 11999990000) ou digite '0' para voltar ao menu.: "))
            if respAddNumero == "0":
                mensagemVoltarMenu()
                break
            elif not respAddNumero.isdigit() or len(respAddNumero) != 11:
                print()
                print("Esse não é um número de telefone válido. Por favor, insira 11 dígitos numéricos no formato 11999990000.")
                continue
            elif textoExiste(listaContatos, respAddNumero, "numero"):
                print()
                print("Já existe um contato com esse número de telefone. Por favor, tente novamente.")
                continue
            else:
                print()
                print(f"O número de telefone escolhido foi: {respAddNumero}.")
                print()
                while (True):
                    print()
                    respAddNome = input("Digite o nome do contato, ou digite '0' para alterar o número de telefone: ")
                    print()
                    if respAddNome == "0":
                        print()
                        break
                    elif respAddNome.strip() == "" or respAddNome.strip() == " ":
                        print()
                        print("Não é possível adicionar um contato sem nome. Por favor, tente novamente.")
                        continue
                    elif textoExiste(listaContatos, respAddNome, "nome"):
                        print()
                        print("Já existe um contato com esse nome. Por favor, tente novamente.")
                        continue
                    else:
                        print()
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

# OPÇÃO 3 (Buscar um contato pelo nome)

    elif respOpcaoMenu == 3:
        print("Você escolheu a opção 3.")
        print()
        while (True):
            print()
            nomeBuscado = input("Digite o nome do contato que você gostaria de buscar (Ou digite 0 para voltar ao menu): ")
            if nomeBuscado == "0":
                print()
                print("Retornando ao menu...")
                print()
                break
            else:
                numeroEncontrado = buscarContato(listaContatos, nomeBuscado)
                if numeroEncontrado is not None:
                    print()
                    print(f"O contato buscado existe na lista e se chama '{nomeBuscado}', com o número de telefone {numeroEncontrado}.")
                    print()
                    break
                else:
                    while (True):
                        print()
                        respBuscarDnv = input("O contato buscado não foi encontrado na lista, gostaria de tentar buscar novamente? (S/N): ")
                        if respBuscarDnv == "N" or respBuscarDnv == "n":
                            parar = True
                            break
                        elif respBuscarDnv == "S" or respBuscarDnv == "s":
                            break
                        else:
                            print()
                            print("Digite uma resposta válida.")
            if parar:
                break

# OPÇÃO 4 (Excluir um contato)

    elif respOpcaoMenu == 4:
        if listaVazia(listaContatos):
            print()
            print()
            avisoListaVazia()
        else:
            print()
            print()
            imprimirContatos(listaContatos)
            print()
            indiceContatoRemovida = pedirIndice("Digite o número de identificação na lista do contato que você deseja remover:  ", len(listaContatos))
            while (True):
                print()
                confirmarDeletarCont = input(f"Tem certeza que você deseja deletar o contato {listaContatos[indiceContatoRemovida]['nome']} | {listaContatos[indiceContatoRemovida]['numero']}? (S/N): ")
                if confirmarDeletarCont == "N" or confirmarDeletarCont == "n":
                    print("O contato não foi deletado, retornando ao menu principal do programa...")
                    break
                elif confirmarDeletarCont == "S" or confirmarDeletarCont == "s":
                    nomeContatoRemovido, numeroContatoRemovido = removerContato(listaContatos, indiceContatoRemovida)
                    print()
                    print(f"O contato {numeroContatoRemovido} chamado {nomeContatoRemovido} foi removido da lista!")
                    break

# OPÇÃO 5 (Encerrar o programa)

    else:
        print()
        print("Você selecionou a opção 5.")
        print("Saindo do programa...")
        print()
        exit()
