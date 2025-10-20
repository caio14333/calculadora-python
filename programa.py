from operacoes import *
import emoji


def menu():
    print("1 - Soma")
    print("2 - Subtração")
    print("3 - Multiplicação")
    print("4 - Divisão")
    print("0 - Sair")

while True:
    menu()
    escolha = input(("Escolha uma opção:  "))

    if escolha == '0':
        print(emoji.emojize("Saindo do programa... Até logo!:thumbs_up:"))
        break
    elif escolha == "1":
        num1 = float(input("Digite o 1° número: "))
        num2 = float(input("Digite o 2° número: "))
        resultado = soma(num1, num2)
        print(emoji.emojize(f"O resultado do calculo é: {resultado}		:alien_monster:"))
        
    elif escolha == "2":
        num1 = float(input("Digite o 1° número: "))
        num2 = float(input("Digite o 2° número: "))
        resultado = subtracao(num1, num2)
        print(emoji.emojize(f"O resultado do calculo é: {resultado}		:alien_monster:"))
    elif escolha == "3":
        num1 = float(input("Digite o 1° número: "))
        num2 = float(input("Digite o 2° número: "))
        resultado = multiplicacao(num1, num2)
        print(emoji.emojize(f"O resultado do calculo é: {resultado}		:alien_monster:"))
    elif escolha == "4":
        num1 = float(input("Digite o 1° número: "))
        num2 = float(input("Digite o 2° número: "))
        resultado = divisao(num1, num2)
        print(f"O resultado do calculo é: {resultado}")