#Fazendo uma lampada com o sensor de movimento e de luminosidade

luz = False
s_movimento = int(input("Sensor de movimento (1 - movimento, 0 - sem movimento): "))
s_luz = int(input("Sensor de luminosidade (1 - claro, 0 - escuro): "))

EM = s_movimento and s_luz == 1 # escuro e movimento

if EM == True:
    luz = not False
    print("Luz acesa")
else:
    EM = not EM
    print("Luz apagada")
    
