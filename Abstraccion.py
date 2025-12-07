class Cafetera:
    def __init__(self, cantidad_max):
        self.cantidad_max = cantidad_max
        self.cantidad_agua = 0
        self.encedida = False

    
    def llenar_agua(self, cantidad):
        if cantidad > self.cantidad_max:
            print("Por favor ingrese una cantidad menor, sobrepasa el limite")
        
        elif cantidad < 0:
            print("Los valores tienen que ser mayores")

        else: 
            self.cantidad_agua += cantidad 
            return f"Agua agregada. Total: {self.cantidad_agua}ml"
    

    def encender(self):
        self.encedida = True

    def apagar(self):
        self.encedida = False

    
    def preparar_cafe(self, cantidad_ml):
        if cantidad_ml >= self.cantida_agua and self.encedida:
            print("Su cafe esta listo "+ cantidad_ml)
        
        else:
            print("Por favor encienda o baje el nivel de ml")

    def atributos(self):
        print("cantidad máxima", self.cantidad_max)
        print("cantidad agua", self.cantidad_agua)
        print("está encendida", self.encedida)
    

mi_cafetera = Cafetera(1000)

mi_cafetera.llenar_agua(2000)
mi_cafetera.encender()

mi_cafetera.atributos()

#Con esto no mostramos el proceso de como la enciende, ni como válida cuando llena el agua


    

    

       