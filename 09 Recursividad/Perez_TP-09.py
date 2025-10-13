#1) Crea una función recursiva que calcule el factorial de un número. Luego, utiliza esa
#función para calcular y mostrar en pantalla el factorial de todos los números enteros
#entre 1 y el número que indique el usuario


def factorial_recursiva(num):
    if num == 0:
        return 1
    else:
        return num * factorial_recursiva(num-1)
    
print(factorial_recursiva(5))


num = int(input("ingrese el numero: "))


for i in range(1,num+1):
    print(f"El factorial del numero {i} es : {factorial_recursiva(i)}")
    
    
    
#2) Crea una función recursiva que calcule el valor de la serie de Fibonacci en la posición
#indicada. Posteriormente, muestra la serie completa hasta la posición que el usuario
#especifique.

def fibonacci(num):
    if num == 0:
        return 0
    elif num == 1:
        return 1
    else:
        return fibonacci(num-1) + fibonacci(num-2)
    
posicion = int(input("Ingrese la posición de Fibonacci: "))
print(f"El valor en la posición {posicion} es: {fibonacci(posicion)}")

for i in range(1,posicion+1):
    print(f"El valor fibonacci de la posicion {i} es: {fibonacci(i)}")
    
    
#3) Crea una función recursiva que calcule la potencia de un número base elevado a un
#exponente, utilizando la fórmula 𝑛
#𝑚 = 𝑛 ∗ 𝑛
#(𝑚−1)



def potencia(base, exponente):

    if exponente == 0:
        return 1
    else:
        return base * potencia(base, exponente - 1)


base = int(input("Ingrese la base: "))
exponente = int(input("Ingrese el exponente: "))
resultado = potencia(base, exponente)

print(f"{base} elevado a la {exponente} es: {resultado}")


#4) Crear una función recursiva en Python que reciba un número entero positivo en base
#decimal y devuelva su representación en binario como una cadena de texto.

def decimal_a_binario(n):
    if n == 0:
        return "0"
    elif n == 1:
        return "1"

    else:
        return decimal_a_binario(n // 2) + str(n % 2)
    
    
print(decimal_a_binario(10))


#5) Implementá una función recursiva llamada es_palindromo(palabra) que reciba una
#cadena de texto sin espacios ni tildes, y devuelva True si es un palíndromo o False si no lo es


def es_palindromo(palabra):
    if len(palabra) <= 1:
        return True
    elif palabra[0] == palabra[-1]:

        return es_palindromo(palabra[1:-1])
    else:
        return False

texto = input("Ingrese una palabra (sin espacios ni tildes): ").lower()
resultado = es_palindromo(texto)

if resultado:
    print(f"'{texto}' es un palíndromo")
else:
    print(f"'{texto}' no es un palíndromo")
    
    
    
#6) Escribí una función recursiva en Python llamada suma_digitos(n) que reciba un
#número entero positivo y devuelva la suma de todos sus dígitos.


def suma_digitos(n):

    if n < 10:
        return n

    else:
        return (n % 10) + suma_digitos(n // 10)

numero = int(input("Ingrese un número entero positivo: "))
resultado = suma_digitos(numero)

print(f"La suma de los dígitos de {numero} es: {resultado}")



#7) Un niño está construyendo una pirámide con bloques. En el nivel más bajo coloca n
#bloques, en el siguiente nivel uno menos (n - 1), y así sucesivamente hasta llegar al
#último nivel con un solo bloque.

def contar_bloques(n):
    if n == 1:
        return 1
    else:
        return n + contar_bloques(n - 1)

nivel = int(input("Ingrese la cantidad de bloques en el nivel más bajo: "))
total = contar_bloques(nivel)

print(f"Para construir la pirámide se necesitan {total} bloques en total.")


#8) Escribí una función recursiva llamada contar_digito(numero, digito) que reciba un
#número entero positivo (numero) y un dígito (entre 0 y 9), y devuelva cuántas veces
#aparece ese dígito dentro del número.


def contar_digito(numero, digito):
    if numero < 10:
        return 1 if numero == digito else 0
    else:
        ultimo = numero % 10 
        resto = numero // 10  
        if ultimo == digito:
            return 1 + contar_digito(resto, digito)
        else:
            return contar_digito(resto, digito)

n = int(input("Ingrese un número entero positivo: "))
d = int(input("Ingrese el dígito a buscar (0-9): "))
resultado = contar_digito(n, d)

print(f"El dígito {d} aparece {resultado} veces en {n}.")
