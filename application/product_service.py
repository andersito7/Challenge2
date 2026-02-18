from infraestructure.product_repo import ProductRepo
from domain.producto import Producto
#Controla los productos

class ProductService:
    def __init__(self):
        self.product_repo = ProductRepo()

    def crear_producto(self, nombre, precio, stock, categoria):
        if not nombre:
            return "El nombre no puede estar vacío."

        try:
            precio = float(precio)
            if precio <= 0:
                return "El precio debe ser mayor que 0."
        except:
            return "Precio inválido."

        try:
            stock = int(stock)
            if stock < 0:
                return "El stock no puede ser negativo."
        except:
            return "Stock inválido."

        new_id = self.product_repo.generate_id()

        producto = Producto(
            new_id,
            nombre,
            precio,
            stock,
            categoria,
            True
        )

        self.product_repo.save(producto)
        return "Producto creado correctamente."

    def listar_productos(self):
        return self.product_repo.get_all()

    def eliminar_producto(self, product_id):
        productos = self.product_repo.get_all()

        for p in productos:
            if p.product_id == product_id:
                p.activo = False
                self.product_repo.update_all(productos)
                return "Producto desactivado."

        return "Producto no encontrado."

    def actualizar_stock(self, product_id, nuevo_stock): ##Maneja autenticacion y cambio de coantraseña
        productos = self.product_repo.get_all()

        for p in productos:
            if p.product_id == product_id:
                p.stock = nuevo_stock
                self.product_repo.update_all(productos)
                return "Stock actualizado."

        return "Producto no encontrado."