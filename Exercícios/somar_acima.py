itens = [
    {"nome": "caderno", "preco": 25},
    {"nome": "mochila", "preco": 120},
    {"nome": "estojo", "preco": 35},
    {"nome": "fone", "preco": 90},
]

def somar_acima(lista, minimo):
    total = 0
    for i in lista:
        if i["preco"] > minimo:
            total += i["preco"]
    return total

teste = somar_acima(itens, 50)
print(teste)