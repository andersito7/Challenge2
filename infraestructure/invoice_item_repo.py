import os
from domain.item_factura import ItemFactura


class InvoiceItemRepo:
    def __init__(self, filepath="data/items_facturas.txt"):
        self.filepath = filepath
        self._ensure_file() #asegurar que el archivo exista

    def _ensure_file(self):
        if not os.path.exists(self.filepath):
            with open(self.filepath, "w", encoding="utf-8") as f:
                f.write("factura_id|producto_id|nombre_producto|cantidad|precio_unitario|subtotal\n")

    def save(self, item):
        with open(self.filepath, "a", encoding="utf-8") as f:
            f.write(
                f"{item.factura_id}|{item.producto_id}|"
                f"{item.nombre_producto}|{item.cantidad}|"
                f"{item.precio_unitario}|{item.subtotal}\n"
            )

    def get_by_invoice(self, factura_id):
        items = []
        with open(self.filepath, "r", encoding="utf-8") as f:
            lines = f.readlines()[1:] #Saltamos el encabezado

            for line in lines:
                data = line.strip().split("|")

                if int(data[0]) == factura_id:
                    item = ItemFactura(
                        int(data[0]),
                        int(data[1]),
                        data[2],
                        int(data[3]),
                        float(data[4])
                    )
                    items.append(item)

        return items