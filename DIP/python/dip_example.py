# ✅ DIP - Dependency Inversion Principle en Python
# Los módulos de alto nivel dependen de abstracciones, no de implementaciones concretas.

from abc import ABC, abstractmethod

class Notificador(ABC):
    @abstractmethod
    def enviar(self, mensaje: str):
        pass

class NotificadorEmail(Notificador):
    def enviar(self, mensaje: str):
        print(f"Enviando EMAIL: {mensaje}")

class NotificadorSMS(Notificador):
    def enviar(self, mensaje: str):
        print(f"Enviando SMS: {mensaje}")

class Pedido:
    def __init__(self, notificador: Notificador):
        self.notificador = notificador  # Inyección de dependencia

    def confirmar(self, detalle: str):
        print(f"Pedido confirmado: {detalle}")
        self.notificador.enviar(f"Su pedido ha sido confirmado: {detalle}")

if __name__ == "__main__":
    pedido_email = Pedido(NotificadorEmail())
    pedido_email.confirmar("Laptop Dell XPS 15")

    pedido_sms = Pedido(NotificadorSMS())
    pedido_sms.confirmar("Teclado mecánico RGB")
