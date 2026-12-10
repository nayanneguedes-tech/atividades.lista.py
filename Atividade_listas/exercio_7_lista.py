dicionario_principal = {}
dicionario_backup = {}
contador = 1
while True:
    dado = input("digite um dado (enter para encerrar): ")
    if not dado:
        break
    chave = f"dado_{contador}"
    dicionario_principal[chave] = dado
    dicionario_backup[chave] = dado
    contador += 1

    if len(dicionario_principal) == 5:
        print("\ndados do dicionario principal:")
        for chave, valor in dicionario_principal.items():
            print(f"{chave}: {valor}")

        dicionario_principal.clear()
        