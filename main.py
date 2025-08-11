import funciones

salir = bool(False)

while not salir:
    try:    
        opc = funciones.menu_principal()

        match opc:

            case 0:
                salir = funciones.salir_programa()

            case 1:
                n = float(input("\nInserte valor de la sucesión r  \n"))
                vector_r = funciones.llenar_vector('r',n)
                vector_a = funciones.llenar_vector('a',n)
                funciones.tabla_comparaciones(vector_a, vector_r, 'r(n)')
                funciones.graficar_sucesiones(vector_a,vector_r, 'r(n)')

            case 2:
                n = float(input("\nInserte valor de la sucesión p:  \n"))
                vector_p = funciones.llenar_vector('p',n)
                vector_a = funciones.llenar_vector('a',n)
                funciones.tabla_comparaciones(vector_a, vector_p, 'p(n)')
                funciones.graficar_sucesiones(vector_a,vector_p, 'p(n)')

            case 3:
                n = float(input("\nInserte valor de la sucesión q:  \n"))
                vector_q = funciones.llenar_vector('q',n)
                vector_a = funciones.llenar_vector('a',n)
                funciones.tabla_comparaciones(vector_a, vector_q, 'q(n)')
                funciones.graficar_sucesiones(vector_a,vector_q, 'q(n)')

            case _:
                print("\nError: Opción no válida. Por favor ingrese un número entre 0 y 3.\n")

    except ValueError:
        print("\nError: Entrada no válida. Por favor ingrese un número.\n")