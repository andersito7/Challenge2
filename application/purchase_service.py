from infraestructure.product_repo import ProductRepo
from infraestructure.invoice_repo import InvoiceRepo
from infraestructure.invoice_item_repo import InvoiceItemRepo
from domain.factura import Factura
from domain.item_factura import ItemFactura
from datetime import datetime


class PurchaseService:
    def __init__(self):
        self.product_repo = ProductRepo()
        self.invoice_repo = InvoiceRepo()
        self.item_repo = InvoiceItemRepo()

    def comprar(self, user):
        productos = self.product_repo.get_all()
        activos = [p for p in productos if p.activo and p.stock > 0]

        if not activos:
            return "No hay productos disponibles."

        print("\n--- PRODUCTOS DISPONIBLES ---")
        for p in activos:
            print(
                f"ID:{p.product_id} | {p.nombre} | "
                f"Precio:{p.precio} | Stock:{p.stock}"
            )

        carrito = []
        total = 0

        while True:
            try:
                pid = int(input("ID producto (0 para finalizar): "))
                if pid == 0:
                    break

                producto = next(
                    (p for p in activos if p.product_id == pid),
                    None
                )

                if not producto:
                    print("Producto inválido.")
                    continue

                cantidad = int(input("Cantidad: "))

                if cantidad <= 0 or cantidad > producto.stock:
                    print("Cantidad inválida.")
                    continue

                subtotal = cantidad * producto.precio
                total += subtotal

                carrito.append((producto, cantidad, subtotal))

                # Reducir stock
                producto.stock -= cantidad

            except:
                print("Dato inválido.")

        if not carrito:
            return "Compra cancelada."

        # Guardar productos actualizados
        self.product_repo.update_all(productos)

        # Crear factura
        invoice_id = self.invoice_repo.generate_id()
        fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        factura = Factura(
            invoice_id,
            user.user_id,
            fecha,
            total
        )

        self.invoice_repo.save(factura)

        # Guardar items de la factura
        for producto, cantidad, subtotal in carrito:

            item = ItemFactura(
                invoice_id,
                producto.product_id,
                producto.nombre,
                cantidad,
                producto.precio
            )

            self.item_repo.save(item)

        return f"Compra realizada con éxito. Total: {total}"