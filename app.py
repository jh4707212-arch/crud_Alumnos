def mostrar_estudiantes():
    print("\n--- LISTA DE ESTUDIANTES ---")
    for i, estudiante in enumerate(estudiantes, 1):
        print(f"{i}. {estudiante}")
