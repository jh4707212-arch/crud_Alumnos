def eliminar_estudiante():
    print("\n--- ELIMINAR ESTUDIANTE ---")
    for i, est in enumerate(estudiantes, 1):
        print(f"{i}. {est}")
    
    indice = int(input("Número a eliminar: ")) - 1
    if 0 <= indice < len(estudiantes):
        eliminado = estudiantes.pop(indice)
        print(f"✅ Estudiante '{eliminado}' eliminado correctamente.")
    else:
        print("❌ Opción inválida.")
