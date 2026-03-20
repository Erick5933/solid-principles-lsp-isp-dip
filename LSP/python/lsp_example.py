# ✅ LSP - Liskov Substitution Principle en Python
# Las subclases pueden reemplazar a la clase base sin romper el programa.

from abc import ABC, abstractmethod

class Ave(ABC):
    @abstractmethod
    def mover(self):
        pass

class Aguila(Ave):
    def mover(self):
        print("El águila está volando.")

class Pinguino(Ave):
    def mover(self):
        print("El pingüino está nadando.")

def hacer_mover(ave: Ave):
    ave.mover()  # No depende del tipo concreto

if __name__ == "__main__":
    aves = [Aguila(), Pinguino()]
    for ave in aves:
        hacer_mover(ave)
