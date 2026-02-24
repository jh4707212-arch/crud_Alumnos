def actualizar_estudiante():
    print("\n--- EDITAR ESTUDIANTE ---")
    for i, est in enumerate(estudiantes, 1):
        print(f"{i}. {est}")
    
    indice = int(input("Número a editar: ")) - 1
    if 0 <= indice < len(estudiantes):
        nuevo_nombre = input("Nuevo nombre: ")
        estudiantes[indice] = nuevo_nombre
        print("✅ Actualizado correctamente.")
    else:
        print("❌ Opción inválida.")
