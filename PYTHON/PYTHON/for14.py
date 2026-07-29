#simulado de elevador
andarDestino = int(input("qual andar? "))
for andar in range(1, andarDestino + 1):
    #verificar se chegou no destino
    if andar == andarDestino:
        print(f"vc chegou ao andar {andar}")
    else:
        print(andar)    