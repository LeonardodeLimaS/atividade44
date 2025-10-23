# Tabuada Automática
# Peça um número e exiba a tabuada de 1 a 10 usando for.

tabuada = int(input("Digite o número para a tabuada do 1 ao 10: "))

for n in range(1,11):
    tabuaada = tabuada * n
    print(f"{tabuada}* {n} = {tabuaada}")