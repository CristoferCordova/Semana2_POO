#Se va a utilizar el código de la tarjeta de crédito 
class TarjetaCredito:
    def __init__(self, titular, numero_tarjeta, limite_credito, pin):
        self.titular = titular         #publico
        self.numero_tarjeta = numero_tarjeta   #privado
        self.limmite_credito = limite_credito  #privado
        self.pin = pin                         #privado
        self.saldo = limite_credito              #privado


    def get_saldo (self):
        return self.__saldo 
    
    def obtener_ultimo_numero (self):        
         ultimos = self.numero_tarjeta
         ultimos = ultimos[-4:]
         return ultimos

    def realizar_compra(self, monto, pin):
        # 1. Verificar que el PIN sea correcto
        if self.pin == pin and self.saldo >= monto:   
            self.saldo -= monto
            print(f"el moto del saldo de tarjeta normal es {self.saldo}")
        else:
            print("Tu saldo o pin es incorrecto")
    
    def pagar_tarjeta(self, monto):                 
        if monto <= self.limmite_credito:
            self.saldo += monto
        else:
            print("el monto sobrepasa el lmite")

class TarjetaGOld(TarjetaCredito):
    def __init__(self, titular, numero_tarjeta, limite_credito, pin, cash): 
        super().__init__(titular, numero_tarjeta, limite_credito, pin)
        self.cash = cash
        self.cash_acumulado = 0

    def calculo_cash (self, monto_comprado):           
        cash_valor = monto_comprado * self.cash
        self.cash_acumulado += cash_valor

    def obtener_cash_acumulado(self):
        print(f"EL cash acumulado es {self.cash_acumulado}")

    def realizar_compra(self, monto, pin):
        # 1. Verificar que el PIN sea correcto
        if self.pin == pin and self.saldo >= monto:   
            self.saldo -= monto * (1-0.05)
            print(f"el moto del saldo de tarjeta gold es {self.saldo}")
        else:
            print("Tu saldo o pin es incorrecto")

def ver_saldo(tipo_tarjeta, monto, pin):
    tipo_tarjeta.realizar_compra(monto, pin)

primera_tarjeta_gold = TarjetaGOld ("Cristofer", "213234343434", 4000, 1234, 0.02)

tarjeta_normal = TarjetaCredito ("Cristofer", "213234343434", 4000, 1234)


ver_saldo(primera_tarjeta_gold, 500, 1234)  # como podemos ver los resultados son diferentes aplicando el mismo metodo, en laa gold el saldo es mayor porque tiene un 5% de descuento


ver_saldo(tarjeta_normal, 500, 1234)  #Se aplica el polimorsfismo, misma función resultados diferentes