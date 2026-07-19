print("Métodos numéricos disponibles:")  #Esta parte permite mostrar las opciones del usuario para elegir.
print("1: Cálculos de Errores Absolutos y Relativos.")
print("2: Método de Bisección.")
print("3: Método de Newton-Raphson.")
print("4: Método de Secantes.")
print("5: Método de Eliminación Gausiana")
print("6: Método de Gauss Jordan")

o = input("Introduzca el número del método numérico de su elección:") #Permite introducir el número que tiene la opción que deseamos.

if o == "1":
    print("Cálculos de Errores Absolutos y Relativos")
    va= float (input("Ingrese número de medida estimado:"))
    vr= float (input("Ingrese número de medida real:"))

    print("Es importante recordar que el error de truncamiento es la diferencia de los valor real y el valor truncado")

    ea=va-vr

    print("El error absoluto es de:", ea)

    print("Se procede a calcular el error relativo:")

    er= (ea/vr)*100

    print("El error relativo es de:", er)
    redondeo=round(er, 4)

    print("Número redondeado:", redondeo)

elif o =="2":
    print("Método de Bisección")
    import math

    a = float(input("Ingresa punto a: "))
    b = float(input("Ingresa punto b: "))
    tope = 0.001

    m = (a + b) / 2

    print("El punto medio es:", m)

    e = ((b - a) / 2) * 100

    print("El error es del:", e, "%")

    fa = 2.718**(3 * a) - 4
    fb = 2.718**(3 * b) - 4



    if fa * fb < 0:

     while abs(b - a) > tope:

        m = (a + b) / 2
        fm = 2.718**(3 * m) - 4

        if fm == 0:
            break

        elif fa * fm < 0:
            b = m
            fb = fm

        else:
            a = m
            fa = fm

        print("La raíz más cercana a cero (0) es:", m)
        print("Los signos serían:", fa, fb, fm)

    else:
        print("No hay valor viable en esos dos puntos")

elif o =="3":
    print("Método de Newton-Raphson")
    import math


    def f(x):
     return (2**x) -5*x + 2
  
    def df(x):
     return (2**x) * math.log(2) - 5
 
    x = float(input("Añade el valor de x:"))
    max_inter = 100
    tol = 0.01
    i = 0

    while (i<max_inter):
      xn = x - (f(x) / df(x))

      print("El resultado de la interacción", i+1, "es igual a", xn)


      if abs(xn - x) < tol:
        break

      x=xn
      i+=1

  

elif o =="4":
    print("Método de Secantes")
    import math


    tope = 0.01
    max_i = 100
    x = float(input("Añade el primer número:"))
    xn = float(input("Añade el segundo número:"))

    def f(x):
          return (2**x) - (5*x) + 2

    def f(xn):
          return (2**xn) - (5*xn) + 2

   
    i = 0

    while (i < max_i):
         xi = xn - (f(xn))*(xn- x)/(f(xn) - f(x))
    
         print("El resultado en la interacción", i + 1, "es de:", xi)

         if abs (xi - xn) < tope:
          break


         x=xn
         xn=xi
         i+=1

    print("El resultado más cercano a cero (0) es:", xi)

elif o == "5":
    print("Método de Eliminación Gausiana")

    # Programa de Eliminación Gaussiana

    n = 3

# Matriz aumentada
    A = []

    print("Ingrese los coeficientes de la matriz aumentada:")

    for i in range(n):
     fila = []
     for j in range(n + 1):
        valor = float(input(f"Fila {i+1}, Columna {j+1}: "))
        fila.append(valor)
    A.append(fila)

# Eliminación hacia adelante
    for i in range(n):
    # Verificar pivote
        if A[i][i] == 0:
          print("No se puede resolver porque el pivote es cero.")
          exit()

    # Hacer ceros debajo del pivote
    for j in range(i + 1, n):
        factor = A[j][i] / A[i][i]
        for k in range(n + 1):
            A[j][k] = A[j][k] - factor * A[i][k]

# Sustitución hacia atrás
    x = [0] * n

    for i in range(n - 1, -1, -1):
        suma = 0
        for j in range(i + 1, n):
         suma += A[i][j] * x[j]
         x[i] = (A[i][n] - suma) / A[i][i]

# Mostrar resultados
    print("\nSolución:")
    for i in range(n):
       print(f"x{i+1} = {x[i]:.2f}")

elif o == "6":
    print("Método de Gauss Jordan")
    # Método de Gauss-Jordan para 3 ecuaciones

# Matriz aumentada (3x4)
    matriz = [
          [2, 1, -1, 8],
          [-3, -1, 2, -11],
          [-2, 1, 2, -3]
             ]

    n = 3

    print("Matriz inicial:")
    for fila in matriz:
         print(fila)

# Método de Gauss-Jordan
    for i in range(n):

    # Hacer que el pivote sea 1
        pivote = matriz[i][i]
        for j in range(n + 1):
             matriz[i][j] /= pivote

    # Hacer ceros en las demás filas
        for k in range(n):
           if k != i:
             factor = matriz[k][i]
             for j in range(n + 1):
                matriz[k][j] -= factor * matriz[i][j]

           print("\nMatriz reducida:")
           for fila in matriz:
             print(["{:.2f}".format(x) for x in fila])

# Mostrar resultados
    print("\nSolución:")
    print("x =", round(matriz[0][3], 2))
    print("y =", round(matriz[1][3], 2))
    print("z =", round(matriz[2][3], 2))


else:
    print("Intente con otro número.")

