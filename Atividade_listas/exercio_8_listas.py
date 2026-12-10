pessoas = {}
menores_de_idade = {}
quantidade = int(input("quantas pessoas deseja cadastrar? "))
for i in range(quantidade):
    print(f"\nCadastro da pessoa {i + 1}")
    nome = input("nome: ")
    idade = int(input("Idade: "))
    cpf = input("CPF: ")

    pessoas[cpf] = {
        "nome": nome,
        "idade": idade,
        "cpf": cpf
    }
for cpf, dados in list(pessoas.items()):
    if dados["idade"] < 18:
        menores_de_idade[cpf] = pessoas.pop(cpf)

print("\nPessoas com 18 anos ou mais:")
print(pessoas)

print("\nPessoas menores de 18 anos:")
print(menores_de_idade)