despesas = []
while True:
    try:
        descricao = input('Qual o item que voce vai adicionar?- ')
        valor = float(input('Qual o valor desse item?- '))
        categoria = input('Qual a categoria do item?- ')
        if valor <= 0:
            print('valor invalido')
        else:
            despesa = {"descricao": descricao, "valor": valor, "categoria": categoria}
            despesas.append(despesa)
        perguntar = input('deseja sair? (s ou n)- ').lower().strip()
        if perguntar == 's' or perguntar == 'sim':
            break
        else:
            pass
    except ValueError as erro:
        print(f'O valor nao pode ser uma letra.\nerro: {erro}')

total_pago = 0
maior_valor = []
alimentacao = 0
objeto = 0
higiene = 0
itens_desconhecidos = 0
for despesa in despesas:
    total_pago += despesa["valor"]
    maior_valor.append(despesa["valor"])
    if despesa["categoria"] == 'alimentacao':
        alimentacao += despesa["valor"]
    elif despesa["categoria"] == 'objeto':
        objeto += despesa["valor"]
    elif despesa["categoria"] == 'higiene':
        higiene += despesa["valor"]
    else:
        itens_desconhecidos += despesa["valor"]
        
print(f'total pago: {total_pago}\nmaior valor: {max(maior_valor)}\nalimentacao: {alimentacao}\nobjeto: {objeto}\nhigiene: {higiene}\nitens desconhecidos: {itens_desconhecidos}')