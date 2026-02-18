from datetime import datetime

class Factura:
    def __init__(self, factura_id, user_id, fecha=None, total=0):
        self.factura_id = factura_id
        self.user_id = user_id
        self.fecha = fecha if fecha else datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.total = total