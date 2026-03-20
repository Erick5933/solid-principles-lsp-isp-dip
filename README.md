# Principios SOLID - LSP, ISP, DIP

## Estructura del proyecto

```
solid_principles/
├── LSP/                          # Liskov Substitution Principle
│   ├── java/
│   │   ├── Ave.java              # Clase abstracta base
│   │   ├── Aguila.java           # Subclase: Ave que vuela
│   │   ├── Pinguino.java         # Subclase: Ave que nada
│   │   └── Main.java             # Punto de entrada
│   └── python/
│       └── lsp_example.py        # Mismo ejemplo en Python
│
├── ISP/                          # Interface Segregation Principle
│   ├── java/
│   │   ├── Imprimible.java       # Interfaz específica
│   │   ├── Escaneable.java       # Interfaz específica
│   │   ├── ImpresoraSimple.java  # Implementa solo Imprimible
│   │   ├── ImpresoraMultifuncional.java  # Implementa ambas
│   │   └── Main.java
│   └── python/
│       └── isp_example.py
│
└── DIP/                          # Dependency Inversion Principle
    ├── java/
    │   ├── Notificador.java      # Abstracción (interfaz)
    │   ├── NotificadorEmail.java # Implementación concreta
    │   ├── NotificadorSMS.java   # Implementación concreta
    │   ├── Pedido.java           # Módulo de alto nivel
    │   └── Main.java
    └── python/
        └── dip_example.py
```
