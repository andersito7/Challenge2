from infraestructure.user_repo import UserRepo
from domain.usuario import Usuario


class AdminService: #Permite que el administrador cree usuarios
    def __init__(self):
        self.user_repo = UserRepo() # esta clase no guarda directamente en archivos

    def crear_usuario(self, nombres, apellidos, password, rol):
        if not nombres or not apellidos or not password:
            return "Todos los campos son obligatorios."

        if rol not in ["ADMIN", "CLIENTE"]:
            return "Rol inválido."

        new_id = self.user_repo.generate_id()

        # Generar username: siglas apellidos + ID
        siglas = "".join([apellido[0] for apellido in apellidos.split()]).upper()
        username = f"{siglas}{new_id}"

        nuevo_usuario = Usuario(    #Crearmos el objeto usuriao
            new_id,
            username,
            nombres,
            apellidos,
            password,
            rol,
            True  # Primer ingreso
        )

        self.user_repo.save(nuevo_usuario)

        return username