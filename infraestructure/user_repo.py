import os
from domain.usuario import Usuario


class UserRepo:
    def __init__(self, filepath="data/usuarios.txt"):
        self.filepath = filepath
        self._ensure_file()

    def _ensure_file(self):
        if not os.path.exists(self.filepath):
            with open(self.filepath, "w", encoding="utf-8") as f:
                f.write("id|username|nombres|apellidos|contrasena|rol|primer_ingreso\n")

    def get_all(self):
        usuarios = []
        with open(self.filepath, "r", encoding="utf-8") as f:
            lines = f.readlines()[1:]  # Saltar encabezado

            for line in lines:
                data = line.strip().split("|")

                usuario = Usuario(
                    int(data[0]),
                    data[1],
                    data[2],
                    data[3],
                    data[4],
                    data[5],
                    data[6] == "True"
                )
                usuarios.append(usuario)

        return usuarios

    def save(self, usuario): #Agregar usuario al final de la lista
        with open(self.filepath, "a", encoding="utf-8") as f:
            f.write(
                f"{usuario.user_id}|{usuario.username}|{usuario.nombres}|"
                f"{usuario.apellidos}|{usuario.password}|"
                f"{usuario.rol}|{usuario.primer_ingreso}\n"
            )

    def find_by_username(self, username): #Buscar por username
        usuarios = self.get_all()
        for u in usuarios:
            if u.username == username:
                return u
        return None

    def generate_id(self): #Genera id
        usuarios = self.get_all()
        if not usuarios:
            return 1
        return max(u.user_id for u in usuarios) + 1