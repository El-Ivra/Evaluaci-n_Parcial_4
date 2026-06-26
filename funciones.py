def menu():
    print("========Menú Principal=======")
    print("1. Agregar Tarea")
    print("2. Buscar Tarea")
    print("3. Eliminar Tarea")
    print("4. Actualizar Estado")
    print("5. Mostrar Tareas")
    print("6. Salir")

def leer_opcion():
    opt_valido = False
    while not opt_valido:
        try:
            opt = int(input("Ingrese una opción (1-6): "))
        except ValueError:
            print("Debe ser un numero entero, intente nuevamente")
        else:
            if opt < 1 or opt > 6:
                print("Opcion no manejada, por favor escoja una de las 6 opciones ofrecidas")
            else:
                opt_valido = True
                return opt
                

def validar_descripcion(valor):
    return valor.strip() != ""

def validar_prioridad(valor):
    return 1 <= valor <= 10

def validar_tiempo_estimado(valor):
    return valor > 0

def agregar_tarea(coleccion):
    descripcion = input("Ingrese la descripción de la tarea: ")
    try:
        prioridad = int(input("Ingrese el nivel de prioridad: "))
        tiempo_estimado = float(input("Ingrese el tiempo estimado: "))
    except ValueError:
        print("El formato del valor ingresado no es valido, finalizando registro")
        return

    if not validar_descripcion(descripcion):
        print("(!)Error: La descripción no puede estar vacia ni estar compuesta solo por espacios.")
    elif not validar_prioridad(prioridad):
        print("(!)Error: El nivel de prioridad debe establecerse entre del 1-10")
    elif not validar_tiempo_estimado(tiempo_estimado):
        print("(!)Error: El tiempo estimado debe ser un entero o decimal mayor a 0")
    else:
        tarea = {
            "descripcion":descripcion.strip(),
            "prioridad":prioridad,
            "tiempo_estimado":tiempo_estimado,
            "completada":False
        }
        coleccion.append(tarea)

def buscar_posicion(coleccion,dato_a_buscar):
    for posicion,tarea in enumerate(coleccion):
        if tarea['descripcion'] == dato_a_buscar:
            return posicion
    return -1

def eliminar_tarea(coleccion):
    dato_a_buscar = input("Ingrese la descripción de la tarea que desea eliminar: ")
    posicion = buscar_posicion(coleccion,dato_a_buscar)
    if posicion == -1:
        print(f"La tarea '{dato_a_buscar}'no se encuentra registrada")
    else:
        coleccion.pop(posicion)
        print("La tarea ha sido eliminada con éxito")

def actualizar_estado(coleccion):
    for tarea in coleccion:
        if tarea['prioridad'] >= 5:
            tarea['completada'] = True
        else:
            tarea['completada'] = False
    print("Tarea/s actualizada/s")

def mostrar_tareas(coleccion):
    actualizar_estado(coleccion)
    print("\n-----Lista De Tareas-----")
    for posicion,tarea in enumerate(coleccion,1):
        print(f"Tarea {posicion}:")
        print(f"Descripcion: {tarea['descripcion']}")
        print(f"Prioridad: {tarea['prioridad']}")
        print(f"Tiempo estimado: {tarea['tiempo_estimado']}")
        if tarea['completada']:
            print("Estado: Completada")
        else:
            print("Estado: Pendiente")
            print("--------------------------\n")
