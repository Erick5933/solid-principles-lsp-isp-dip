// ✅ DIP - Módulo de alto nivel que depende de la ABSTRACCIÓN, no de detalles
public class Pedido {
    private final Notificador notificador;

    // La dependencia se inyecta desde afuera (Dependency Injection)
    public Pedido(Notificador notificador) {
        this.notificador = notificador;
    }

    public void confirmar(String detalle) {
        System.out.println("Pedido confirmado: " + detalle);
        notificador.enviar("Su pedido ha sido confirmado: " + detalle);
    }
}
