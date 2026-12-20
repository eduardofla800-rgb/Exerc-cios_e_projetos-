#Calcular a media anual e verificar se passou de ano, ficou em recuperacao ou reprovou.
def calcular_media(n1, n2, n3, n4):
    notas = [n1, n2, n3, n4]
    media = (sum(notas)) / len(notas)
    
    if media >= 6:
        return f"aprovado! media: {media}"
    elif media < 6 and media > 3:
        return f"recuperaçao! media: {media}"
    else:
        return f"reprovado! media: {media}"

while True:
    try:
        
        sair = input('voce deseja sair? digite sair ou n- ').lower()
        if sair == 'sair':
            print('Ate Mais')
            break
        
        n1 = float(input('primeira nota: '))
        n2 = float(input('segunda nota: '))
        n3 = float(input('terceira nota: '))
        n4 = float(input('quarta nota: '))
        
        resposta = calcular_media(n1, n2, n3, n4)
        
        print(resposta)
    
    except ValueError as erro:
        print(f'coloque apenas numeros. erro: {erro}')