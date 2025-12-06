pessoas = {}
for i in range(1,4):
    nome = input("Nome: ")
    idade = int(input("idade: "))
    pessoas[nome] = idade
print(f"Dicionário completo: {pessoas}")