num1 = 0
num2 = 0
res = 0

def sumar(primer_numero, segundo_numero):
    res = primer_numero + segundo_numero
    print(res)



def restar(primer_numero, segundo_numero):
    res = primer_numero - segundo_numero
    print(res)


def multiplicar(primer_numero, segundo_numero):
    res = primer_numero * segundo_numero
    print(res)


def dividir(primer_numero, segundo_numero):
    res = primer_numero / segundo_numero
    print(res)

def es_par(numero):
    if numero % 2 == 0:
        print(f"El número {numero} es par")
    else:
        print(f"El número {numero} es impar")

while True:
    print("\n--- CALCULADORA ---")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Verificar si un número es par")
    print("6. Salir")

    opcion = input("Elige una opción: ")
    
    match opcion:
        case "6":
            pass
        case "5":
            num1 = int(input("Elige el primer número: "))
            pass
        case _:
            num1 = int(input("Elige el primer número: "))
            num2 = int(input("Elige el segundo número: "))

    match opcion:
        case "1":
            sumar(num1, num2)
        case "2":
            restar(num1, num2)
        case "3":
            multiplicar(num1, num2)
        case "4":
            dividir(num1, num2)
        case "5":
            es_par(num1)
        case "6":
            print("Saliendo de la calculadora.")
            break
        case _:
            print("Opción no válida. Por favor, elige una opción válida.")

    # Completa aquí usando match/case.