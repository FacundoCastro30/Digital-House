def decorador(func):
    def envoltorio():
        print("antes")
        func()
        print("despues")
    return envoltorio

def hola():
    print("Hola mundo")
saludo = decorador(hola)

saludo()