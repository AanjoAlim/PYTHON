#solicita um numero inteiro

numero = int(input("digite um numero inteiro: "))
# o numerador % retorna o resto da divisao, se o resto por 2 for igual a (Zero) significa que o numro é par. 

# if = se for algo # sinal de resto é (%)  # == sinal de igual
if numero % 2 == 0:
    print("O numero ", numero, "é par")
    
else:
    print("O numero ", numero, "é impar")
    
    # (numero) isso é uma variavel