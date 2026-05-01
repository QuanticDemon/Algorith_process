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
    task = {taskName:randomValues() for taskName in taskNames}
    
    ordenadas = sorted(task.items(), key= lambda x: x[1]["C"])
    
    ordenadas_lista = list(ordenadas)
    
  
    for i in range(len(ordenadas_lista)):
        name, valores = ordenadas_lista[i]
        init_task = True
        ordenadas_lista[i] = init_task
        timer = valores["t"]
        Xx = valores["C"]+valores["t"]
        print(f"Ejecutando {name}... C={valores['C']} t={valores['t']}")
        while init_task == True and timer != 0: 
            
            ordenadas_lista[i] = timer
            timer -=1
            if timer == 0 and ordenadas_lista[i] == True:
                init_task = False
                print(f"Se ha ejecutado {name}")
                print("x= ", Xx)
                break
            
            if ordenadas_lista[i-1] == True and ordenadas_lista[i-1] !=0:
                ordenadas_lista[i]+= ordenadas_lista[i-1]
                Xx+=1
            else:
                ordenadas_lista[i] == True
            
            time.sleep(timer)


        
    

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