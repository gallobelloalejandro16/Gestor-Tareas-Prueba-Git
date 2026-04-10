tareas =[]

while True:
    print("=== Administracion de tareas ===")
    print("1. Crear tarea")
    print("2. Editar tarea")
    print("3. Eliminar tarea")
    print("4. Salir")

    opcion = int(input("\nSeleccione la opcion deseada: "))

    if opcion == 1:
        print("Ha seleccionado la opcion: Crear Tarea ")
        tarea = input("Indique el nombre de la tarea: ").capitalize()
        tareas.append(tarea)

        print(f"Lista de tareas: {tareas}")

    elif opcion == 2:
        print("Ha seleccionado la opcion: Editar Tarea ")
        tarea_editar = input("Indique la tarea a editar").capitalize()

        for task in tareas:
            if tarea_editar == task:
                pass
            else:
                print("La tarea indicada no esta registrada")

    elif opcion == 3:
        print("Ha seleccionado la opcion: Eliminar Tarea ")
        tarea_eliminar = input("Indique la tarea a eliminar: ").capitalize()

        for task in tareas:
            if tarea_eliminar == task:
                tareas.pop(tarea_eliminar)

                print(tareas)
            else:
                print("La tarea seleccionada no esta registrada")
                
    elif opcion == 4:
        print("Saliendo...")
        break
    else:
        print("La opcion es seleccionada es invalida, indique nuevamente: ")
        continue