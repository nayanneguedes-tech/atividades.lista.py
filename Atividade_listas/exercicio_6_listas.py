agenda = {}

while True:
    cpf = input("CPF (aperte enter para encerrar): ").strip()
    if not cpf:
        break
    nome = input("Nome: ")
    idade = int(input("Idade: "))
    telefone = input("Telefone: ")

    agenda[cpf] = {
        "nome": nome,
        "idade": idade,
        "telefone": telefone
    }
for cpf, pessoa in agenda.items():
    print(f"{cpf}: {pessoa['nome']}-{pessoa['idade']}-{pessoa['telefone']}")