#  define um usuário e senha corretos

usuario_correto = "admin"
senha_correta   =  "1234"  #senhas são um String"

#solicitando os dados do usuário
usuario = input("Dijite o usuário")
senha   = input("Dijite a sua senha: ")

#verifica se o usuario e a senha estao corretos
if usuario == usuario_correto and senha == senha_correta:
    print("login realizado com sucesso!")
    
else:
    print("Usuároio ou senha incorretos.")
   