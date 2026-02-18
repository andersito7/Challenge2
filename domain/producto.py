class Producto:
    def __init__(self, product_id, nombre, precio, stock, categoria, activo=True):
        self.product_id = product_id
        self.nombre = nombre
        self.precio = precio
        self.stock = stock
        self.categoria = categoria
        self.activo = activo  # Para no borrar realmente, solo desactivar

    def esta_disponible(self):
        return self.stock > 0 and self.activo

    def reducir_stock(self, cantidad):
        if cantidad <= self.stock:
            self.stock -= cantidad
            return True
        return False