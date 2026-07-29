# parcelas de um financiamento

valorTotal = 120694  #variável com o valor 
parcelas = 12 #variável com o total de percelas pré-definidas

# caucula o velor de cada parcela
valorParcela = valorTotal / parcelas

#percorrer todas as parcelas
for i in range(1, parcelas + 1): # pode se usar a varival com o valor de acordo com cada um.
    #verificar se o usuário chegou na ultima parcela
    if i == parcelas:
        print(f"parcela:  {i} ultima parcela - R$ {valorParcela:.2f}")
        
    else:
        print(f"parcelas de: {i}  -> R$   {valorParcela:.2f}")   # se as parcelas derem um numero quebrado vc colocar no print(f"texto {vriável} texto a ultima vatiável que comporta o valor final das percelas vai conter os dois pontos, ponto final e o total de casas decimais vai haver nas ppercelas com o numeros quebrados.{variével(:.2)})  
    
    

