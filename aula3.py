idade = float(input("Digite a sua idade: "))
if idade <= 0.0:
    print("idade invalida: ")
if idade <= 12.0:
    print("Você é criança: ")
if idade <= 17.0:
    print("Você é adolescente")
if idade <= 59.0:
    print("Você é adulto")
if idade >= 60.0:
    print("Você é idoso")