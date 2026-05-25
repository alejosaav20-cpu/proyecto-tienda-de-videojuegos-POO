class Videojuego:
    def __init__(self, id, nombre, precio):
        try:
            self.id = int(id)  
        except (ValueError, TypeError):
            raise ValueError("El ID debe ser un número entero válido")
        
        self.nombre = nombre
        self.precio = float(precio)  
    
    def _validar_id_numerico(self, id):
        try:
            int(id)
            return True
        except (ValueError, TypeError):
            return False
    
    def mostrar_info(self):
        print(f"ID: {self.id} | Nombre: {self.nombre} | Precio: ${self.precio:.2f}")
    
    def get_id(self):
        return str(self.id)  
    
    def get_nombre(self):
        return self.nombre
    
    def get_precio(self):
        return self.precio
    
    def set_precio(self, nuevo_precio):
        self.precio = nuevo_precio
    
    def set_id(self, nuevo_id):
        try:
            self.id = int(nuevo_id)
            return True
        except (ValueError, TypeError):
            print("❌ Error: El ID debe ser un número entero")
            return False