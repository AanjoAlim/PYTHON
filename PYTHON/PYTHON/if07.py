# solicitar a nota do aluno
nota = float(input("Digite a nota do aluno: "))
#verica em qual faixa a nota se enconta. 
# se a nota for maior ou igual a 9 -> A
# se a nota for maior ou igual a 7 -> AP
# se a nota for maior ou igual a 5 -> AM
# se a nota for menor que 5 -> NA

if nota >= 9:
    print("Conseito A")
    
elif nota >= 7:
    print("Conseito AP")
    
elif nota >= 5:
    print("Conseito AM")
    
else:
    print("Conseito NA")
    
print("Execultou depois da estrutura")
print("Contunua execultando")