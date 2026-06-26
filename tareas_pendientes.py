from funciones import menu,leer_opcion,agregar_tarea,buscar_posicion,eliminar_tarea,actualizar_estado,mostrar_tareas

coleccion = []

salir = False
while not salir:
    menu()
    opt = leer_opcion()

    if opt == 1:
        agregar_tarea(coleccion)
    elif opt == 2:
        dato_a_buscar = input("Ingrese la descripcion de la tarea que desea buscar: ")
        posicion = buscar_posicion(coleccion,dato_a_buscar)

        if posicion != -1:
            print("Su tarea fue encontrada con exito")
            print(coleccion[posicion])
        else:
            print(f"La tarea con la descripcion '{dato_a_buscar}' no se encuentra registrada")

    elif opt == 3:
        eliminar_tarea(coleccion)

    elif opt == 4:
        actualizar_estado(coleccion)

    elif opt == 5:
        mostrar_tareas(coleccion)

    else:
        salir = True

print("Gracias por usar el sistema. Vuelva Pronto")