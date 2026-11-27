# Calculadora 

while True:

    r = float(input("digite aqui o primeiro numero:"))
    t = float(input("digite o segundo numero:"))
    operação = input("digite a operação:")

    if operação == "+":
        print (f"a resposta é: {r + t}")

    elif operação == "-":
        print(f"a resposta é: {r - t}")

    elif operação == "*":
        print(f"a resposta é: {r * t}")

    elif operação == "/":
        print(f"a resposta é: {r / t}")

    else:
        break


