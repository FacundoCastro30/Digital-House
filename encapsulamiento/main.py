# toda esta practica se basa en el video de encapsulamiento. voy a tratar de crear objetos, importarlos y hacer metodos privados

from cuenta import cuentaBancaria


#creacion de una instancia (un cliente)
cuenta1 = cuentaBancaria("Facundo Castro", 10000)

#consulta de saldo mediante el metodo publico
print(cuenta1.consultar_saldo())

#deposito mediante el getter y reconsulta
cuenta1.deposito(25000)
# print(cuenta1.consultar_saldo()) comentado porque lo agregu a la funcion anterior


#retiro post deposito con reconsulta en misma linea
cuenta1.retiro(23000) #->exitoso y no se rompe

#pruebas de casos de error

cuenta1.deposito(-1000) #numero invalido, negativo
cuenta1.retiro(40000) #saldo insuficiente

#pruebas rapidas con otra instancia
cuenta2 = cuentaBancaria("Lucia Molina", 50000)

print(cuenta2.consultar_saldo())
cuenta2.deposito(10000)
cuenta2.retiro(30000)