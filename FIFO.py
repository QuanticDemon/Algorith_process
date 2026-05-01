import random
import time
Fr= 0
Ew = 0
Pn = 0
Xx = 0
def randomValues():
    return{
        "Quantum":random.randint(0, 5),
        "C":random.randint(0, 5),
        "t": random.randint(1, 5)
    }
def FIFO():
    global Pn, Fr, Ew, Xx
    
    taskNames = ["Init SYS", "Init Ouros IA", "Init Attack and Defender OUROIA","Booster"]
    task = {taskName: randomValues() for taskName in taskNames}
    
    ordenadas = sorted(task.items(), key=lambda x: x[1]["C"])
    
    Xx_anterior = 0 
    
    for name, valores in ordenadas:
        c = valores["C"]
        t = valores["t"]
        
       
        Xx = max(c, Xx_anterior) + t
        
        print(f"Ejecutando {name}... C={c} t={t}")
        
        timer = t
        while timer > 0:
            print(f"{name} → restante: {timer}")
            time.sleep(1)
            timer -= 1
        
        print(f"Se ha ejecutado {name}")
        print("x =", Xx)
        
        Xx_anterior = Xx  # 🔥 actualizar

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