from application.login_service import LoginService
from application.admin_service import AdminService
from application.product_service import ProductService
from application.purchase_service import PurchaseService
from application.invoice_service import InvoiceService


def menu_admin(user):
    admin_service = AdminService()
    product_service = ProductService()

    while True:
        print("\n=== MENÚ ADMIN ===")
        print("1. Crear usuario")
        print("2. Gestionar productos")
        print("3. Ver informe productos")
        print("4. Cerrar sesión")

        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            nombres = input("Nombres: ").strip()
            apellidos = input("Apellidos: ").strip()
            password = input("Contraseña inicial: ").strip()
            rol = input("Rol (ADMIN/CLIENT): ").strip().upper()

            resultado = admin_service.crear_usuario(
                nombres, apellidos, password, rol
            )

            if resultado in [
                "Todos los campos son obligatorios.",
                "Rol inválido."
            ]:
                print("Error:", resultado)
            else:
                print("Usuario creado correctamente.")
                print("Username generado:", resultado)

        elif opcion == "2":

            while True:
                print("\n--- GESTIÓN DE PRODUCTOS ---")
                print("1. Crear producto")
                print("2. Listar productos")
                print("3. Desactivar producto")
                print("4. Actualizar stock")
                print("5. Volver")

                sub_op = input("Seleccione opción: ").strip()

                if sub_op == "1":
                    nombre = input("Nombre: ").strip()
                    precio = input("Precio: ").strip()
                    stock = input("Stock: ").strip()
                    categoria = input("Categoría: ").strip()

                    print(product_service.crear_producto(
                        nombre, precio, stock, categoria
                    ))

                elif sub_op == "2":
                    productos = product_service.listar_productos()
                    print("\n--- LISTA DE PRODUCTOS ---")
                    for p in productos:
                        estado = "ACTIVO" if p.activo else "INACTIVO"
                        print(
                            f"ID:{p.product_id} | {p.nombre} | "
                            f"Precio:{p.precio} | Stock:{p.stock} | "
                            f"Categoria:{p.categoria} | {estado}"
                        )

                elif sub_op == "3":
                    try:
                        pid = int(input("ID producto: "))
                        print(product_service.eliminar_producto(pid))
                    except:
                        print("ID inválido.")

                elif sub_op == "4":
                    try:
                        pid = int(input("ID producto: "))
                        stock = int(input("Nuevo stock: "))
                        print(product_service.actualizar_stock(pid, stock))
                    except:
                        print("Datos inválidos.")

                elif sub_op == "5":
                    break

                else:
                    print("Opción inválida.")

        elif opcion == "3":
            productos = product_service.listar_productos()
            print("\n--- INFORME DE PRODUCTOS ---")
            for p in productos:
                if p.activo:
                    estado = "AGOTADO" if p.stock == 0 else "DISPONIBLE"
                    print(
                        f"{p.nombre} | Categoria: {p.categoria} | "
                        f"Precio: {p.precio} | Stock: {p.stock} | {estado}"
                    )

        elif opcion == "4":
            print("Cerrando sesión...")
            break

        else:
            print("Opción inválida.")


def menu_cliente(user):
    purchase_service = PurchaseService()
    invoice_service = InvoiceService()

    while True:
        print("\n=== MENÚ CLIENTE ===")
        print("1. Comprar")
        print("2. Ver mis facturas")
        print("3. Cerrar sesión")

        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            resultado = purchase_service.comprar(user)
            print(resultado)

        elif opcion == "2":
            resultado = invoice_service.ver_facturas_usuario(user.user_id)
            if resultado:
                print(resultado)
            else:
                print("No tienes facturas registradas.")

        elif opcion == "3":
            print("Cerrando sesión...")
            break

        else:
            print("Opción inválida.")


def main():
    login_service = LoginService()

    while True:
        print("\n==== SISTEMA SUPERMERCADO ===")
        print("1. Iniciar sesión")
        print("2. Salir")

        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            username = input("Usuario: ").strip()
            password = input("Contraseña: ").strip()

            user, error = login_service.login(username, password)

            if error:
                print("Error:", error)
                continue

            print(f"\nBienvenido {user.nombres} ({user.rol})")

            # Cambio obligatorio de contraseña
            if user.primer_ingreso:
                print("Es tu primer ingreso. Debes cambiar tu contraseña.")

                while True:
                    new_pass = input("Nueva contraseña: ").strip()
                    confirm_pass = input("Confirmar contraseña: ").strip()

                    error = login_service.change_password(
                        user, new_pass, confirm_pass
                    )

                    if error:
                        print("Error:", error)
                    else:
                        print("Contraseña actualizada correctamente.")
                        break

            # Redirección según rol
            if user.es_admin():
                menu_admin(user)
            elif user.es_cliente():
                menu_cliente(user)
            else:
                print("Rol no reconocido.")

        elif opcion == "2":
            print("Saliendo del sistema...")
            break

        else:
            print("Opción inválida.")


if __name__ == "__main__":
    main()