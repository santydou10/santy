#1. Diseña una función que tome como parámetro 2 números, y que devuelva una
#lista que contenga TODOS los números enteros entre estos 2 incluyendo AMBOS
#parámetros.
#Ejemplo: los parámetros para mi función son 1 y 9, por lo tanto, mi función
#retornara: [1,2,3,4,5,6,7,8,9] 

#def lista_numero(numero1, numero2):
   # if numero1 <= numero2:
        #return list(range(numero1, numero2 + 1))
    #else:
        #return list(range(numero1, numero2 - 1, -1))

#num1 = int(input("Ingrese el primer numero: "))
#num2 = int(input("Ingrese el segundo numero: "))

#print( lista_numero(num1, num2))



#2. Escribir una función que tome como parámetro 2 números, y retorne una lista con
#todos los números pares entre estos, EXCLUYENDO a los parámetros.
#Ejemplo: los parámetros son 4 y 9, por lo tanto, la función retornara: [6,8] 


#def num_pares(num1, num2):
 #   lista = []
  #  if num1 < num2:
   #     for i in range(num1 + 1, num2):  
    #        if i % 2 == 0:
     #           lista.append(i)
    #else:
     #   for i in range(num1 - 1, num2, -1): 
      #      if i % 2 == 0:
       #         lista.append(i)
    #return lista

#numero1 = int(input("Ingrese el primer número: "))
#numero2 = int(input("Ingrese el segundo número: "))

#resultado = num_pares(numero1, numero2)
#print("Los números pares entre", numero1, "y", numero2, "son:", resultado)



#3. Escribir una función que tome 2 parámetros, el primero que reciba una cadena, y
#el segundo que reciba un carácter. La función tendrá que retornar la cantidad de
#veces que aparece ese carácter en esa cadena.
#Ejemplo: si los parámetros son “Hola mi nombre es Sebastián” y “s”, la función
#tendrá que retornar 3 ya que la “s” se encuentra 3 veces repetidas en mi cadena.


#def contar_caracter(cadena, caracter):
 #   if len(caracter) != 1:
  #      return 
    
   # contador = 0
    #for c in cadena:
     #   if c == caracter:   
      #      contador += 1
    #return contador

#texto = input("Ingrese una cadena de texto: ")
#car = input("Ingrese el carácter a buscar: ")

#resultado = contar_caracter(texto, car)
#print(f"El carácter '{car}' aparece {resultado} veces en la cadena.")



#4. Elaborar una función que tome como parámetro 2 números, y retorne una lista con
#todos los números primos entre ese rango de números.
#Ejemplo: mis parámetros son 4 y 45, la función tendrá que retornar: [5, 7, 11, 13,
#17, 19, 23, 29, 31, 37, 41, 43].


#def numero_primo(numero):
#    if numero < 2:
#        return False
#    for i in range(2, int(numero**0.5) + 1):  
#        if numero % i == 0:
#            return False
#    return True

#def primos_en_rango(inicio, fin):
#    primos = []
#    for num in range(inicio, fin + 1):
#        if numero_primo(num):
#            primos.append(num)
#    return primos

#a = int(input("Ingrese el primer número del rango: "))
#b = int(input("Ingrese el segundo número del rango: "))

#resultado = primos_en_rango(a, b)
#print(f"Los números primos entre {a} y {b} son: {resultado}")



#5. Elaborar una función que tome como parámetro una lista, y devuelva un bool que
# diga si en esa lista TODOS sus números son pares. 


#def todos_pares(lista):
#    for num in lista:
#        if num % 2 != 0:   
#            return False
#    return True

#lista = []
#cantidad = int(input("¿Cuántos números quiere ingresar en la lista? "))

#for i in range(cantidad):
#    numero = int(input(f"Ingrese el número {i+1}: "))
#    lista.append(numero)

#resultado = todos_pares(lista)
#print(f"La lista ingresada es: {lista}")
#print("¿Todos los números son pares?:", resultado)



#6. Elaborar una función que tome como parámetro una lista y devuelva un bool que
# diga si en esa lista TODOS sus números son primos.

 
#def numero_primo(numero):
#    if numero < 2:
#        return False
#    for i in range(2, int(numero**0.5) + 1):
#        if numero % i == 0:
#            return False
#    return True

#def todos_primos(lista):
#    for num in lista:
#        if not numero_primo(num):
#            return False
#    return True

#entrada = input("Ingrese los números de la lista separados por espacio: ")
#lista = [int(x) for x in entrada.split()]

#resultado = todos_primos(lista)
#print(f"La lista ingresada es: {lista}")
#print("Todos sus números son primos:", resultado)









































