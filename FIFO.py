import random
import threading


def randomValues():
    return{
        "Quantum":random.randint(1, 10),
        "C":random.randint(1, 10),
        "t": random.randint(1, 10)
    }
def FIFO():
    taskNames = ["Init SYS", "Init Ouros IA", "Init Attack and Defender OUROIA","Booster"]
    task = {taskName:randomValues() for taskName in taskNames}
    
    return task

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