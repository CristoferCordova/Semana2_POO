#Se va a utilizar el código de la tarjeta de crédito 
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

class TarjetaGOld(TarjetaCredito):
    def __init__(self, titular, numero_tarjeta, limite_credito, pin, cash): #Se eañadió una nueva característica a nuestra tarjeta
        super().__init__(titular, numero_tarjeta, limite_credito, pin)
        self.cash = cash
        self.cash_acumulado = 0

    def calculo_cash (self, monto_comprado):            #se agregó un nuevo metodo 
        cash_valor = monto_comprado * self.cash
        self.cash_acumulado += cash_valor

    def obtener_cash_acumulado(self):
        print(f"EL cash acumulado es {self.cash_acumulado}")


primera_tarjeta_gold = TarjetaGOld ("Cristofer", "213234343434", 4000, 1234, 0.02)

print(f"Los ultimos 4 numeros de mi tarjeta son {primera_tarjeta_gold.obtener_ultimo_numero()}")

primera_tarjeta_gold.realizar_compra(500,1234) #metodo heredado
primera_tarjeta_gold.calculo_cash(500)
primera_tarjeta_gold.obtener_cash_acumulado()
primera_tarjeta_gold.pagar_tarjeta(500)
print(f"mi saldo es {primera_tarjeta_gold.get_saldo()}")



