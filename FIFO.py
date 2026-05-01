import random
import threading

randomVAR = random.randint(1, 10)

def FIFO():
    task={
        "Init sys":{
            "Quantum":randomVAR,
            "C":randomVAR,
            "t":randomVAR
        },
        "Init Ouros IA":{
            "Quantum":randomVAR,
            "C":randomVAR,
            "t":randomVAR
        },
        "Init Attack and Defender OUROIA":{
            "Quantum":randomVAR,
            "C":randomVAR,
            "t":randomVAR
        },
        "Init Booster":{
            "Quantum":randomVAR,
            "C":randomVAR,
            "t":randomVAR
        }
    
    }
    
    print(task.items())


while True:
    try:
        print("1- Iniciar tareas")
        print("0- Salir")
        op = int(input("Enter op: "))
        match op:
            case 1:
                FIFO()
                break
            case 0:
                exit()
    except ValueError:
        print("Ingresar valor valido")