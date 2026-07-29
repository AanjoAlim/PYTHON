peso = float(input("Digite o seu peso atual."))
altura = float(input("Digite o sua altura atual."))

imc = peso/ (altura * altura)
if peso < 18.5:
    print("Peso baixo.")
    
elif peso < 25:
    print("Peso normal")  
      
elif peso < 30 :
    print("Sobre peso")    
    
else:
    print("Obesidade.")    