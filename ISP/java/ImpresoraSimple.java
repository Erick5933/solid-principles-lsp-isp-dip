// ✅ ISP - Impresora simple: solo implementa lo que necesita
public class ImpresoraSimple implements Imprimible {
    @Override
    public void imprimir(String documento) {
        System.out.println("Imprimiendo: " + documento);
    }
}
