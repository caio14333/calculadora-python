from operacoes import *
import emoji

def menu():
    print("\nCalculadora Python")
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

    if escolha not in ['1', '2', '3', '4']:
        print(emoji.emojize("Opção inválida, tente novamente.:sad_but_relieved_face: "))
        continue

    try:
        num1 = float(input("Digite o primeiro número: "))
        num2 = float(input("Digite o segundo número: "))
    except ValueError:
        print("Erro: Por favor, digite um número válido.")
        continue

    if escolha == '1':
        resultado = soma(num1, num2)
    elif escolha == '2':
        resultado = subtracao(num1, num2)
    elif escolha == '3':
        resultado = multiplicacao(num1, num2)
    elif escolha == '4':
        resultado = divisao(num1, num2)

    print(f"Resultado: {resultado}")

    continuar = input("Deseja realizar outra operação? (s/n): ").lower()
    if continuar != 's':
        print("Encerrando o programa. Até a próxima!")
        break
