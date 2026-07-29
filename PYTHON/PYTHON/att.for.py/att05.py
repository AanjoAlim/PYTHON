#certo = int(input("some o seu numero impar"))
soma = 0
for i in range(100,301):
  if i  % 2 != 0:
    soma = soma + i 
    print( " o resultado dos numeros impares é: ", soma)
    