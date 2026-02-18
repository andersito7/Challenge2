import os
from domain.producto import Producto


class ProductRepo:
    def __init__(self, filepath="data/productos.txt"):
        self.filepath = filepath
        self._ensure_file()

    def _ensure_file(self):
        if not os.path.exists(self.filepath):
            with open(self.filepath, "w", encoding="utf-8") as f:
                f.write("id|nombre|precio|stock|categoria|activo\n")

    def get_all(self):
        productos = []
        with open(self.filepath, "r", encoding="utf-8") as f:
            lines = f.readlines()[1:] #saltar header

            for line in lines:
                line= line.strip()

                if not line:
                    continue #ignorar lineas vacías

                data=line.split("|")
                if len(data) != 6:
                    continue

                producto= Producto(int(data[0]),
                data[1],
                float(data[2]),
                int(data[3]),
                data[4],
                data[5] == "True")

                productos.append(producto)
              
        return productos

    def save(self, producto): #Agrea un producto al final del archivo
        with open(self.filepath, "a", encoding="utf-8") as f:
            f.write(
                f"{producto.product_id}|{producto.nombre}|{producto.precio}|"
                f"{producto.stock}|{producto.categoria}|{producto.activo}\n"
            )

    def generate_id(self): #Genera automaticamente
        productos = self.get_all()
        if not productos:
            return 1
        return max(p.product_id for p in productos) + 1

    def find_by_id(self, product_id): #Busca un prodicto específico
        productos = self.get_all()
        for p in productos:
            if p.product_id == product_id:
                return p
        return None

    def update_all(self, productos):
        """
        Reescribe todo el archivo (útil para actualizar o desactivar productos)
        """
        with open(self.filepath, "w", encoding="utf-8") as f:
            f.write("id|nombre|precio|stock|categoria|activo\n")
            for p in productos:
                f.write(
                    f"{p.product_id}|{p.nombre}|{p.precio}|"
                    f"{p.stock}|{p.categoria}|{p.activo}\n"
                )