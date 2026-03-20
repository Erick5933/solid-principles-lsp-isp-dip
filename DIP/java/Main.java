public class Main {
    public static void main(String[] args) {
        // Se puede cambiar la implementación sin tocar la clase Pedido
        Pedido pedidoEmail = new Pedido(new NotificadorEmail());
        pedidoEmail.confirmar("Laptop Dell XPS 15");

        Pedido pedidoSMS = new Pedido(new NotificadorSMS());
        pedidoSMS.confirmar("Teclado mecánico RGB");
    }
}
