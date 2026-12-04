palavras = 0
maior_palavra = []
for i in range (3):
    palavra = input("digite uma palavra:")
    palavras.append(palavra)
maior_palavra = palavra
for palavra in palavras:
    if len(palavra) > len(maior_palavra):
        maior_palavra = palavra 
print("palavras digitadas:",palavras)
print("a maior palavra é :",maior_palavra)
print("quantidade de letras:",len(maior_palavra))
