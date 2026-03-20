// ✅ LSP - Main: cualquier Ave puede usarse sin conocer su tipo concreto
public class Main {
    public static void hacerMover(Ave ave) {
        ave.mover(); // No importa si es Aguila o Pinguino
    }

    public static void main(String[] args) {
        Ave a = new Aguila();
        Ave p = new Pinguino();
        hacerMover(a); // El águila está volando.
        hacerMover(p); // El pingüino está nadando.
    }
}
