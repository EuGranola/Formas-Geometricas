from forma_geometrica import FormaGeometrica

class Circulo (FormaGeometrica):
    def __init__ (self, raio):
        self.__raio = raio

    @property
    def raio (self):
        return self.__raio
    
    @staticmethod
    def pi ():
        return 3.14159

    def CalcularArea (self):
        return self.pi() * (self.__raio ** 2)
