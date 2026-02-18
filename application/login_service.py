from infraestructure.user_repo import UserRepo
#Maneja autenticacion y cambio de coantraseña


class LoginService:
    def __init__(self):
        self.user_repo = UserRepo()

    def login(self, username, password):
        if not username or not password:
            return None, "No se permiten campos vacíos."

        user = self.user_repo.find_by_username(username)

        if not user:
            return None, "Usuario no encontrado."

        if user.password != password:
            return None, "Contraseña incorrecta."

        return user, None

    def change_password(self, user, new_password, confirm_password):
        if not new_password:
            return "La contraseña no puede estar vacía."

        if new_password != confirm_password:
            return "Las contraseñas no coinciden."

        usuarios = self.user_repo.get_all()

        for u in usuarios:
            if u.user_id == user.user_id:
                u.password = new_password
                u.primer_ingreso = False

        # Reescribir archivo completo
        with open(self.user_repo.filepath, "w", encoding="utf-8") as f:
            f.write("id|username|nombres|apellidos|contrasena|rol|primer_ingreso\n")
            for u in usuarios:
                f.write(
                    f"{u.user_id}|{u.username}|{u.nombres}|"
                    f"{u.apellidos}|{u.password}|"
                    f"{u.rol}|{u.primer_ingreso}\n"
                )

        return None