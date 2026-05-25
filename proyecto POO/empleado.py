class Empleado:
    def __init__(self, id_empleado, nombre, cargo):
        
        try:
            self.id_empleado = int(id_empleado)
        except (ValueError, TypeError):
            raise ValueError("El ID del empleado debe ser numérico")
        
        self.nombre = nombre
        self.cargo = cargo
        self.pedidos_tomados = 0  
    
    def tomar_pedido(self, gestor_pedidos, id_videojuego, cantidad=1):
        
        # Crear el pedido
        pedido = pedido(
            id_pedido = f"{self.id_empleado}, {gestor_pedidos.contador_pedidos}",
            id_empleado = self.id_empleado,
            nombre_empleado = self.nombre,
            id_videojuego = id_videojuego,
            cantidad = cantidad
        )
        
        # Agregar a la cola
        gestor_pedidos.agregar_pedido(pedido)
        self.pedidos_tomados += 1
        
        print(f"📝 Pedido registrado por {self.nombre} para juego ID: {id_videojuego}")
        return pedido
    
    #mostrar la info de un empleado
    def mostrar_info(self):
        print(f"👤 Empleado: {self.nombre} (ID: {self.id_empleado})")
        print(f"   Cargo: {self.cargo}")
        print(f"   Pedidos tomados: {self.pedidos_tomados}")