
class Casa:
    def __init__(self, color, habitaciones):
        self.color = color     
        self.habitaciones = habitaciones

    def describir(self):         
        print(f"Casa {self.color} con {self.habitaciones} habitaciones")

# Objeto
mi_casa = Casa("Marron", 3)
mi_casa.describir()