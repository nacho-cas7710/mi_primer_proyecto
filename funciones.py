# class Persona:
#     def __init__(self, nombre, edad, dni):
#         self.nombre = nombre
#         self.edad = edad
#         self.dni = dni

#     def saludar(self):
#         print(f"Hola, mi nombre es {self.nombre}, tengo {self.edad} años y mi dni es {self.dni}")

# persona1 = Persona("joel", 17, 323232)
# persona2 = Persona("aj", 17, 2323232)

# persona1.saludar()  
# persona2.saludar()
# # # Accediendo a los atributos
# print(persona1.nombre)  # Salida: Ana
# print(persona2.edad)    # Salida: 30

#----------------------------------------------

# class Coche:
#     #ATRIBUTOS
#     def __init__(self, marca, modelo, año):
#         self.marca = marca
#         self.modelo = modelo
#         self.año = año
#     #FUNCIONES O METODOS
#     def describir(self):
#         print(f"Este coche es un {self.marca} {self.modelo} del año {self.año}.")

#     def arrancar(self):
#         print(f"El {self.marca} {self.modelo} está arrancando.")

# coche1 = Coche("Toyota", "Corolla", 2020)
# coche2 = Coche("Ford", "Mustang", 1968)


# coche1.describir()  # Salida: Este coche es un Toyota Corolla del año 2020.
# coche2.arrancar()
# coche2.describir()  

# # # # Accediendo a los atributos
# print(coche1.marca)  # Salida: Toyota
# print(coche2.año)    # Salida: 1968

#-------------------------------------------------------------

# class Libro:
#     def __init__(self, titulo, autor, paginas):
#         self.titulo = titulo
#         self.autor = autor
#         self.paginas = paginas

#     def info(self):
#         print(f"{self.titulo} escrito por {self.autor}, {self.paginas} páginas.")
#     def leer(self):
#         print("ellos los estan leyendo")

# libro1 = Libro("Cien Años de Soledad", "Gabriel García Márquez", 471)
# libro2 = Libro("1984", "George Orwell", 328)

# libro1.info()  # Salida: Cien Años de Soledad escrito por Gabriel García Márquez, 471 páginas.
# libro2.info()
# libro1.leer()  # Salida: 1984 escrito por George Orwell, 328 páginas.

# Accediendo a los atributos
#print(libro1.autor)   # Salida: Gabriel García Márquez
#print(libro2.titulo)  # Salida: 1984


#---------------------------------------------------------
# class Animal:
#     def _init_(self, especie, nombre):
#         self.especie = especie
#         self.nombre = nombre

#     def hacer_sonido(self):
#         print(f"{self.nombre} hace un sonido.")

#     def describir(self):
#         print(f"{self.nombre} es un {self.especie}.")

# animal1 = Animal("Perro", "Rex")
# animal2 = Animal("Gato", "Miau")

# animal1.hacer_sonido()  # Salida: Rex hace un sonido.
# animal2.describir()     # Salida: Miau es un Gato.

# # Accediendo a los atributos
# print(animal1.especie)  # Salida: Perro
# print(animal2.nombre)   # Salida: Miau

#-------------------------------------------------

# class Empleado:
#     def __init__(self, nombre, puesto, salario):
#         self.nombre = nombre
#         self.puesto = puesto
#         self.salario = salario

#     def trabajar(self):
#         print(f"{self.nombre} está trabajando como {self.puesto}.")

#     def obtener_salario(self):
#         print(f"{self.nombre} tiene un salario de {self.salario}.")

# empleado1 = Empleado("Carlos", "Ingeniero", 50000)
# empleado2 = Empleado("Ana", "Diseñadora", 45000)

# empleado1.trabajar()
# empleado1.obtener_salario()
# empleado2.trabajar()        # Salida: Carlos está trabajando como Ingeniero.
# empleado2.obtener_salario()  # Salida: Ana tiene un salario de 45000.

# # Accediendo a los atributos
# print(empleado1.puesto)  # Salida: Ingeniero
# print(empleado2.salario) # Salida: 45000


# class Estudiante:
#     def _init_(self, nombre, edad, carrera):
#         self.nombre = nombre
#         self.edad = edad
#         self.carrera = carrera

#     def estudiar(self):
#         print(f"{self.nombre} está estudiando {self.carrera}.")

#     def info(self):
#         print(f"Estudiante: {self.nombre}, Edad: {self.edad}, Carrera: {self.carrera}")


# estudiante1 = Estudiante("Pedro", 21, "Ingeniería")
# estudiante2 = Estudiante("Lucía", 22, "Medicina")


# estudiante1.estudiar()  # Salida: Pedro está estudiando Ingeniería.
# estudiante2.info()      # Salida: Estudiante: Lucía, Edad: 22, Carrera: Medicina

# # Accediendo a los atributos
# print(estudiante1.carrera)  # Salida: Ingeniería
# print(estudiante2.edad)     # Salida: 22

#--------------------------------------------------
# class Producto:
#     #atributos
#     def __init__(self, nombre, precio, stock):
#         self.nombre = nombre
#         self.precio = precio
#         self.stock = stock
#     #metodos
#     def vender(self, cantidad):
#         if cantidad <= self.stock:
#             self.stock -= cantidad
#             print(f"Vendidos {cantidad} de {self.nombre}. Stock restante: {self.stock}.")
#         else:
#             print(f"Stock insuficiente de {self.nombre}.")

#     def reponer(self, cantidad):
#         self.stock += cantidad
#         print(f"Repuestos {cantidad} de {self.nombre}. Stock actual: {self.stock}.")

# producto1 = Producto("Laptop", 1000, 20)
# producto2 = Producto("Teléfono", 500, 100)

# producto1.vender(21)    # Salida: Vendidos 5 de Laptop. Stock restante: 45.
# producto2.reponer(20)  # Salida: Repuestos 20 de Teléfono. Stock actual: 120.

# Accediendo a los atributos
# print(producto1.precio)  # Salida: 1000
# print(producto2.stock)   # Salida: 120

##ENCAPSULAR
# class CuentaBancaria:
#     def __init__(self, titular, saldo):
#         self.titular = titular
#         self.__saldo = saldo  # Atributo privado

#     def depositar(self, cantidad):
#         self.__saldo += cantidad
#         return f"Depósito exitoso. Nuevo saldo: {self.__saldo}"

#     def retirar(self, cantidad):
#         if cantidad <= self.__saldo:
#             self.__saldo -= cantidad
#             return f"Retiro exitoso. Nuevo saldo: {self.__saldo}"
#         return "Fondos insuficientes."

# # Crear cuenta bancaria
# cuenta = CuentaBancaria("Pedro", 1000)
# print(cuenta.depositar(500))
# print(cuenta.retirar(1400))

#HERENCIA
# class Animal:
#     def _init_(self, nombre):
#         self.nombre = nombre

#     def hacer_sonido(self):
#         return "Hace un sonido"

# class Perro(Animal):
#     def hacer_sonido(self):
#         return "Guau Guau"

# class Gato(Animal):
#     def hacer_sonido(self):
#         return "Miau"

# perro = Perro("Rex")
# gato = Gato("Whiskers")

# print(perro.nombre, ":", perro.hacer_sonido())
# print(gato.nombre, ":", gato.hacer_sonido())

#POLIMORFISMO
# class Ave:
#     def volar(self):
#         return "Algunas aves pueden volar."

# class Aguila(Ave):
#     def volar(self):
#         return "El águila vuela alto."

# class Pinguino(Ave):
#     def volar(self):
#         return "El pingüino no puede volar."

# ave1 = Aguila()
# ave2 = Pinguino()

# print(ave1.volar())
# print(ave2.volar())











#-------------------------------------------------
#RESOLUCION

# class Gato:
#     def __init__(self, nombre, color_pelo, color_ojos, cansancio=0, hambre=0):
#         self.nombre = nombre
#         self.color_pelo = color_pelo
#         self.color_ojos = color_ojos
#         self.cansancio = cansancio
#         self.hambre = hambre

#     def comer(self):
#         if self.hambre > 0:
#             self.hambre -= 1
#             print(f"{self.nombre} está comiendo. Hambre actual: {self.hambre}.")
#         else:
#             print(f"{self.nombre} no tiene hambre.")

#     def dormir(self):
#         if self.cansancio > 0:
#             self.cansancio -= 1
#             print(f"{self.nombre} está durmiendo. Cansancio actual: {self.cansancio}.")
#         else:
#             print(f"{self.nombre} no está cansado.")

#     def jugar(self):
#         self.cansancio += 1
#         self.hambre += 1
#         print(f"{self.nombre} está jugando. Cansancio actual: {self.cansancio}, Hambre actual: {self.hambre}.")

#     def acariciar(self):
#         print(f"{self.nombre} está siendo acariciado. ¡Ronronea feliz!")

# gato1 = Gato("Mittens", "Blanco", "Azules", cansancio=3, hambre=2)
# gato2 = Gato("Whiskers", "Negro", "Verdes", cansancio=1, hambre=3)
# gato3 = Gato("Tiger", "Atigrado", "Ambar", cansancio=0, hambre=1)


# # Uso de métodos para gato1
# gato1.comer()    # Salida: Mittens está comiendo. Hambre actual: 1.
# gato1.dormir()   # Salida: Mittens está durmiendo. Cansancio actual: 2.
# gato1.jugar()    # Salida: Mittens está jugando. Cansancio actual: 3, Hambre actual: 2.
# gato1.acariciar() # Salida: Mittens está siendo acariciado. ¡Ronronea feliz!

# # Uso de métodos para gato2
# gato2.comer()    # Salida: Whiskers está comiendo. Hambre actual: 2.
# gato2.dormir()   # Salida: Whiskers está durmiendo. Cansancio actual: 0.
# gato2.jugar()    # Salida: Whiskers está jugando. Cansancio actual: 1, Hambre actual: 3.
# gato2.acariciar() # Salida: Whiskers está siendo acariciado. ¡Ronronea feliz!

# # Uso de métodos para gato3
# gato3.comer()    # Salida: Tiger está comiendo. Hambre actual: 0.
# gato3.dormir()   # Salida: Tiger no está cansado.
# gato3.jugar()    # Salida: Tiger está jugando. Cansancio actual: 1, Hambre actual: 1.
# gato3.acariciar() # Salida: Tiger está siendo acariciado. ¡Ronronea feliz!


def todos_son_pares(lista):
    for num in lista:
        if num % 2 != 0:
            return False
    return True

# Listas de ejemplo
lista_pares = [2, 4, 6, 8, 10]
lista_mixta_pares = [2, 3, 4, 6]

# Pruebas
print("¿Todos son pares en lista_pares?:", todos_son_pares(lista_pares))           # True
print("¿Todos son pares en lista_mixta_pares?:", todos_son_pares(lista_mixta_pares)) # False


def es_primo(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

def todos_son_primos(lista):
    for num in lista:
        if not es_primo(num):
            return False
    return True

# Listas de ejemplo
lista_primos = [2, 3, 5, 7, 11]
lista_mixta_primos = [2, 4, 5, 9]

# Pruebas
print("¿Todos son primos en lista_primos?:", todos_son_primos(lista_primos))           # True
print("¿Todos son primos en lista_mixta_primos?:", todos_son_primos(lista_mixta_primos)) # False