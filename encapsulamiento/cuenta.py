
#creacion de la clase
class cuentaBancaria:
    def __init__(self, titular, saldo_inicial):
        self.__titular = titular #privado
        self.__saldo = saldo_inicial #privado


    #esto es un getter, usado para consultar saldo de la instancia    
    def consultar_saldo(self):
        return f"Su saldo es ${self.__saldo}"

    #estos son setters, usados para configurar en este caso el saldo (ingreso y egreso)
    def deposito(self, cantidad):
        if cantidad > 0:
            self.__saldo += cantidad
            print(f"Deposito de ${cantidad} exitoso. {self.consultar_saldo()}") # su nuevo saldo es ${self.saldo} -> lo rompe, por parametro privado
        else:
            print(f"Error en el deposito. {self.consultar_saldo()}")

    def retiro(self, cantidad):
        if 0 < cantidad <= self.__saldo:
            self.__saldo -= cantidad
            print(f"Retiro de ${cantidad} exitoso, {self.consultar_saldo()}")
        else:
            print(f"Error o saldo insuficiente. {self.consultar_saldo()}")

