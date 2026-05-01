import random
import threading
import time
Fr= 0
Ew = 0
Pn = 0
Xx = 0
def randomValues():
    return{
        "Quantum":random.randint(0, 10),
        "C":random.randint(0, 10),
        "t": random.randint(0, 10)
    }
def FIFO():
    global Pn, Fr, Ew, Xx
    taskNames = ["Init SYS", "Init Ouros IA", "Init Attack and Defender OUROIA","Booster"]
    task = {taskName:randomValues() for taskName in taskNames}
    
    ordenadas = sorted(task.items(), key= lambda x: x[1]["C"])
 
    for name, valores in ordenadas:
        
        timer=valores["t"]
        c =valores["C"] + 1 if valores["C"] != 0 else valores["C"]
        Xx = c+timer

        
        
        print(f"Ejecutando{name} - C:{valores['C']} - Time:{timer}")
        print("X:",Xx)
        time.sleep(timer)
    
        
        #print(f"Tiempo de Respuesta: {Fr}")
        #print(f"Tiempo de Espera: {Fr}")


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