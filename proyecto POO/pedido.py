import datetime

class Pedido:
    def __init__(self, id_pedido, id_empleado, nombre_empleado, id_videojuego, cantidad=1):
        
        self.id_pedido = id_pedido
        self.id_empleado = id_empleado
        self.nombre_empleado = nombre_empleado
        self.id_videojuego = str(id_videojuego)  
        self.cantidad = cantidad
        self.fecha = datetime.datetime.now()
        self.estado = "PENDIENTE"  # PENDIENTE, PROCESADO, ERROR
    
    def mostrar_resumen(self):
        fecha_str = self.fecha.strftime("%H:%M:%S")
        print(f"📦 Pedido {self.id_pedido} - {fecha_str}")
        print(f"   Empleado: {self.nombre_empleado}")
        print(f"   Juego ID: {self.id_videojuego} x{self.cantidad}")
        print(f"   Estado: {self.estado}")