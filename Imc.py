peso = float(input("Digite seu peso em kg: "))
altura = float(input("Digite sua altura em metros: "))

imc = peso / (altura**2)

print("Seu imc é: ", imc)

if (imc<18.5):
    print("Abaixo do peso")
elif (imc>=18.5 and imc< 25):
    print("Normal")
elif (imc>=25 and imc <30):
    print("Sobrepeso")
elif (imc>=30 and imc<35):
    print("Obesidade grau 1")
else:
    print("Obesidade severa")