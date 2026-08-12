uni1 = float(input("Digite a nota da 1 unidade: "))

if uni1 >= 5.0:
    print("Aprovado")
else:
    print("Reprovado")
uni2 = float(input("Digite a nota da 2 unidade: "))
if uni2 >= 5.0: 
   print("Aprovado")
else: 
    print("Reprovado")
uni3 = float(input("Digite a nota da 3 unidade: "))
if uni3 >= 5.0:
    print("Aprovado")
else:
    print("Reprovado")
    
Media = (uni1+uni2+uni3)/3

if(Media>=5):
    print(F"A sua media é {Media:.1f} - você foi aprovado")
else: 
    print(f"A sua media é {Media:.1f} - Você foi reprovado")