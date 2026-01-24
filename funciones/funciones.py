# a modo de prueba, de los ejemplos de argumentos. el loop interior de la funcion hace que printee y corte independientemente de la cantidad de argumentos, sin fallar


def abc(*numeros):
    i = 0
    while i < len(numeros):
        print(numeros[i])
        i += 1


abc(1, 2, 3, 4, 5, 6)
