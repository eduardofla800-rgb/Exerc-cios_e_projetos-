#Criar uma classe jogador com toda criatividade
class Jogador:
    def __init__(self, nome, classe, arma):
        self.nome = nome
        self.classe = classe
        self.arma = arma
        self.vida = 100
        self.dano = 20
    def atacar(self):
        print(f'voce atacou, o inimigo recebeu {self.dano} de dano')
    def equipar_arma(self):
        self.dano += 15
    def mostrar_informacoes(self):
        print(f'nome: {c_j.nome}\nclasse: {c_j.classe}\narma: {c_j.arma}\n')
    
while True:
    perguntar_n = input('nome: ').lower().strip()
    print('''
*Mago
*Guerreiro
*Arqueiro\n''')
    perguntar_c = input('classe: ').lower().strip()
    print('''
*Cajado: mago
*Espada: guerreiro
*Arco: arqueiro\n''')
    perguntar_a = input('arma: ').lower().strip()
    if perguntar_a == '':
        perguntar_a = None
    
    if perguntar_n == '' or perguntar_c == '':
        print('o nome ou a classe estao vazios')
    
    else:
        break

c_j = Jogador(perguntar_n, perguntar_c, perguntar_a)
if c_j.arma != None:
    c_j.equipar_arma()
c_j.mostrar_informacoes()
c_j.atacar()