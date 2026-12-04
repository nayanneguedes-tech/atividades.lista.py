import random
compradores = []
while True:
    nome = input("Digite o nome do comprador (ou 'fim' para sortear): ")
    if nome.lower() == "fim":
        break
    compradores.append(nome)
if len(compradores) > 0:
    ganhador = random.choice(compradores)
    print(f"O ganhador da rifa é: {ganhador}")
else:
    print("Nenhuma rifa foi vendida")
