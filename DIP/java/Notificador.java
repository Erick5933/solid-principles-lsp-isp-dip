// ✅ DIP - Dependency Inversion Principle
// Los módulos de alto nivel NO deben depender de módulos de bajo nivel.
// Ambos deben depender de abstracciones.

public interface Notificador {
    void enviar(String mensaje);
}
