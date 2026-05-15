# ECS-01: Código Fuente - Sistema de Gestión Operativa
# Versión: 1.1.0 | Autor: Brayan Herrera

class SoftwareRestaurante:
    def __init__(self):
        # Definición de productos y precios (Estado inicial de la configuración)
        self.catalogo = {
            "1": {"nombre": "Hamburguesa Especial", "precio": 18000},
            "2": {"nombre": "Pizza Familiar", "precio": 25000},
            "3": {"nombre": "Gaseosa 500ml", "precio": 4500},
            "4": {"nombre": "Papas Fritas", "precio": 7000}
        }
        self.comanda = []

    def mostrar_menu(self):
        print("\n" + "="*30)
        print("   MENÚ DE OPERACIONES")
        print("="*30)
        for id, datos in self.catalogo.items():
            print(f"[{id}] {datos['nombre']:20} | ${datos['precio']}")
        print("="*30)

    def registrar_pedido(self):
        self.mostrar_menu()
        while True:
            opcion = input("\nIngrese el ID del producto (o '0' para finalizar): ")
            if opcion == '0': break
            
            if opcion in self.catalogo:
                producto = self.catalogo[opcion]
                self.comanda.append(producto)
                print(f"-> Agregado: {producto['nombre']}")
            else:
                print("ID no válido. Intente de nuevo.")

    def generar_cierre_caja(self):
        if not self.comanda:
            print("\nNo hay pedidos registrados.")
            return

        print("\n" + "*"*30)
        print("      CIERRE DE CUENTA")
        print("*"*30)
        total = 0
        for item in self.comanda:
            print(f"- {item['nombre']:20} ${item['precio']}")
            total += item['precio']
        
        print("-" * 30)
        print(f"TOTAL NETO:         ${total}")
        print("*"*30)
        print("Estado: LÍNEA BASE V1.1 ALCANZADA")

if __name__ == "__main__":
    app = SoftwareRestaurante()
    app.registrar_pedido()
    app.generar_cierre_caja()