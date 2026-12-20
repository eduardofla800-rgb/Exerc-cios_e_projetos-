produtos = [
    {"nome": "teclado", "preco": 120, "estoque": 4},
    {"nome": "mouse", "preco": 50, "estoque": 0},
    {"nome": "monitor", "preco": 750, "estoque": 2},
    {"nome": "webcam", "preco": 160, "estoque": 0},
]

def listar_disponiveis(lista, preco_maximo):
    resultado = []
    for i in lista:
        if i["estoque"] > 0 and i["preco"] <= preco_maximo:
            resultado.append(i["nome"])
    return resultado

teste = listar_disponiveis(produtos, 200)
print(teste)