class ItemFactura:
    def __init__(self, factura_id, producto_id, nombre_producto, cantidad, precio_unitario):
        self.factura_id = factura_id
        self.producto_id = producto_id
        self.nombre_producto = nombre_producto
        self.cantidad = cantidad
        self.precio_unitario = precio_unitario
        self.subtotal = cantidad * precio_unitario