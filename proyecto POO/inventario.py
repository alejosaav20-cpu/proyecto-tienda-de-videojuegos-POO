from videojuego import Videojuego

class Inventario:
    def __init__(self, filas=10, columnas=10):
       
        self.matriz = [[None for _ in range(columnas)] for _ in range(filas)]
        self.filas = filas
        self.columnas = columnas
        self.total_juegos = 0
    
    def buscar_posicion_libre(self):
        
        for i in range(self.filas):
            for j in range(self.columnas):
                if self.matriz[i][j] is None:
                    return i, j
        return None, None
    
    def agregar_juego(self, videojuego):
        
        fila, columna = self.buscar_posicion_libre()
        
        if fila is not None and columna is not None:
            self.matriz[fila][columna] = videojuego
            self.total_juegos += 1
            print(f"\n✅ Videojuego '{videojuego.get_nombre()}' agregado en posición ({fila}, {columna})")
            return True
        else:
            print("\n❌ Inventario lleno! No hay espacio para más videojuegos")
            return False
    
    def buscar_por_id(self, id):
        
        for i in range(self.filas):
            for j in range(self.columnas):
                if self.matriz[i][j] is not None and self.matriz[i][j].get_id() == id:
                    print(f"✅ Juego encontrado en posición ({i}, {j})")
                    return self.matriz[i][j], i, j
        print(f"❌ No se encontró un videojuego con ID: {id}")
        return None, None, None
    
    def eliminar_juego(self, id):
        
        juego, fila, columna = self.buscar_por_id(id)
        
        if juego:
            nombre = juego.get_nombre()
            self.matriz[fila][columna] = None
            self.total_juegos -= 1
            print(f"✅ Videojuego '{nombre}' eliminado del inventario")
            return True
        else:
            print(f"❌ No se encontró un videojuego con ID: {id}")
            return False
    
    def actualizar_precio(self, id, nuevo_precio):
        
        juego, _, _ = self.buscar_por_id(id)
        
        if juego:
            juego.set_precio(nuevo_precio)
            print(f"✅ Precio actualizado para '{juego.get_nombre()}': ${nuevo_precio:.2f}")
            return True
        else:
            print(f"❌ No se encontró un videojuego con ID: {id}")
            return False
    
    def mostrar_catalogo(self):
        
        if self.total_juegos == 0:
            print("📭 El inventario está vacío")
            return
        
        print("" + "="*60)
        print("CATÁLOGO DE VIDEOJUEGOS")
        print("="*60)

        print("-"*60)
        
        for i in range(self.filas):
            for j in range(self.columnas):
                if self.matriz[i][j] is not None:
                    juego = self.matriz[i][j]
                    print(f"{juego.get_id():<10} {juego.get_nombre():<30} ${juego.get_precio():<10.2f}")
        
        print("="*60)
        print(f"Total de juegos en inventario: {self.total_juegos}")
    
    def mostrar_matriz(self):
        
        print("" + "="*40)
        print("         MATRIZ DE INVENTARIO")
        print("="*40)
        for i in range(self.filas):
            fila_str = ""
            for j in range(self.columnas):
                if self.matriz[i][j] is not None:
                    fila_str += f"[{self.matriz[i][j].get_id()}] "
                else:
                    fila_str += "[  ] "
            print(f"Fila {i:2}: {fila_str}")



def registrar_venta(self, id_videojuego, cantidad, empleado):
    
    if not hasattr(self, 'matriz_ventas'):
        # Crear matriz de ventas del mismo tamaño
        self.matriz_ventas = [[None for _ in range(self.columnas)] for _ in range(self.filas)]
        self.total_ventas = 0
    
    # Buscar dónde registrar la venta
    for i in range(self.filas):
        for j in range(self.columnas):
            if self.matriz_ventas[i][j] is None:
                self.matriz_ventas[i][j] = {
                    'id_juego': id_videojuego,
                    'cantidad': cantidad,
                    'empleado': empleado,
                    'fecha': __import__('datetime').datetime.now()
                }
                self.total_ventas += 1
                break
        else:
            continue
        break

def mostrar_ventas(self):
    """Muestra las ventas registradas"""
    if not hasattr(self, 'matriz_ventas') or self.total_ventas == 0:
        print("\n📭 No hay ventas registradas aún")
        return
    
    print("\n" + "="*60)
    print("💰 REGISTRO DE VENTAS")
    print("="*60)
    print(f"{'ID Juego':<10}, {'Cantidad':<10}, {'Empleado':<20}, {'Fecha':<20}")
    print("-"*60)
    
    for i in range(self.filas):
        for j in range(self.columnas):
            venta = self.matriz_ventas[i][j]
            if venta is not None:
                fecha_str = venta['fecha'].strftime("%Y-%m-%d %H:%M:%S")
                print(f"{venta['id_juego']:<10} {venta['cantidad']:<10} {venta['empleado']:<20} {fecha_str:<20}")
    
    print("="*60)
    print(f"Total de ventas registradas: {self.total_ventas}")