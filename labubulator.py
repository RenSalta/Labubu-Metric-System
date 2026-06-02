def menu():
    print("\n--- CONVERTIDOR DE MEDIDAS ---")
    print("1. Kilómetros a Millas")
    print("2. Millas a Kilómetros")
    print("3. Centímetros a Pulgadas")
    print("4. Pulgadas a Centímetros")
    print("5. Salir")

def convertir():
    while True:
        menu()
        opcion = input("\nSelecciona una opción (1-5): ")

        if opcion == '5':
            print("¡Hasta luego!")
            break

        if opcion in ['1', '2', '3', '4']:
            try:
                valor = float(input("Ingresa la cantidad a convertir: "))
                if valor < 0:
                    print("Por favor, ingresa un valor positivo.")
                    continue
            except ValueError:
                print("Entrada inválida. Por favor, ingresa un número.")
                continue

            if opcion == '1':
                resultado = valor * 0.621371
                print(f"{valor} km equivalen a {resultado:.4f} millas.")
            elif opcion == '2':
                resultado = valor * 1.60934
                print(f"{valor} millas equivalen a {resultado:.4f} km.")
            elif opcion == '3':
                resultado = valor / 2.54
                print(f"{valor} cm equivalen a {resultado:.4f} pulgadas.")
            elif opcion == '4':
                resultado = valor * 2.54
                print(f"{valor} pulgadas equivalen a {resultado:.4f} cm.")
        else:
            print("Opción no válida. Elige un número del 1 al 5.")

# Ejecutar el programa
convertir()