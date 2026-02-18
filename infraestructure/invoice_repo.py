import os
from domain.factura import Factura


class InvoiceRepo:
    def __init__(self, filepath="data/facturas.txt"):
        self.filepath = filepath
        self._ensure_file()

    def _ensure_file(self):
        if not os.path.exists(self.filepath):
            with open(self.filepath, "w", encoding="utf-8") as f:
                f.write("id|user_id|fecha|total\n")

    def get_all(self): #Carga las facturas
        facturas = []
        with open(self.filepath, "r", encoding="utf-8") as f:
            lines = f.readlines()[1:]

            for line in lines:
                data = line.strip().split("|")

                factura = Factura(
                    int(data[0]),
                    int(data[1]),
                    data[2],
                    float(data[3])
                )
                facturas.append(factura)

        return facturas

    def save(self, factura): #GUarda una nueva factura
        with open(self.filepath, "a", encoding="utf-8") as f:
            f.write(
                f"{factura.factura_id}|{factura.user_id}|"
                f"{factura.fecha}|{factura.total}\n"
            )

    def generate_id(self): #Genera autimaticamente
        facturas = self.get_all()
        if not facturas:
            return 1
        return max(f.factura_id for f in facturas) + 1

    def find_by_user(self, user_id): #Filtaa facturas por usuraio
        facturas = self.get_all()
        return [f for f in facturas if f.user_id == user_id]