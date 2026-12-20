import os
import time
lista_de_compras = []

download = "/storage/emulated/0/Download"
while True:
    print("""        ---Opções---
 1- Adicionar itens a lista
 2- Ver itens da lista
 3- Remover itens da lista
 4- Encerrar programa
    """)
    escolha = input('O que voce deseja fazer?(1, 2, 3 ou 4)- ')
    if escolha == '1':
        while True:
            item = input('O que voce deseja adicionar?(digite "sair" para sair)- ').lower().strip()
            if item in lista_de_compras:
                print('O item ja esta na lista')
            elif item == '':
                print('Você não digitou nada')
            elif item == 'sair':
                print('Saindo...')
                time.sleep(1)
                break
            else:
                lista_de_compras.append(item)
                print(f'O item {item} foi adicionado!')
    elif escolha == '2':
        if not lista_de_compras:
            print('A lista esta vazia Ø')
        else:
            print('Sua lista:')
            for numero, item in enumerate(lista_de_compras, 1):
                numero = str(numero)
                print(numero + '°', item)
    elif escolha == '3':
        if not lista_de_compras:
            print('A lista esta vazia Ø')
        else:
            item_remover = input('O que voce deseja remover? (escreva o nome exato)- ')
            if not item_remover in lista_de_compras:
                print(f'O item {item_remover} nao esta na lista')
            else:
                lista_de_compras.remove(item_remover)
                print(f'O item {item_remover} foi removido!')
    elif escolha == '4':
        print('Encerrando...')
        time.sleep(1)
        break
    else:
        print('Opção invalida❌!')
        
#Fora do loop principal↑
#Entra em outro loop↓
while True:
    if len(lista_de_compras) >= 5:
        perguntar = input('Você deseja criar um arquivo.txt contendo os itens da lista?(S ou N)- ').lower().strip()
        if perguntar == 's':
            caminho_original = os.getcwd()
            os.chdir(download)
            if os.path.exists('compras.txt'):
                print('Um arquivo com mesmo nome foi encontra')
                pergunte = input('Deseja remover o arquivo e substituir por outro?(S ou N)-').lower().strip()
                if pergunte == 's':
                    os.remove('compras.txt')
                    print('Arquivo removido!')
                    time.sleep(1)
                elif pergunte == 'n':
                    print('Mantivemos o arquivo original')
                    break
                else:
                    print('Resposta invalida❌!')
            with open('compras.txt', 'a', encoding = 'utf-8') as arquivo:
                for numero, item in enumerate(lista_de_compras, 1):
                    numero = str(numero)
                    arquivo.write(f'{numero}°– {item}\n')
            os.chdir(caminho_original)
            print('O arquivo foi criado com sucesso na pasta download📄️!')
            break
        elif perguntar == 'n':
            print('Ok, até mais👋')
            time.sleep(1)
            break
        else:
            print('Resposta invalida❌!')
    elif len(lista_de_compras) < 5 and len(lista_de_compras) > 0:
        print('A sua lista terminou com menos de 5 itens')
        break
    else:
        print('Sua lista nao teve nenhum item Ø')
        break