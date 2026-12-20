catalogo = [
    {"nome": "mouse", "preco": 50},
    {"nome": "teclado", "preco": 120},
    {"nome": "headset", "preco": 180},
]

def buscar_preco(lista, nome_procurado):
    for i in lista:
        if i["nome"].lower().strip() == nome_procurado.lower().strip():
            return i["preco"]
    return None

teste = buscar_preco(catalogo, 'TECLADO')
print(teste)