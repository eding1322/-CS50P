name = input("Qual seu nome? ").strip()
print("Olá", name)

print("Vamos calcular a sua nota?")
notas = int(input("quantas notas são? "))

if notas < 3:
    n01 = float(input("Qual o peso da primeria nota? "))
    n02 = float(input("Qual o peso da segunda nota? "))
    n1 = float(input("Qaunto foi sua primeira nota? "))
    n2 = float(input("Qaunto foi sua segunda nota? "))

    resultado = ((n01 * n1) + (n02 * n2)/2)
    print("Sua média é", resultado)




elif notas < 4:
    no1 = float(input("Qual o peso da primeria nota? "))
    n02 = float(input("Qual o peso da segunda nota? ")) 
    n03 = float(input("Qual o peso da terceira nota nota? "))
    n1 = float(input("Qaunto foi sua primeira nota? "))
    n2 = float(input("Qaunto foi sua segunda nota? "))
    n3 = float(input("Qaunto foi sua terceira nota? "))

    resultado = ((n01 * n1) + (n02 * n2) + (n03 * n3)/3)
    print("Sua média é", resultado)

else:
    n01 = float(input("Qual o peso da segunda nota? "))
    n02 = float(input("Qual o peso da segunda nota? "))
    n03 = float(input("Qual o peso da tercera nota? "))
    n04 = float(input("Qual o peso da quarta nota? "))
    n1 = float(input("Qaunto foi sua primeira nota? "))
    n2 = float(input("Qaunto foi sua segunda nota? "))
    n3 = float(input("Qaunto foi sua segunda nota? "))
    n4 = float(input("Qaunto foi sua quarta nota? "))

    resultado = ((n01 * n1) + (n02 * n2) + (n03 * n3) + (n04 * n4)/4)
    print("Sua média é", resultado)



