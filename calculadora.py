"""Calculadora basica en Python."""


def suma(a, b):
    return a + b


def resta(a, b):
    return a - b


def multiplicacion(a, b):
    return a * b


def division(a, b):
    if b == 0:
        return "Error: Division entre cero"
    return a / b


def mostrar_menu():
    print("\n===== CALCULADORA BASICA =====")
    print("1. Suma")
    print("2. Resta")
    print("3. Multiplicacion")
    print("4. Division")
    print("5. Salir")
    print("==============================")


def obtener_numeros():
    while True:
        try:
            num1 = float(input("Ingresa el primer numero: "))
            num2 = float(input("Ingresa el segundo numero: "))
            return num1, num2
        except ValueError:
            print("Error: Ingresa un numero valido.")


def main():
    while True:
        mostrar_menu()
        opcion = input("Selecciona una opcion (1-5): ")

        if opcion == "5":
            print("Gracias por usar la calculadora. Hasta luego!")
            break

        if opcion not in ("1", "2", "3", "4"):
            print("Opcion no valida. Intenta de nuevo.")
            continue

        num1, num2 = obtener_numeros()

        if opcion == "1":
            resultado = suma(num1, num2)
            simbolo = "+"
        elif opcion == "2":
            resultado = resta(num1, num2)
            simbolo = "-"
        elif opcion == "3":
            resultado = multiplicacion(num1, num2)
            simbolo = "*"
        elif opcion == "4":
            resultado = division(num1, num2)
            simbolo = "/"

        print(f"\nResultado: {num1} {simbolo} {num2} = {resultado}")


if __name__ == "__main__":
    main()
