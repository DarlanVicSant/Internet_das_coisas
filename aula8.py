
num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))


operacao = input("Digite a operação (+, -, *, / ou adição, subtração, multiplicação, divisão): ").strip().lower()

if operacao in ["+", "adição", "adicao"]:
    resultado = num1 + num2
    print(f"Resultado: {num1} + {num2} = {resultado}")

elif operacao in ["-", "subtração", "subtracao"]:
    resultado = num1 - num2
    print(f"Resultado: {num1} - {num2} = {resultado}")

elif operacao in ["*", "multiplicação", "multiplicacao"]:
    resultado = num1 * num2
    print(f"Resultado: {num1} * {num2} = {resultado}")

elif operacao in ["/", "divisão", "divisao"]:
    if num2 != 0:
        resultado = num1 / num2
        print(f"Resultado: {num1} / {num2} = {resultado}")
    else:
        print("Erro: Não é possível dividir por zero!")

else:
    print("Operação inválida. Tente novamente.")

