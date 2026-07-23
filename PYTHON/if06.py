# solicitar o valor da compra
valor = float(input("digite o valor da compra: "))

#Verifica se o valor da compra é maior ou igual a 100

if valor >= 100:
    #aplicar um desconto de 10%
    desconto = valor * 0.10
    # caucular o valor final
    valorFinal = valor - desconto
    print("Parabéns vc recebeu um desconto de 10% ")
    print("O valor final da sua compra ficou: ", valorFinal)
else:
    #caso não tenha desconto
    print("VC nao atingiu o valor nescessário para o desconto")
    print("valor final: " , valor)
    
    