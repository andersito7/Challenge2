class Usuario:
    def __init__(self, user_id, username, nombres, apellidos, password, rol, primer_ingreso=True):
        self.user_id = user_id
        self.username = username
        self.nombres = nombres
        self.apellidos = apellidos
        self.password = password
        self.rol = rol  # "ADMIN" o "CLIENTE"
        self.primer_ingreso = primer_ingreso

    def es_admin(self):
        return self.rol == "ADMIN"

    def es_cliente(self):
        return self.rol == "CLIENTE"