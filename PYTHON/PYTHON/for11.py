#caixa em um deposito
# um laço/lup/estrutura de repetiçao. que percorre as cixas de 1 até 10.

for  caixa in range(1,11):
    # verificar se é a ultima caixa
    if caixa == 10:
        print("A caixa " ,caixa," é ultima conferida")
      #outra maneira de concatenar
        print(f"caixa {caixa}: a ultima conferida")
        
    else:
        print("conferindo a caixa", caixa)
        
        