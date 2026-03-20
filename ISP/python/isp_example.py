# ✅ ISP - Interface Segregation Principle en Python
# Las interfaces (abstracciones) deben ser pequeñas y específicas.

from abc import ABC, abstractmethod

class Imprimible(ABC):
    @abstractmethod
    def imprimir(self, documento: str):
        pass

class Escaneable(ABC):
    @abstractmethod
    def escanear(self, documento: str):
        pass

class ImpresoraSimple(Imprimible):
    def imprimir(self, documento: str):
        print(f"Imprimiendo: {documento}")

class ImpresoraMultifuncional(Imprimible, Escaneable):
    def imprimir(self, documento: str):
        print(f"Multifuncional imprimiendo: {documento}")

    def escanear(self, documento: str):
        print(f"Multifuncional escaneando: {documento}")

if __name__ == "__main__":
    simple = ImpresoraSimple()
    simple.imprimir("Factura.pdf")

    multi = ImpresoraMultifuncional()
    multi.imprimir("Contrato.pdf")
    multi.escanear("Pasaporte.pdf")
