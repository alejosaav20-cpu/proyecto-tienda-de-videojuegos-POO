import json
import os
from videojuego import Videojuego

class Database:
    def __init__(self, archivo="inventario.json"):
        self.archivo = archivo
    
    def guardar_inventario(self, inventario):
        #Guarda el inventario en un archivo JSON
        datos = []
        
        for i in range(inventario.filas):
            for j in range(inventario.columnas):
                if inventario.matriz[i][j] is not None:
                    juego = inventario.matriz[i][j]
                    datos.append({
                        "id": juego.get_id(),
                        "nombre": juego.get_nombre(),
                        "precio": juego.get_precio(),
                        "fila": i,
                        "columna": j
                    })
        
        try:
            with open(self.archivo, 'w', encoding='utf-8') as file:
                json.dump(datos, file, indent=4, ensure_ascii=False)
            print("💾 Inventario guardado exitosamente")
            return True
        except Exception as e:
            print(f"❌ Error al guardar: {e}")
            return False
    
    def cargar_inventario(self, inventario):
        #Carga el inventario desde un archivo JSON
        if not os.path.exists(self.archivo):
            print("📁 No se encontró archivo de guardado previo")
            return False
        
        try:
            with open(self.archivo, "r", encoding="utf-8") as file:
                datos = json.load(file)
            
            # Limpiar inventario actual
            for i in range(inventario.filas):
                for j in range(inventario.columnas):
                    inventario.matriz[i][j] = None
            
            # Cargar datos
            for dato in datos:
                juego = Videojuego(dato["id"], dato["nombre"], dato["precio"])
                fila = dato["fila"]
                columna = dato["columna"]
                
                if fila < inventario.filas and columna < inventario.columnas:
                    inventario.matriz[fila][columna] = juego
                    inventario.total_juegos += 1
            
            print(f"📂 Inventario cargado: {inventario.total_juegos} videojuegos")
            return True
        except Exception as e:
            print(f"❌ Error al cargar: {e}")
            return False


def guardar_pedidos(self, gestor_pedidos):
    try:
        datos = {
            'total_pedidos': gestor_pedidos.total_pedidos,
            'pedidos_exitosos': gestor_pedidos.pedidos_exitosos,
            'pedidos_fallidos': gestor_pedidos.pedidos_fallidos,
            'pedidos': []
        }
        
        for pedido in gestor_pedidos.pedidos_procesados:
            datos['pedidos'].append({
                'id_pedido': pedido.id_pedido,
                'id_empleado': pedido.id_empleado,
                'nombre_empleado': pedido.nombre_empleado,
                'id_videojuego': pedido.id_videojuego,
                'cantidad': pedido.cantidad,
                'fecha': pedido.fecha.isoformat(),
                'estado': pedido.estado
            })
        
        with open('pedidos.json', 'w', encoding='utf-8') as file:
            json.dump(datos, file, indent=4, ensure_ascii=False)
        
        print("💾 Pedidos guardados exitosamente")
        return True
    except Exception as e:
        print(f"❌ Error al guardar pedidos: {e}")
        return False

def cargar_pedidos(self, gestor_pedidos):
    """Carga el historial de pedidos"""
    if not os.path.exists('pedidos.json'):
        return False
    
    try:
        with open('pedidos.json', 'r', encoding='utf-8') as file:
            datos = json.load(file)
        
        gestor_pedidos.total_pedidos = datos.get('total_pedidos', 0)
        gestor_pedidos.pedidos_exitosos = datos.get('pedidos_exitosos', 0)
        gestor_pedidos.pedidos_fallidos = datos.get('pedidos_fallidos', 0)
        
        print(f"📂 Pedidos cargados: {gestor_pedidos.total_pedidos} registros")
        return True
    except Exception as e:
        print(f"❌ Error al cargar pedidos: {e}")
        return False