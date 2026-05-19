velocidade = 62
local_carro = 100

RADAR_1 = 60
LOCAL_1 = 100
RADAR_RANGE = 1

if(velocidade > RADAR_1 and (LOCAL_1 -1 ) <= local_carro <= (LOCAL_1 + RADAR_RANGE)):
    print("Multa por excesso de velocidade")
else:    print("Velocidade dentro do permitido")