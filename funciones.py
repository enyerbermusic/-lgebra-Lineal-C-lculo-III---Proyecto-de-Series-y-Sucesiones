import matplotlib.pyplot as plt
from tabulate import tabulate

#Menú Principal
def menu_principal():
    print("-----------------------------------")
    print("--Proyecto de Series y Sucesiones--")
    print("-----------------------------------")
    print("-            0. Salir.            -")
    print("-         1. Sucesión r.          -")
    print("-         2. Sucesión p.          -")
    print("-         3. Sucesión q.          -")
    print("")

    return int(input("Ingrese una opción -> \n"))

#Si n = 0, salir del programa
def salir_programa():
     print(f"\nHasta Luego. \n")
     return bool(True)

#Sucesión Recursiva r
def sucesion_r(n):
    if n == 0:
        return 0.99998 
    else:
        return 1/2 * sucesion_r(n-1)

#Sucesión Recursiva p
def sucesion_p(n):
    if n == 0:
        return 1
    elif n == 1:
        return 0.500001
    else:
        return 5/2 * sucesion_p(n-1) - sucesion_p(n-2)
    
#Sucesión Recursiva q
def sucesion_q(n):
    if n == 0:
        return 1
    elif n == 1:
        return 0.5
    elif n == 2:
        return 0.250001
    else:
        return 15/2 * sucesion_q(n-1) - 20 * sucesion_q(n-2) + 24 * sucesion_q(n-3)

#Sucesión Recursiva A
def sucesion_a(n):
    if n == 0:
        return 1
    return 1/2 * sucesion_a(n-1)

# Llenar vector con sucesiones
def llenar_vector(tipo_sucesion, n):
    vector = []
    n_int = int(n)  # Convertir n a entero para iterar
    
    for i in range(n_int):
        if tipo_sucesion == 'r':
            vector.append(sucesion_r(i))
        elif tipo_sucesion == 'p':
            vector.append(sucesion_p(i))
        elif tipo_sucesion == 'q':
            vector.append(sucesion_q(i))
        elif tipo_sucesion == 'a':
            vector.append(sucesion_a(i))
    
    return vector

#Mostrar vectores con sus diferencias
def tabla_comparaciones(vector_a, vector_sec, nombre_sec):
    diferencias = [a - s for a, s in zip(vector_a, vector_sec)]
    
    # Preparar datos para la tabla con formato controlado
    tabla = []
    for n, (a_val, sec_val, diff) in enumerate(zip(vector_a, vector_sec, diferencias)):
        tabla.append([
            f"{n}",                  # n con 2 dígitos
            f"{a_val}",           # A(n) con 8 decimales fijos
            f"{sec_val}",         # Sucesión con 8 decimales fijos
            f"{diff}"            # Diferencia con 10 decimales fijos
        ])
    
    # Mostrar tabla con formato mejorado
    print(f"\nTabla comparativa: A(n) vs {nombre_sec} (n=0 a {len(vector_a)-1})")
    print(tabulate(tabla, 
                 headers=[" n", "    A(n)    ", f"  {nombre_sec.ljust(6)}  ", "  Diferencia  "], 
                 tablefmt="grid",
                 stralign="decimal",    # Alinea por el punto decimal
                 numalign="decimal"))

# Graficar vectores y sus diferencias
def graficar_sucesiones(vector_a, vector_dos, nombre_vector):
    n = len(vector_a)
    n_values = range(n)  # Índices enteros para el eje x
    diferencias = [a - s for a, s in zip(vector_a, vector_dos)]
    
    plt.figure(figsize=(12, 5))
    
    # Gráfico de las sucesiones
    plt.subplot(1, 2, 1)
    plt.plot(n_values, vector_a, 'b-', label='A(n)')
    plt.plot(n_values, vector_a, 'bo')
    plt.plot(n_values, vector_dos, 'r--', label=nombre_vector)
    plt.plot(n_values, vector_dos, 'r^')
    plt.title(f'Comparación: A(n) vs {nombre_vector}')
    plt.xlabel('n')
    plt.ylabel('Valor')
    plt.legend()
    plt.grid(True)
    
    # Evitar notación científica en el eje y
    plt.gca().ticklabel_format(axis='y', style='plain', useOffset=False)
    
    # Gráfico de diferencias
    plt.subplot(1, 2, 2)
    plt.plot(n_values, diferencias, 'g-.', label=f'A(n) - {nombre_vector}')
    plt.plot(n_values, diferencias, 'go')
    plt.title(f'Diferencia: A(n) - {nombre_vector}')
    plt.xlabel('n')
    plt.ylabel('Diferencia')
    plt.legend()
    plt.grid(True)
    
    # Evitar notación científica en el eje y
    plt.gca().ticklabel_format(axis='y', style='plain', useOffset=False)
    
    plt.tight_layout()
    plt.show()