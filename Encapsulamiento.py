class TarjetaCredito:
    def __init__(self, titular, numero_tarjeta, limite_credito, pin):
        self.titular = titular         #publico
        self.__numero_tarjeta = numero_tarjeta   #privado
        self.__limmite_credito = limite_credito  #privado
        self.__pin = pin                         #privado
        self.__saldo = limite_credito              #privado


    def get_saldo (self):
        return self.__saldo 
    
    def obtener_ultimo_numero (self):        #se utiliza un metodo para obtener el numero de tarjeta
         ultimos = self.__numero_tarjeta
         ultimos = ultimos[-4:]
         return ultimos

    def realizar_compra(self, monto, pin):
        # 1. Verificar que el PIN sea correcto
        if self.__pin == pin and self.__saldo >= monto:   # se usa un metodo para cambiar saldoss
            self.__saldo -= monto
        else:
            print("Tu saldo o pin es incorrecto")
    
    def pagar_tarjeta(self, monto):                  # se usa un metodo para cambiar saldoss
        if monto <= self.__limmite_credito:
            self.__saldo += monto
        else:
            print("el monto sobrepasa el lmite")

mi_tarjeta = TarjetaCredito("Cristofer", 1212323434344, 2000, 2345)

print(f"el saldo de mi tarjeta es {mi_tarjeta.get_saldo()}")

mi_tarjeta.realizar_compra(500, 2345)

print(f"el saldo de mi tarjeta es {mi_tarjeta.get_saldo()}")

mi_tarjeta.__saldo = 500 #al estar encapsulada no cambia

print(f"el saldo de mi tarjeta es {mi_tarjeta.get_saldo()}") #al estar encapsulada no cambia
