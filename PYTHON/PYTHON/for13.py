#calculo de juros simples
capital = float(input("informe o seu capital: "))
juros = 0.02
saldo = capital

#repete o cáuculo durante 12 meses
for mes in range(1,13):
    #somar os juros simples ao saldo
    saldo += capital * juros  # o += é uma forma reduzida de fazer o cauculo
    #verifica se é o ultimo mês
    if mes == 12:
        print(f"Mes {mes}: saldo final = R${saldo:.2f}")
        
    else:
        print(f"Mes {mes}: R$ {saldo:.2f}")   
         
    