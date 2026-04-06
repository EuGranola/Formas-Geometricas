from forma_geometrica import FormaGeometrica

class Retangulo (FormaGeometrica):
    def __init__ (self, base, altura):
        self.__base = base
        self.__altura = altura

    @property
    def base (self):
        return self.__base
    
    @property
    def altura (self):
        return self.__altura
    
    def CalcularArea(self):
        return self.__base * self.__altura