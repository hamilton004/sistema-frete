from abc import ABC, abstractmethod


class Transporte(ABC):
    def __init__(self,distancia):
        self.distancia = distancia
    @abstractmethod
    def calcular_frete(self):
        pass
class Moto(Transporte):
    taxa = 0.50

    def calcular_frete(self):
        return f'R${self.distancia * self.taxa}'


class Drone(Transporte):
    taxa = 9.50

    def calcular_frete(self):
        if self.distancia >10:
            return '[red]Indisponível[/]'
        else:
            return f'R${self.distancia  * self.taxa:.2f}'


class Caminhao(Transporte):
    taxa = 1.20
    def calcular_frete(self):
        if self.distancia < 50:
            return '[red]Indisponível[/] '
        else:
            return  f'R${self.distancia * self.taxa:.2f}'
