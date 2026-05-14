# ECS-01: Código Fuente del Sistema de Gestión de Restaurante
# Autor: Brayan Herrera

class SistemaRestaurante:
    def __init__(self):
        self.menu = {
            "Hamburguesa": 15000,
            "Pizza": 20000,
            "Refresco": 5000,
            "Ensalada": 12000
        }
        self.pedido_actual = []

    def mostrar_menu(self):
        print("\n--- MENÚ DEL RESTAURANTE ---")
        for plato, precio in self.menu.items():
            print(f"{plato}: ${precio}")

    def agregar_al_pedido(self, plato):
        if plato in self.menu:
            self.pedido_actual.append(plato)
            print(f"✅ {plato} agregado al pedido.")
        else:
            print("❌ Ese plato no está en el menú.")

    def generar_factura(self):
        total = sum(self.menu[p] for p in self.pedido_actual)
        print("\n--- FACTURA FINAL ---")
        for p in self.pedido_actual:
            print(f"- {p}")
        print(f"TOTAL A PAGAR: ${total}")
        print("----------------------")

# Simulación de uso
restaurante = SistemaRestaurante()
restaurante.mostrar_menu()
restaurante.agregar_al_pedido("Hamburguesa")
restaurante.agregar_al_pedido("Refresco")
restaurante.generar_factura()