from infraestructure.invoice_repo import InvoiceRepo
from infraestructure.invoice_item_repo import InvoiceItemRepo

#Esta clase muestra facturas del usuario.
class InvoiceService:
    def __init__(self):
        self.invoice_repo = InvoiceRepo()
        self.item_repo = InvoiceItemRepo()

    def ver_facturas_usuario(self, user_id):
        facturas = self.invoice_repo.get_all()
        facturas_usuario = [f for f in facturas if f.user_id == user_id]

        if not facturas_usuario:
             return "No tienes facturas registradas."
        resultado = ""

        for factura in facturas_usuario:
            resultado += "\n==============================\n"
            resultado += f"Factura ID: {factura.factura_id}\n"
            resultado += f"Fecha: {factura.fecha}\n"
            resultado += f"Total: {factura.total}\n"
            resultado += "----- Detalle -----\n"

            items = self.item_repo.get_by_invoice(factura.factura_id)

            for item in items:
                 
                 resultado += (
                     
                     
                     f"{item.nombre_producto} | "
                     f"Cantidad: {item.cantidad} | "
                     f"Precio: {item.precio_unitario} | "
                     f"Subtotal: {item.subtotal}\n"

                 )
        return resultado
                
               
                
                
            
            

    

    
       
    

   
        

        

       

    