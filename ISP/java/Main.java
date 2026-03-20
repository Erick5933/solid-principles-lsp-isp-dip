public class Main {
    public static void main(String[] args) {
        ImpresoraSimple simple = new ImpresoraSimple();
        simple.imprimir("Factura.pdf");

        ImpresoraMultifuncional multi = new ImpresoraMultifuncional();
        multi.imprimir("Contrato.pdf");
        multi.escanear("Pasaporte.pdf");
    }
}
