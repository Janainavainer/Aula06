print("Teste seu salário\n")
for i in ranger(1,4):
    print(f"----Funcionário {i}----")
    nome = input("nome: ")
    salario + float (input("salario: "))
    if salario > 3000:
        desconto = salario * 0.11
    else:
        desconto = salario * 0.09        
    salarioFinal = salario - desconto
    print("\n--Resultado--\n")
    print(f"Nome: {nome}")
    print(f"salário: {salario:.2f}")
    print(f"desconto: {desconto:.2f}")
    print(f"final: {salarioFinal:.2f}")