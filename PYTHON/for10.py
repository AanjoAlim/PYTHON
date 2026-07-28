notas = [0, 5,6,7,10]
#percorrer cada nota
for nota in notas:
    #verificar se anota é maior ou igual a sete 7
    if  nota >= 7:
        print("aluno aprovado" , nota)
        
    else:    
        print("aluno reprovado", nota)