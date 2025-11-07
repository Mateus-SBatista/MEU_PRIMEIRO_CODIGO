# CRIANDO UM DICIONARIO COM GÍRIAS E SEUS SIGNIFICADOS
meme_dict = {
            "CRINGE": "Algo vergonhoso ou constrangedor",
            "STALKEAR": "Investigar a vida de alguém online",
            }
# CRIANDO UMA ENTRADA DE NOMES PARA RECONHECER O SEU SIGNIFICADO!
word = input("Digite uma palavra moderna que você não entende (escreva todo a palavra em letras maiúsculas): ")

if word in meme_dict.keys():
    # O que devemos fazer se a palavra for encontrada?
    print(meme_dict[word])
else:
    # O que devemos fazer se a palavra não for encontrada?
    print("Ainda não temos essa palavra... Mas estamos trabalhando nela!")
