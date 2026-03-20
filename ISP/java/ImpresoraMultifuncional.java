// ✅ ISP - Multifuncional: implementa varias interfaces pequeñas
public class ImpresoraMultifuncional implements Imprimible, Escaneable {
    @Override
    public void imprimir(String documento) {
        System.out.println("Multifuncional imprimiendo: " + documento);
    }

    @Override
    public void escanear(String documento) {
        System.out.println("Multifuncional escaneando: " + documento);
    }
}
