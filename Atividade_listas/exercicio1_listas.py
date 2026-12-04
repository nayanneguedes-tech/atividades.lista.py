numeros= []
for i in range(5):
  numero = int(input("Digite um número inteiro:"))
  numeros.append(numero)
pares= 0
impares= 0
for numero in numeros:
  if numero % 2 == 0:
    pares = pares + 1
  else:
    impares = impares + 1
print("quantidade de pares:",pares)
print("quantidade de impares:",impares)

